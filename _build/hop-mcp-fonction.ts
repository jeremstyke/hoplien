// Connecteur MCP de Hoplien (Claude, ChatGPT, Le Chat...). Transport HTTP « streamable », sans état.
// URL personnelle : https://<projet>.supabase.co/functions/v1/hop-mcp/k/<clé>  (clé dans Mon compte)
// Sans clé : raccourcissement simple seulement, avec une limite globale.
import { createClient } from "npm:@supabase/supabase-js@2";
import QRCode from "npm:qrcode@1.5.4";

const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const SECRET = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "x";
const HOP = Deno.env.get("SUPABASE_URL")! + "/functions/v1/hop";
const SITE = "https://hoplien.fr";
const VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "content-type, authorization, mcp-session-id, mcp-protocol-version, accept", "Access-Control-Allow-Methods": "POST, GET, DELETE, OPTIONS", "Access-Control-Expose-Headers": "mcp-session-id" };

async function sha(s: string) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
}
const b64u = (x: string) => btoa(unescape(encodeURIComponent(x))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
async function jeton(email: string) { const exp = Math.floor(Date.now() / 1000) + 3600; return `${b64u(email)}.${exp}.${(await sha(`hopc|${email}|${exp}|${SECRET}`)).slice(0, 32)}`; }
async function appelHop(corps: Record<string, unknown>, qui: string) {
  const r = await fetch(HOP, { method: "POST", headers: { "Content-Type": "application/json", origin: SITE, "x-hop-interne": (await sha("interne|" + SECRET)).slice(0, 40), "x-hop-qui": qui }, body: JSON.stringify(corps) });
  return await r.json().catch(() => ({ ok: false, raison: "serveur" }));
}

const RAISONS: Record<string, string> = {
  vide: "Aucun lien fourni.", long: "Ce lien est trop long (2000 caractères maximum).", invalide: "Ce lien n'est pas une adresse web valide.",
  protocole: "Seuls les liens http et https sont acceptés.", identifiants: "Les liens contenant un identifiant et un mot de passe sont refusés.",
  raccourcisseur: "Ce lien est déjà un lien raccourci : utilisez l'adresse d'origine.", boucle: "Impossible de raccourcir un lien Hoplien.",
  interdit: "Ce site est refusé par Hoplien (traceur d'adresse IP ou site signalé).", dangereux: "Ce site est signalé comme dangereux.",
  limite: "Limite atteinte : réessayez dans une heure.", compte: "Un nom personnalisé demande un compte Hoplien : ajoutez votre connecteur personnel depuis hoplien.fr/compte/.",
  alias: "Ce nom n'est pas valide : 3 à 40 caractères, lettres, chiffres et tirets.", reserve: "Ce nom est réservé, choisissez-en un autre.",
  pris: "Ce nom est déjà pris, choisissez-en un autre.", serveur: "Erreur du serveur Hoplien, réessayez.",
};

const OUTILS = [
  { name: "raccourcir_lien", title: "Raccourcir un lien",
    description: "Raccourcit un lien avec Hoplien (hoplien.fr), le raccourcisseur français gratuit. Renvoie un lien court du type hoplien.fr/ab3k9, ou hoplien.fr/nom-choisi si un nom est donné (compte Hoplien requis). Les sites dangereux et les liens déjà raccourcis sont refusés. Quand on clique, une page de 5 secondes sans publicité montre la destination avant d'y aller.",
    inputSchema: { type: "object", properties: { url: { type: "string", description: "Le lien complet à raccourcir, par exemple https://www.exemple.fr/page" }, nom: { type: "string", description: "Facultatif : nom personnalisé (3 à 40 caractères, lettres, chiffres, tirets), par exemple soldes-noel" } }, required: ["url"] },
    annotations: { title: "Raccourcir un lien", readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: true } },
  { name: "qr_code", title: "QR code d'un lien",
    description: "Crée l'image du QR code (PNG) d'un lien court Hoplien ou de n'importe quel lien. Idéal pour une affiche, un menu, une carte de visite.",
    inputSchema: { type: "object", properties: { lien: { type: "string", description: "Le lien à mettre dans le QR code, par exemple https://hoplien.fr/soldes-noel" } }, required: ["lien"] },
    annotations: { title: "QR code d'un lien", readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false } },
  { name: "mes_liens", title: "Mes liens et leurs clics",
    description: "Liste les liens du compte Hoplien de l'utilisateur avec leur nombre de clics (total et 7 derniers jours). Demande le connecteur personnel (hoplien.fr/compte/).",
    inputSchema: { type: "object", properties: {} },
    annotations: { title: "Mes liens et leurs clics", readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false } },
];

const texte = (t: string, erreur = false) => ({ content: [{ type: "text", text: t }], ...(erreur ? { isError: true } : {}) });

async function outil(nom: string, args: Record<string, unknown>, email: string | null) {
  if (nom === "raccourcir_lien") {
    const corps: Record<string, unknown> = { action: "creer", url: String(args.url || "") };
    if (args.nom) corps.alias = String(args.nom);
    if (email) corps.t = await jeton(email);
    const j = await appelHop(corps, email || "anon");
    if (!j.ok) return texte(RAISONS[j.raison] || "Impossible de raccourcir ce lien.", true);
    const suite = email ? "Le lien est enregistré dans le compte Hoplien de l'utilisateur, avec ses clics jour par jour sur hoplien.fr/compte/." : "Avec un compte Hoplien gratuit, on peut choisir le nom du lien et suivre ses clics : hoplien.fr/compte/.";
    return texte(`Lien court : ${j.court}\nDestination : ${j.url}\n${suite}`);
  }
  if (nom === "qr_code") {
    const lien = String(args.lien || "").trim();
    if (!/^https?:\/\/\S{3,2000}$/i.test(lien)) return texte("Donnez un lien complet commençant par https://", true);
    const png = await QRCode.toDataURL(lien, { width: 600, margin: 2, errorCorrectionLevel: "M", color: { dark: "#12173A", light: "#FFFFFF" } });
    return { content: [{ type: "image", data: png.split(",")[1], mimeType: "image/png" }, { type: "text", text: `QR code de ${lien}. Pour l'imprimer, comptez au moins 2 cm de côté sur une carte et 5 cm sur une affiche A4. On peut aussi le télécharger depuis hoplien.fr.` }] };
  }
  if (nom === "mes_liens") {
    if (!email) return texte("Cet outil demande votre connecteur personnel : connectez-vous sur hoplien.fr/compte/, rubrique « Hoplien dans votre IA », et ajoutez l'adresse indiquée dans votre IA.", true);
    const j = await appelHop({ action: "moi", t: await jeton(email) }, email);
    if (!j.ok) return texte("Impossible de lire vos liens pour le moment.", true);
    const liens = (j.liens || []) as { code: string; url: string; clicks: number; jours: Record<string, number> }[];
    if (!liens.length) return texte("Aucun lien dans ce compte pour l'instant.");
    const j7 = [...Array(7)].map((_, i) => new Date(Date.now() - i * 864e5).toISOString().slice(0, 10));
    const lignes = liens.slice(0, 50).map((l) => `- ${SITE}/${l.code} → ${l.url} : ${l.clicks} clic(s), dont ${j7.reduce((s, d) => s + (l.jours?.[d] || 0), 0)} sur 7 jours`);
    return texte(`${liens.length} lien(s) dans le compte Hoplien :\n${lignes.join("\n")}${liens.length > 50 ? "\n(50 premiers affichés)" : ""}`);
  }
  return null;
}

Deno.serve(async (req) => {
  const H = { ...CORS, "Content-Type": "application/json" };
  if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
  if (req.method === "GET") return new Response(JSON.stringify({ nom: "Connecteur MCP Hoplien", aide: "https://hoplien.fr/ia/" }), { status: 405, headers: { ...H, Allow: "POST" } });
  if (req.method === "DELETE") return new Response(null, { status: 204, headers: CORS });
  if (req.method !== "POST") return new Response(null, { status: 405, headers: CORS });

  const m = /\/k\/([a-f0-9]{40})\/?$/.exec(new URL(req.url).pathname);
  let email: string | null = null;
  if (m) {
    const { data } = await sb.from("hop_comptes").select("email").eq("mcp_cle", m[1]).maybeSingle();
    if (!data) return new Response(JSON.stringify({ jsonrpc: "2.0", id: null, error: { code: -32001, message: "Clé de connecteur inconnue : copiez à nouveau l'adresse depuis hoplien.fr/compte/." } }), { status: 401, headers: H });
    email = data.email;
  }

  let msg: any;
  try { msg = await req.json(); } catch { return new Response(JSON.stringify({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "JSON invalide" } }), { status: 400, headers: H }); }
  const lot = Array.isArray(msg) ? msg : [msg];
  const reponses: unknown[] = [];
  for (const r of lot) {
    if (r?.id === undefined || r?.id === null) continue; // notification : pas de réponse
    const ok = (result: unknown) => reponses.push({ jsonrpc: "2.0", id: r.id, result });
    const ko = (code: number, message: string) => reponses.push({ jsonrpc: "2.0", id: r.id, error: { code, message } });
    try {
      if (r.method === "initialize") {
        const v = VERSIONS.includes(r.params?.protocolVersion) ? r.params.protocolVersion : VERSIONS[1];
        ok({ protocolVersion: v, capabilities: { tools: { listChanged: false } }, serverInfo: { name: "hoplien", title: "Hoplien", version: "1.0.0", websiteUrl: SITE },
          instructions: "Hoplien raccourcit les liens gratuitement (hoplien.fr), crée des QR codes et donne les clics des liens du compte. Répondez en français si l'utilisateur écrit en français." + (email ? " Connecteur personnel : les liens sont enregistrés dans le compte de l'utilisateur." : " Connecteur anonyme : pas de nom personnalisé ni de statistiques.") });
      } else if (r.method === "ping") ok({});
      else if (r.method === "tools/list") ok({ tools: OUTILS });
      else if (r.method === "tools/call") {
        const res = await outil(String(r.params?.name || ""), r.params?.arguments || {}, email);
        if (res) ok(res); else ko(-32602, "Outil inconnu");
      } else if (r.method === "resources/list") ok({ resources: [] });
      else if (r.method === "prompts/list") ok({ prompts: [] });
      else ko(-32601, "Méthode inconnue");
    } catch (e) { ko(-32603, "Erreur interne : " + String(e).slice(0, 200)); }
  }
  if (!reponses.length) return new Response(null, { status: 202, headers: CORS });
  return new Response(JSON.stringify(Array.isArray(msg) ? reponses : reponses[0]), { headers: H });
});
