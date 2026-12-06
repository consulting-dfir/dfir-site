// Flux en direct pour le site (optionnel) : carte des attaques + ransomware watch.
// Cloudflare : Workers & Pages > Create > Worker > "Hello World" > Deploy > Edit code > coller ce fichier > Deploy.
// Puis, dans le bloc CONFIG d'index.html :
//   liveFeed:   "https://<ton-worker>.workers.dev/attaques"
//   ransomFeed: "https://<ton-worker>.workers.dev/ransomware"
// Sources : Feodo Tracker (abuse.ch) pour les serveurs C2 actifs, RansomLook (CC BY 4.0, citer la source) pour les victimes revendiquées.
const SRC = {
  "/attaques": { url: "https://feodotracker.abuse.ch/downloads/ipblocklist.json", source: "Feodo Tracker (abuse.ch)",
    map: j => (Array.isArray(j) ? j : []).filter(x => x.country).map(x => ({ country: x.country, malware: x.malware, ip: x.ip_address, last_online: x.last_online })) },
  "/ransomware": { url: "https://www.ransomlook.io/api/recent/10", source: "RansomLook (CC BY 4.0)",
    map: j => (Array.isArray(j) ? j : []).filter(x => !x.private).map(x => ({ post_title: x.post_title, discovered: x.discovered, description: x.description, group_name: x.group_name })) }
};
export default {
  async fetch(request, env, ctx) {
    const path = new URL(request.url).pathname.replace(/\/$/, "") || "/attaques";
    const s = SRC[path]; if (!s) return new Response("Not found", { status: 404 });
    const cache = caches.default, key = new Request("https://cache.local" + path);
    let res = await cache.match(key);
    if (!res) {
      let items = [];
      try { const r = await fetch(s.url, { headers: { "user-agent": "dfir-site-feed" } }); items = s.map(await r.json()); } catch (e) {}
      res = new Response(JSON.stringify({ source: s.source, updated: new Date().toISOString(), items }), {
        headers: { "content-type": "application/json", "cache-control": "public, max-age=600" } });
      if (items.length) ctx.waitUntil(cache.put(key, res.clone()));
    }
    const out = new Response(res.body, res);
    out.headers.set("access-control-allow-origin", "*");
    return out;
  }
};
