// Formulaires du site : chaque demande part directement par courriel (Cloudflare Email Service).
// Rien n'est enregistré ici. Les destinataires sont fixés dans ce fichier : le visiteur ne peut pas les changer.
// Prérequis dans Cloudflare : voir MISE-EN-LIGNE.md, étape 4.
const FROM = { email: "site@consulting-dfir.com", name: "Site DFIR Consulting" };
const URGENCE = "urgence@consulting-dfir.com", CONTACT = "contact@consulting-dfir.com";
const FORMS = {
  urgence: { to: URGENCE, required: ["name", "message"], subject: f => `[URGENT] ${f.type} · ${f.name}`,
    fields: { name: "Nom", company: "Entreprise", email: "Courriel", reach: "Pour joindre", type: "Type", since: "Depuis", message: "Message" } },
  contact: { to: CONTACT, required: ["name", "message"], subject: f => `[Site] ${f.need} · ${f.name}`,
    fields: { name: "Nom", company: "Entreprise", email: "Courriel", need: "Besoin", message: "Message" } },
  guide: { to: CONTACT, required: [], subject: f => `[Guide] ${f.email}`,
    fields: { email: "Courriel", company: "Entreprise", consent: "Accepte nos analyses par courriel" } }
};
const MAX_BODY = 60000, MAX_MESSAGE = 10000, MAX_FIELD = 300;
const reply = (ok, status, error) => Response.json(ok ? { ok } : { ok, error }, { status, headers: { "cache-control": "no-store" } });

export async function envoyer(request, env) {
  if (request.method !== "POST") return new Response("Method not allowed", { status: 405, headers: { allow: "POST" } });
  // seulement depuis les pages du site
  if (request.headers.get("origin") !== new URL(request.url).origin) return reply(false, 403, "origine");
  if (!(Number(request.headers.get("content-length")) <= MAX_BODY)) return reply(false, 413, "taille");

  const { success } = await env.LIMITE.limit({ key: request.headers.get("cf-connecting-ip") || "inconnu" });
  if (!success) return reply(false, 429, "trop de demandes");

  let data;
  try { data = await request.formData(); } catch (e) { return reply(false, 400, "format"); }
  if (data.get("botcheck")) return reply(true, 200);   // piège à robots : on fait semblant

  const kind = String(data.get("form")), form = Object.hasOwn(FORMS, kind) ? FORMS[kind] : null;
  if (!form) return reply(false, 400, "formulaire");
  const f = {};
  for (const k of Object.keys(form.fields)) {
    const v = String(data.get(k) ?? "").trim();
    // une seule ligne partout sauf dans le message (pas d'en-tête glissé dans l'objet)
    f[k] = k === "message" ? v.slice(0, MAX_MESSAGE) : v.replace(/[\u0000-\u001f\u007f]+/g, " ").slice(0, MAX_FIELD);
  }
  if (!/^[^\s@<>,;"]+@[^\s@<>,;"]+\.[^\s@<>,;"]+$/.test(f.email) || form.required.some(k => !f[k])) return reply(false, 400, "champs");
  if (kind === "guide") f.consent = f.consent === "oui" ? "oui" : "non";

  const text = Object.entries(form.fields).filter(([k]) => k !== "message").map(([k, label]) => `${label} : ${f[k] || "-"}`).join("\n")
    + (f.message ? `\n\n${f.message}` : "")
    + "\n\n--\nEnvoyé depuis consulting-dfir.com. « Répondre » écrit directement au visiteur.";
  try {
    await env.COURRIEL.send({ from: FROM, to: form.to, replyTo: f.email, subject: form.subject(f), text });
    return reply(true, 200);
  } catch (e) {
    console.error("/envoyer", kind, e.code || "", e.message);   // sans les données du visiteur
    return reply(false, 502, "envoi");
  }
}
