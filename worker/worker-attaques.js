// Flux en direct du site : carte des attaques + ransomware watch.
// Publié avec le site (voir "main" dans wrangler.jsonc) : rien à déployer à part.
// Les fichiers du site sont servis en premier ; ce script ne répond qu'à /attaques, /ransomware et /envoyer (formulaires.js).
// Sources : Feodo Tracker (abuse.ch) pour les serveurs C2 actifs, RansomLook (CC BY 4.0, citer la source) pour les victimes revendiquées.
import { envoyer } from "./formulaires.js";

const FRESH = 600;        // on interroge la source au plus toutes les 10 min (par centre de données)
const KEEP = 7 * 86400;   // dernière bonne réponse gardée en secours si la source est en panne
const SRC = {
  "/attaques": { url: "https://feodotracker.abuse.ch/downloads/ipblocklist.json", source: "Feodo Tracker (abuse.ch)", videOk: true,
    // seulement les serveurs vus en ligne depuis 30 jours : le site les présente comme actifs
    map: j => j.filter(x => x.country && Date.now() - Date.parse(x.last_online) < 30 * 864e5).map(x => ({ country: x.country, malware: x.malware, ip: x.ip_address, last_online: x.last_online })) },
  "/ransomware": { url: "https://www.ransomlook.io/api/recent/10", source: "RansomLook (CC BY 4.0)",
    map: j => j.filter(x => x.post_title && !x.private).map(x => ({ post_title: x.post_title, discovered: x.discovered, description: x.description, group_name: x.group_name })) }
};
const json = (data, status, cache) => new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": cache } });

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url), path = url.pathname.replace(/\/$/, ""), s = SRC[path];
    if (path === "/envoyer") return envoyer(request, env);
    if (!s) return new Response("Not found", { status: 404 });
    if (request.method !== "GET" && request.method !== "HEAD") return new Response("Method not allowed", { status: 405, headers: { allow: "GET, HEAD" } });

    const cache = caches.default, key = new Request(url.origin + path + "?copie=1");
    const hit = await cache.match(key), saved = hit ? await hit.json() : null;
    if (saved && Date.now() - Date.parse(saved.updated) < FRESH * 1000) return json(saved, 200, "public, max-age=60");

    try {
      const r = await fetch(s.url, { headers: { "user-agent": "dfir-site-feed", accept: "application/json" }, signal: AbortSignal.timeout(8000) });
      if (!r.ok) throw new Error("HTTP " + r.status);
      const j = await r.json(), items = Array.isArray(j) ? s.map(j) : null;
      if (!items || (!items.length && !s.videOk)) throw new Error("liste vide");
      const data = { source: s.source, updated: new Date().toISOString(), items };
      ctx.waitUntil(cache.put(key, json(data, 200, "public, max-age=" + KEEP)));
      return json(data, 200, "public, max-age=60");
    } catch (e) {
      console.error(path, String(e));   // visible dans Cloudflare > dfir-site > Logs
      return saved ? json(saved, 200, "no-store") : json({ source: s.source, items: [] }, 502, "no-store");
    }
  }
};
