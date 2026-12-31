// Hoplien : création de liens courts et signalements. La redirection passe par la fonction SQL hop_go (appelée par 404.html).
// 28 déc 2026 : copie de la version déployée (v23) ; les pages du site vivent sur jdjweb.app/hoplien/ (ajouté aux origines), les liens courts restent en hoplien.fr.
import { createClient } from "npm:@supabase/supabase-js@2";

const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const ORIGINS = ["https://jdjweb.app", "https://hoplien.fr", "https://www.hoplien.fr", "https://jeremstyke.github.io", "http://localhost:8766"];
const SITE = "https://hoplien.fr";
const ALPHA = "abcdefghjkmnpqrstuvwxyz23456789";
const RESERVES = new Set(["admin", "login", "guide", "guides", "aide", "stats", "about", "media", "image", "debug", "compte", "signaler", "bloque", "introuvable", "mentions-legales", "assets", "sitemap", "robots", "api", "contact", "cgu", "confidentialite", "hoplien", "www", "favicon", "static", "app", "connexion", "inscription", "faq", "blog", "pro", "tarifs", "prix", "aide-en-ligne", "support", "admin-hop"]);
const SLUG = /^[a-z0-9][a-z0-9-]{1,38}[a-z0-9]$/;
function slugifier(x: string) { return String(x || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim().replace(/[\s_]+/g, "-").replace(/[^a-z0-9-]/g, "").replace(/-+/g, "-").replace(/^-|-$/g, "").slice(0, 40); }
const MAX_HEURE = 20, MAX_JOUR = 80;

function cors(req: Request) {
  const o = req.headers.get("origin") || "";
  return { "Access-Control-Allow-Origin": ORIGINS.includes(o) ? o : SITE, "Access-Control-Allow-Headers": "content-type", "Access-Control-Allow-Methods": "POST,OPTIONS", "Vary": "Origin" };
}
async function sha(s: string) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
}
function code() { const a = new Uint8Array(5); crypto.getRandomValues(a); return [...a].map((x) => ALPHA[x % ALPHA.length]).join(""); }

// Nettoie et valide le lien ; renvoie l'URL propre ou un motif de refus
function nettoyer(brut: string): { url?: string; hote?: string; refus?: string } {
  let v = String(brut || "").trim().replace(/[\u0000-\u001f\u007f]/g, "");
  if (!v) return { refus: "vide" };
  if (v.length > 2000) return { refus: "long" };
  if (!/^[a-z][a-z0-9+.-]*:/i.test(v)) v = "https://" + v;
  let u: URL;
  try { u = new URL(v); } catch { return { refus: "invalide" }; }
  if (u.protocol !== "https:" && u.protocol !== "http:") return { refus: "protocole" };
  if (u.username || u.password) return { refus: "identifiants" };
  const h = u.hostname.toLowerCase().replace(/\.$/, "");
  if (!h.includes(".") || /^[\d.]+$/.test(h) || h.includes(":") || h === "localhost" || /\.(local|internal|localhost)$/.test(h)) return { refus: "invalide" };
  return { url: u.toString(), hote: h.replace(/^www\./, "") };
}
async function bloque(hote: string) {
  const parts = hote.split("."), cands: string[] = [];
  for (let i = 0; i < parts.length - 1; i++) cands.push(parts.slice(i).join("."));
  const { data } = await sb.from("hop_bloques").select("hote,motif").in("hote", cands).limit(1);
  return data && data.length ? data[0] : null;
}
// Vérification Google Safe Browsing, si une clé est configurée (tm_cfg.gsb_key)
let GSB = "";
async function gsbCle() {
  if (GSB) return GSB;
  GSB = Deno.env.get("GSB_KEY") || "";
  if (!GSB) { const { data } = await sb.from("tm_cfg").select("v").eq("k", "gsb_key").maybeSingle(); GSB = data?.v || "-"; }
  return GSB;
}
async function dangereux(url: string) {
  const k = await gsbCle();
  if (!k || k === "-") return false;
  try {
    const r = await fetch(`https://safebrowsing.googleapis.com/v4/threatMatches:find?key=${k}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({
      client: { clientId: "hoplien", clientVersion: "1.0" },
      threatInfo: { threatTypes: ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE", "POTENTIALLY_HARMFUL_APPLICATION"], platformTypes: ["ANY_PLATFORM"], threatEntryTypes: ["URL"], threatEntries: [{ url }] } }) });
    if (!r.ok) return false;
    const j = await r.json();
    return !!(j.matches && j.matches.length);
  } catch { return false; }
}
async function alerte(sujet: string, lignes: string[]) {
  try {
    const { data } = await sb.from("tm_cfg").select("v").eq("k", "resend_qoaq").maybeSingle();
    if (!data?.v) return;
    await fetch("https://api.resend.com/emails", { method: "POST", headers: { Authorization: `Bearer ${data.v}`, "Content-Type": "application/json" }, body: JSON.stringify({
      from: "Alertes Jérémy <alertes@qui-offre-a-qui.fr>", to: ["juryjeremy@gmail.com"], subject: sujet, text: lignes.join("\n") }) });
  } catch { /* rien */ }
}

// Comptes sans mot de passe : jeton signé envoyé par e-mail
const SECRET = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "x";
const TEST_EMAIL = "test@hoplien.fr";
const EMAIL = /^[^\s@<>"]{1,64}@[^\s@<>"]{1,190}\.[a-z]{2,24}$/i;
const b64u = (x: string) => btoa(unescape(encodeURIComponent(x))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const deb64u = (x: string) => { try { return decodeURIComponent(escape(atob(x.replace(/-/g, "+").replace(/_/g, "/")))); } catch { return ""; } };
async function jeton(email: string) { const exp = Math.floor(Date.now() / 1000) + 180 * 86400; return `${b64u(email)}.${exp}.${(await sha(`hopc|${email}|${exp}|${SECRET}`)).slice(0, 32)}`; }
async function lireJeton(t: string) {
  const m = /^([A-Za-z0-9_-]{4,400})\.(\d{9,11})\.([a-f0-9]{32})$/.exec(String(t || ""));
  if (!m || +m[2] < Date.now() / 1000) return null;
  const e = deb64u(m[1]).toLowerCase();
  if (!EMAIL.test(e) || (await sha(`hopc|${e}|${m[2]}|${SECRET}`)).slice(0, 32) !== m[3]) return null;
  const { data: sup } = await sb.from("hop_supprimes").select("at").eq("email_hash", await sha("hope|" + e)).maybeSingle();
  if (sup && (+m[2] - 180 * 86400) * 1000 <= new Date(sup.at).getTime()) return null;
  return e;
}
function cle() { const a = new Uint8Array(12); crypto.getRandomValues(a); return [...a].map((x) => x.toString(16).padStart(2, "0")).join(""); }
async function envoyer(to: string, sujet: string, html: string, text: string) {
  const { data } = await sb.from("tm_cfg").select("k,v").in("k", ["resend_cvlibre", "resend_qoaq"]);
  const cles: Record<string, string> = {}; (data || []).forEach((x: any) => { cles[x.k] = x.v; });
  const essais: [string, string][] = [["resend_cvlibre", "Hoplien <nepasrepondre@cvlibre.com>"], ["resend_qoaq", "Hoplien <nepasrepondre@qui-offre-a-qui.fr>"]];
  for (const [k, from] of essais) {
    if (!cles[k]) continue;
    try {
      const r = await fetch("https://api.resend.com/emails", { method: "POST", headers: { Authorization: `Bearer ${cles[k]}`, "Content-Type": "application/json" }, body: JSON.stringify({ from, to: [to], reply_to: "contact@hoplien.fr", subject: sujet, html, text }) });
      if (r.ok) return true;
      console.log("resend", from, (await r.text()).slice(0, 200));
    } catch (e) { console.log("resend", String(e).slice(0, 200)); }
  }
  return false;
}
async function mesLiens(email: string) {
  const { data: ls } = await sb.from("hop_links").select("code,url,created_at,clicks,last_click,statut").eq("compte", email).order("created_at", { ascending: false }).limit(300);
  const codes = (ls || []).map((x) => x.code);
  const depuis = new Date(Date.now() - 30 * 864e5).toISOString().slice(0, 10);
  const { data: cs } = codes.length ? await sb.from("hop_clicks").select("code,day,n").in("code", codes).gte("day", depuis) : { data: [] as any[] };
  const parCode: Record<string, Record<string, number>> = {};
  (cs || []).forEach((c: any) => { (parCode[c.code] ||= {})[c.day] = c.n; });
  return (ls || []).map((l) => ({ ...l, jours: parCode[l.code] || {} }));
}
// Le compte de Jérémy est Pro d'office, sauf si tm_cfg.hop_jeremy_gratuit = 1 (pour voir la version gratuite)
async function jeremyPro(em: string) {
  if (em !== "juryjeremy@gmail.com") return false;
  const { data } = await sb.from("tm_cfg").select("v").eq("k", "hop_jeremy_gratuit").maybeSingle();
  return data?.v !== "1";
}
async function estPro(em: string) {
  if (await jeremyPro(em)) return true;
  const { data: k } = await sb.from("hop_comptes").select("pro_jusqu").eq("email", em).maybeSingle();
  return !!k?.pro_jusqu && new Date(k.pro_jusqu).getTime() > Date.now();
}
// Page lien en bio (hoplien.fr/@nom) : gratuite avec une pub en bas, sans pub en Pro
const NOM_BIO = /^[a-z0-9][a-z0-9._-]{1,28}[a-z0-9]$/;
const THEMES = new Set(["bleu", "nuit", "noir", "blanc", "sable", "menthe", "rose", "coucher", "ocean", "foret", "lavande", "citron", "bonbon", "minuit", "aurore", "papier"]);
const THEMES_GRATUITS = new Set(["bleu", "nuit", "noir", "blanc"]);
const HEX = /^#[0-9a-f]{6}$/i;
const IMG = /^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/;
const RESEAUX = new Set(["instagram", "tiktok", "youtube", "facebook", "x", "linkedin", "whatsapp", "snapchat", "pinterest", "twitch", "spotify", "threads", "telegram", "discord", "github", "bluesky", "email", "site"]);
const JOUR = /^\d{4}-\d{2}-\d{2}$/;
function perso(x: any) {
  const o: Record<string, string | number> = {};
  for (const k of ["fond", "fond2", "texte", "bouton", "bouton_texte", "ombre"]) if (HEX.test(x?.[k])) o[k] = String(x[k]).toLowerCase();
  const un = (k: string, l: string[]) => { if (l.includes(x?.[k])) o[k] = x[k]; };
  un("fond_type", ["uni", "degrade", "image", "motif"]); un("motif", ["points", "grille", "vagues", "diagonales", "confettis"]);
  un("style", ["plein", "contour", "ombre", "doux", "verre", "neon", "minimal"]); un("forme", ["carre", "arrondi", "pilule"]);
  un("police", ["moderne", "classique", "ronde", "machine", "manuscrite", "affiche", "elegante", "geometrique", "douce", "impact", "magazine", "retro"]);
  un("photo_forme", ["rond", "carre"]); un("photo_taille", ["petite", "moyenne", "grande"]); un("reseaux_pos", ["haut", "bas"]);
  un("animation", ["aucune", "pulse", "brille", "secoue", "rebond"]); un("layout", ["classique", "banniere", "gauche"]); un("liens_layout", ["liste", "grille"]);
  un("taille_texte", ["petit", "normal", "grand"]);
  const a = Number(x?.angle); if (Number.isInteger(a) && a >= 0 && a <= 360) o.angle = a;
  const v = Number(x?.voile); if (Number.isInteger(v) && v >= 0 && v <= 80) o.voile = v;
  const e = Number(x?.en_avant); if (Number.isInteger(e) && e >= 0 && e < 30) o.en_avant = e;
  if (typeof x?.fond_img === "string" && IMG.test(x.fond_img) && x.fond_img.length <= 260000) o.fond_img = x.fond_img;
  const st = propre(x?.seo_titre, 70), sd = propre(x?.seo_desc, 170);
  if (st) o.seo_titre = st; if (sd) o.seo_desc = sd;
  return o;
}
const propre = (x: unknown, n: number) => String(x || "").replace(/[\u0000-\u0009\u000b-\u001f\u007f]/g, "").trim().slice(0, n);

Deno.serve(async (req) => {
  const H = cors(req);
  const J = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { ...H, "Content-Type": "application/json", "Cache-Control": "no-store" } });
  if (req.method === "OPTIONS") return new Response(null, { headers: H });
  if (req.method !== "POST") return J({ ok: false }, 405);
  // Ping Gumroad (relayé par gumroad-ping) : Hoplien Pro s'active tout seul.
  // La clé secrète est dans tm_cfg (hop_ping_key), jamais dans ce fichier.
  const pk = new URL(req.url).searchParams.get("gumroad");
  if (pk) {
    const { data: kc } = await sb.from("tm_cfg").select("v").eq("k", "hop_ping_key").maybeSingle();
    if (!kc?.v || pk !== kc.v) return J({ ok: false }, 403);
    const f = new URLSearchParams(await req.text());
    const perm = `${f.get("product_permalink") || ""} ${f.get("permalink") || ""} ${f.get("product_name") || ""}`;
    if (!/hoplien-pro|ulcabp|Hoplien Pro/i.test(perm)) return J({ ok: true, skip: true });
    const body: Record<string, string> = {}; f.forEach((v, k) => { body[k] = v; });
    await sb.from("hop_pings").insert({ body });
    const gid = f.get("url_params[hop]") || "";
    const mail = String(f.get("email") || "").toLowerCase().trim();
    let k: any = null;
    if (/^[0-9a-f-]{36}$/.test(gid)) k = (await sb.from("hop_comptes").select("email,pro_jusqu").eq("gid", gid).maybeSingle()).data;
    if (!k && EMAIL.test(mail)) k = (await sb.from("hop_comptes").select("email,pro_jusqu").eq("email", mail).maybeSingle()).data;
    if (!k) { await alerte("⚠️ Hoplien Pro : paiement sans compte trouvé", [`E-mail Gumroad : ${mail}`, "Demande à Claude d'activer le bon compte."]); return J({ ok: false }); }
    const avant = k.pro_jusqu ? new Date(k.pro_jusqu).getTime() : 0;
    if (avant > Date.parse("2090-01-01")) return J({ ok: true });
    const rembourse = f.get("refunded") === "true" || f.get("disputed") === "true" || f.get("chargebacked") === "true";
    const essai = Number(f.get("price") || "1") === 0 || !!f.get("free_trial_ends_at") || f.get("is_free_trial_purchase") === "true";
    const jusqu = rembourse ? Date.now() : Math.max(avant, Date.now() + (essai ? 8 : 35) * 864e5);
    const sub = String(f.get("subscription_id") || "").replace(/[^A-Za-z0-9_=-]/g, "").slice(0, 80);
    await sb.from("hop_comptes").update({ pro_jusqu: new Date(jusqu).toISOString(), pro_demande: null, ...(sub ? { gr_sub: sub } : {}) }).eq("email", k.email);
    await alerte(rembourse ? `↩️ Hoplien Pro : remboursement (${k.email})` : essai ? `🆓 Hoplien Pro : essai gratuit démarré (${k.email})` : `💶 Hoplien Pro : paiement reçu (${k.email})`, [`Compte : ${k.email}`, `Pro jusqu'au : ${new Date(jusqu).toLocaleDateString("fr-FR")}`, "Activation automatique, rien à faire."]);
    return J({ ok: true });
  }
  let b: any;
  try { b = await req.json(); } catch { return J({ ok: false, raison: "format" }, 400); }
  const ip = req.headers.get("cf-connecting-ip") || req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || "?";
  // Appels internes du connecteur IA (hop-mcp) : toutes les demandes viennent du même serveur,
  // donc les limites s'appliquent par compte ("qui") au lieu de l'adresse IP.
  const interne = req.headers.get("x-hop-interne") === (await sha("interne|" + SECRET)).slice(0, 40);
  const ipH = interne ? await sha("mcp|" + String(req.headers.get("x-hop-qui") || "anon").slice(0, 254)) : await sha("hop|" + ip);

  if (b.action === "signaler") {
    const m = /([a-z0-9-]{3,40})\/?$/.exec(String(b.code || "").trim().toLowerCase());
    if (!m) return J({ ok: false, raison: "code" }, 400);
    const { count } = await sb.from("hop_reports").select("id", { count: "exact", head: true }).eq("ip_hash", ipH).gte("created_at", new Date(Date.now() - 3600e3).toISOString());
    if ((count || 0) >= 10) return J({ ok: false, raison: "limite" }, 429);
    const { data: l } = await sb.from("hop_links").select("code,url,statut").eq("code", m[1]).maybeSingle();
    if (!l) return J({ ok: false, raison: "inconnu" }, 404);
    await sb.from("hop_reports").insert({ code: l.code, motif: String(b.motif || "").slice(0, 300), ip_hash: ipH });
    const { data: rs } = await sb.from("hop_reports").select("ip_hash").eq("code", l.code);
    const n = new Set((rs || []).map((x) => x.ip_hash)).size;
    if (n >= 3 && l.statut === "ok") await sb.from("hop_links").update({ statut: "bloque", raison: "signalements" }).eq("code", l.code);
    await alerte(`🚩 Hoplien : lien signalé (${l.code})`, [`Lien : ${SITE}/${l.code}`, `Destination : ${l.url}`, `Motif : ${String(b.motif || "non précisé").slice(0, 300)}`, `Signalements : ${n}${n >= 3 ? " (bloqué automatiquement)" : ""}`]);
    return J({ ok: true });
  }

  if (b.action === "connexion") {
    const em = String(b.email || "").trim().toLowerCase().slice(0, 254);
    if (!EMAIL.test(em)) return J({ ok: false, raison: "email" }, 400);
    // 1er janv. 2027 (Jeremy) : compte de démonstration pour la vérification Apple de l'appli iPhone (code fixe dans tm_cfg hop_test_code, aucun e-mail envoyé)
    if (em === TEST_EMAIL) return J({ ok: true });
    const en = b.lang === "en";
    const eh = await sha("hope|" + em), dep = new Date(Date.now() - 3600e3).toISOString();
    const { count: ni } = await sb.from("hop_envois").select("id", { count: "exact", head: true }).eq("ip_hash", ipH).gte("at", dep);
    const { count: ne } = await sb.from("hop_envois").select("id", { count: "exact", head: true }).eq("email_hash", eh).gte("at", dep);
    if ((ni || 0) >= 8 || (ne || 0) >= 3) return J({ ok: false, raison: "limite" }, 429);
    await sb.from("hop_envois").insert({ email_hash: eh, ip_hash: ipH });
    const code = String(100000 + (crypto.getRandomValues(new Uint32Array(1))[0] % 900000));
    await sb.from("hop_codes").upsert({ email: em, code_hash: await sha(`hopk|${em}|${code}|${SECRET}`), expire: new Date(Date.now() + 15 * 60e3).toISOString(), essais: 0 }, { onConflict: "email" });
    const html = `<!doctype html><html lang="fr"><body style="margin:0;background:#EDF1FF"><div style="font-family:Arial,Helvetica,sans-serif;max-width:520px;margin:0 auto;background:#fff;color:#12173A;padding:28px 24px"><p style="margin:0 0 18px;font-size:22px;font-weight:bold">hop<span style="color:#2F4BFF">/</span>lien</p><h1 style="font-size:22px;margin:0 0 12px">Votre code de connexion</h1><p style="font-size:15px;line-height:1.5;margin:0 0 16px">Entrez ce code sur Hoplien pour ouvrir votre compte :</p><p style="font-size:36px;font-weight:bold;letter-spacing:8px;margin:0 0 16px;color:#2F4BFF">${code}</p><p style="font-size:13px;color:#5A6185;line-height:1.5;margin:0">Ce code est valable 15 minutes. Vous n'avez rien demandé ? Ignorez ce message : sans le code, personne ne peut entrer.</p><p style="font-size:12px;color:#5A6185;margin:16px 0 0">Hoplien, raccourcisseur de liens gratuit (hoplien.fr), un service de l'éditeur de CVLibre. Cet e-mail est envoyé automatiquement, merci de ne pas y répondre. Un souci ? Écrivez à <a href="mailto:contact@hoplien.fr" style="color:#2F4BFF">contact@hoplien.fr</a>.</p></div></body></html>`;
    const ok = en ? await envoyer(em, `${code} is your Hoplien sign-in code`, `<!doctype html><html lang="en"><body style="margin:0;background:#EDF1FF"><div style="font-family:Arial,Helvetica,sans-serif;max-width:520px;margin:0 auto;background:#fff;color:#12173A;padding:28px 24px"><p style="margin:0 0 18px;font-size:22px;font-weight:bold">Hoplien</p><p style="margin:0 0 8px">Your sign-in code:</p><p style="margin:0 0 18px;font-size:34px;font-weight:bold;letter-spacing:6px">${code}</p><p style="margin:0;color:#5A6283;font-size:13px">Valid for 15 minutes. Did not ask for it? Ignore this email.</p></div></body></html>`, `Your Hoplien sign-in code: ${code}\n\nValid for 15 minutes. Did not ask for it? Ignore this email.`) : await envoyer(em, `${code} : votre code de connexion Hoplien`, html, `Votre code de connexion Hoplien : ${code}\n\nValable 15 minutes. Vous n'avez rien demandé ? Ignorez ce message.\n\nE-mail automatique, merci de ne pas y répondre. Un souci ? contact@hoplien.fr`);
    return J({ ok });
  }
  if (b.action === "verifier") {
    const em = String(b.email || "").trim().toLowerCase().slice(0, 254);
    const code = String(b.code || "").replace(/\D/g, "");
    if (em === TEST_EMAIL) {
      const { data: tc } = await sb.from("tm_cfg").select("v").eq("k", "hop_test_code").maybeSingle();
      if (!tc?.v || code !== String(tc.v)) return J({ ok: false, raison: "code", reste: 4 }, 400);
      await sb.from("hop_comptes").upsert({ email: em, last_login: new Date().toISOString() }, { onConflict: "email" });
      return J({ ok: true, t: await jeton(em) });
    }
    const { data: c } = await sb.from("hop_codes").select("code_hash,expire,essais").eq("email", em).maybeSingle();
    if (!c || new Date(c.expire).getTime() < Date.now()) return J({ ok: false, raison: "expire" }, 400);
    if (c.essais >= 5) return J({ ok: false, raison: "essais" }, 429);
    if ((await sha(`hopk|${em}|${code}|${SECRET}`)) !== c.code_hash) {
      await sb.from("hop_codes").update({ essais: c.essais + 1 }).eq("email", em);
      return J({ ok: false, raison: "code", reste: 4 - c.essais }, 400);
    }
    await sb.from("hop_codes").delete().eq("email", em);
    await sb.from("hop_comptes").upsert({ email: em, last_login: new Date().toISOString() }, { onConflict: "email" });
    return J({ ok: true, t: await jeton(em) });
  }
  if (b.action === "supprimer_compte") {
    const em = await lireJeton(b.t);
    if (!em) return J({ ok: false, raison: "jeton" }, 401);
    const { data: ls } = await sb.from("hop_links").select("code").eq("compte", em);
    const codes = (ls || []).map((x) => x.code);
    if (codes.length) { await sb.from("hop_clicks").delete().in("code", codes); await sb.from("hop_links").delete().in("code", codes); }
    const { data: bios } = await sb.from("hop_bio").select("nom").eq("email", em);
    if (bios && bios.length) { await sb.from("hop_bio_stats").delete().in("nom", bios.map((x: any) => x.nom)); await sb.from("hop_bio").delete().eq("email", em); }
    const eh = await sha("hope|" + em);
    await sb.from("hop_codes").delete().eq("email", em);
    await sb.from("hop_envois").delete().eq("email_hash", eh);
    await sb.from("hop_comptes").delete().eq("email", em);
    await sb.from("hop_abonnes").delete().eq("email", em);
    await sb.from("hop_supprimes").upsert({ email_hash: eh, at: new Date().toISOString() }, { onConflict: "email_hash" });
    return J({ ok: true, liens: codes.length });
  }
  if (b.action === "cle_ia" || b.action === "cle_ia_nouvelle") {
    const em = await lireJeton(b.t);
    if (!em) return J({ ok: false, raison: "jeton" }, 401);
    const { data: c } = await sb.from("hop_comptes").select("mcp_cle").eq("email", em).maybeSingle();
    let k = c?.mcp_cle || "";
    if (!k || b.action === "cle_ia_nouvelle") {
      const a = new Uint8Array(20); crypto.getRandomValues(a); k = [...a].map((x) => x.toString(16).padStart(2, "0")).join("");
      await sb.from("hop_comptes").upsert({ email: em, mcp_cle: k }, { onConflict: "email" });
    }
    return J({ ok: true, url: `https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/hop-mcp/k/${k}` });
  }
  // Pages lien en bio : 1 page en gratuit, jusqu'à 10 en Pro. Lecture (avec stats 30 jours), enregistrement, suppression
  if (b.action === "bio_get" || b.action === "bio_save" || b.action === "bio_suppr") {
    const em = await lireJeton(b.t);
    if (!em) return J({ ok: false, raison: "jeton" }, 401);
    const pro = await estPro(em);
    const { data: mes } = await sb.from("hop_bio").select("nom").eq("email", em);
    const noms = (mes || []).map((x: any) => x.nom);
    let choisi = "";
    if (b.action === "bio_suppr") {
      const n = String(b.nom || "");
      if (noms.includes(n)) { await sb.from("hop_bio_stats").delete().eq("nom", n); await sb.from("hop_bio").delete().eq("email", em).eq("nom", n); }
    }
    if (b.action === "bio_save") {
      const p = b.page || {};
      const ancien = noms.includes(String(p.ancien || "")) ? String(p.ancien) : "";
      if (!ancien && noms.length >= (pro ? 10 : 1)) return J({ ok: false, raison: pro ? "max" : "pro_multi" }, 403);
      const nom = String(p.nom || "").toLowerCase().trim().replace(/^@/, "");
      if (!NOM_BIO.test(nom)) return J({ ok: false, raison: "nom" }, 400);
      if (RESERVES.has(nom)) return J({ ok: false, raison: "reserve" }, 400);
      if (nom !== ancien) {
        const { data: pris } = await sb.from("hop_bio").select("email").eq("nom", nom).maybeSingle();
        if (pris) return J({ ok: false, raison: "pris" }, 409);
      }
      let photo: string | null = p.photo ? String(p.photo) : null;
      if (photo && (!/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(photo) || photo.length > 120000)) return J({ ok: false, raison: "photo" }, 400);
      const liens: any[] = [];
      for (const l of (Array.isArray(p.liens) ? p.liens.slice(0, 30) : [])) {
        const t = propre(l?.t, 60);
        if (l?.s) { if (t) liens.push({ s: 1, t }); continue; }
        if (!String(l?.u || "").trim()) continue;
        const c = nettoyer(l?.u);
        if (c.refus) return J({ ok: false, raison: "lien", lien: t || String(l?.u || "").slice(0, 60) }, 400);
        if (await bloque(c.hote!)) return J({ ok: false, raison: "interdit", lien: t || c.hote }, 400);
        const e = propre(l?.e, 8).replace(/[<>&"]/g, "");
        const im = typeof l?.i === "string" && (l.i === "auto" || (IMG.test(l.i) && l.i.length <= 30000)) ? l.i : "";
        const plus: Record<string, unknown> = {};
        if (l?.h) plus.h = 1;
        if (pro && l?.v && /(youtube\.com|youtu\.be|open\.spotify\.com)/.test(c.hote!)) plus.v = 1;
        if (pro && JOUR.test(String(l?.d1 || ""))) plus.d1 = l.d1;
        if (pro && JOUR.test(String(l?.d2 || ""))) plus.d2 = l.d2;
        liens.push({ t: t || c.hote!, u: c.url!, ...(e ? { e } : {}), ...(im ? { i: im } : {}), ...plus });
      }
      const reseaux: { k: string; u: string }[] = [];
      for (const r of (Array.isArray(p.reseaux) ? p.reseaux.slice(0, 18) : [])) {
        if (!RESEAUX.has(r?.k) || !String(r?.u || "").trim()) continue;
        if (r.k === "email") { const m = String(r.u).trim().replace(/^mailto:/i, "").slice(0, 254); if (!EMAIL.test(m)) return J({ ok: false, raison: "lien", lien: "e-mail" }, 400); reseaux.push({ k: "email", u: "mailto:" + m }); continue; }
        const c = nettoyer(r.u);
        if (c.refus) return J({ ok: false, raison: "lien", lien: r.k }, 400);
        if (await bloque(c.hote!)) return J({ ok: false, raison: "interdit", lien: r.k }, 400);
        reseaux.push({ k: r.k, u: c.url! });
      }
      for (const l of liens) if (l.u && await dangereux(l.u)) return J({ ok: false, raison: "interdit", lien: l.t }, 400);
      const ligne = { email: em, nom, titre: propre(p.titre, 60), bio: propre(p.bio, 240), photo, theme: THEMES.has(p.theme) && (pro || THEMES_GRATUITS.has(p.theme)) ? p.theme : "bleu", perso: pro ? perso(p.perso) : {}, liens, reseaux, maj: new Date().toISOString() };
      const { error } = ancien ? await sb.from("hop_bio").update(ligne).eq("email", em).eq("nom", ancien) : await sb.from("hop_bio").insert(ligne);
      if (error) { const dup = String(error.code).startsWith("23505"); return J({ ok: false, raison: dup ? "pris" : "serveur" }, dup ? 409 : 500); }
      if (ancien && ancien !== nom) await sb.from("hop_bio_stats").update({ nom }).eq("nom", ancien);
      choisi = nom;
    }
    const { data: pgs } = await sb.from("hop_bio").select("nom,titre,bio,photo,theme,perso,liens,reseaux").eq("email", em).order("cree");
    const pages = pgs || [];
    const stats: Record<string, { vues: number; clics: Record<string, number> }> = {};
    if (pages.length) {
      const dep = new Date(Date.now() - 30 * 864e5).toISOString().slice(0, 10);
      const { data: st } = await sb.from("hop_bio_stats").select("nom,i,n").in("nom", pages.map((x: any) => x.nom)).gte("day", dep).limit(20000);
      (st || []).forEach((x: any) => { const o = (stats[x.nom] ||= { vues: 0, clics: {} }); if (x.i < 0) o.vues += x.n; else o.clics[x.i] = (o.clics[x.i] || 0) + x.n; });
    }
    const page = pages.find((x: any) => x.nom === choisi) || pages[0] || null;
    return J({ ok: true, pro, max: pro ? 10 : 1, pages, stats, choisi: choisi || (page ? page.nom : null), page, stat: page ? stats[page.nom] || { vues: 0, clics: {} } : null });
  }
  // Newsletter : inscription avec confirmation par e-mail (double opt-in), désinscription en un clic
  if (b.action === "nl_inscrire") {
    const em = String(b.email || "").trim().toLowerCase().slice(0, 254);
    if (!EMAIL.test(em)) return J({ ok: false, raison: "email" }, 400);
    const { data: deja } = await sb.from("hop_abonnes").select("confirme,actif,jeton").eq("email", em).maybeSingle();
    if (deja?.confirme && deja.actif) return J({ ok: true, deja: true });
    const eh = await sha("hopnl|" + em), dep = new Date(Date.now() - 3600e3).toISOString();
    const { count: ni } = await sb.from("hop_envois").select("id", { count: "exact", head: true }).eq("ip_hash", ipH).gte("at", dep);
    const { count: ne } = await sb.from("hop_envois").select("id", { count: "exact", head: true }).eq("email_hash", eh).gte("at", dep);
    if ((ni || 0) >= 8 || (ne || 0) >= 2) return J({ ok: false, raison: "limite" }, 429);
    await sb.from("hop_envois").insert({ email_hash: eh, ip_hash: ipH });
    const j = deja?.jeton || cle() + cle();
    await sb.from("hop_abonnes").upsert({ email: em, jeton: j, actif: true, source: String(b.src || "site").slice(0, 30) }, { onConflict: "email" });
    const lien = `${SITE}/newsletter/?c=${j}`;
    const html = `<!doctype html><html lang="fr"><body style="margin:0;background:#EDF1FF"><div style="font-family:Arial,Helvetica,sans-serif;max-width:520px;margin:0 auto;background:#fff;color:#12173A;padding:28px 24px"><p style="margin:0 0 18px;font-size:22px;font-weight:bold">hop<span style="color:#2F4BFF">/</span>lien</p><h1 style="font-size:22px;margin:0 0 12px">Confirmez votre inscription</h1><p style="font-size:15px;line-height:1.5;margin:0 0 18px">Un clic pour recevoir les nouveautés et astuces Hoplien, au maximum 2 e-mails par mois.</p><p style="margin:0 0 18px"><a href="${lien}" style="display:inline-block;background:#2F4BFF;color:#fff;text-decoration:none;font-weight:bold;padding:13px 20px;border-radius:12px">Oui, je confirme</a></p><p style="font-size:12px;color:#5A6185;margin:0">Vous n'avez rien demandé ? Ignorez ce message : sans clic, vous ne recevrez rien.</p></div></body></html>`;
    const ok = await envoyer(em, "Confirmez votre inscription aux nouveautés Hoplien", html, `Confirmez votre inscription aux nouveautés Hoplien : ${lien}\n\nVous n'avez rien demandé ? Ignorez ce message.`);
    return J({ ok });
  }
  // Depuis le compte : l'adresse est déjà vérifiée par le code de connexion, l'inscription est donc directe
  if (b.action === "nl_compte") {
    const em = await lireJeton(b.t);
    if (!em) return J({ ok: false, raison: "jeton" }, 401);
    if (b.on) {
      const { data: d } = await sb.from("hop_abonnes").select("jeton").eq("email", em).maybeSingle();
      await sb.from("hop_abonnes").upsert({ email: em, jeton: d?.jeton || cle() + cle(), confirme: true, actif: true, confirme_at: new Date().toISOString(), source: "compte" }, { onConflict: "email" });
    } else await sb.from("hop_abonnes").update({ actif: false }).eq("email", em);
    return J({ ok: true, nl: !!b.on });
  }
  if (b.action === "nl_confirmer" || b.action === "nl_stop") {
    const j = String(b.j || "");
    if (!/^[a-f0-9]{48}$/.test(j)) return J({ ok: false, raison: "lien" }, 400);
    const maj = b.action === "nl_confirmer" ? { confirme: true, actif: true, confirme_at: new Date().toISOString() } : { actif: false };
    const { data } = await sb.from("hop_abonnes").update(maj).eq("jeton", j).select("email");
    return J({ ok: !!(data && data.length) });
  }
  // Statistiques détaillées (offre Pro, et compte de Jérémy) : 12 mois, sources des clics, appareils
  if (b.action === "stats_pro") {
    const em = await lireJeton(b.t);
    if (!em) return J({ ok: false, raison: "jeton" }, 401);
    const { data: k } = await sb.from("hop_comptes").select("pro_jusqu").eq("email", em).maybeSingle();
    const pro = (!!k?.pro_jusqu && new Date(k.pro_jusqu).getTime() > Date.now()) || await jeremyPro(em);
    if (!pro) return J({ ok: false, raison: "pro" }, 403);
    const { data: ls } = await sb.from("hop_links").select("code").eq("compte", em).limit(300);
    const codes = (ls || []).map((x) => x.code);
    const depuis = new Date(Date.now() - 365 * 864e5).toISOString().slice(0, 10);
    type S = Record<string, number>;
    const par: Record<string, { mois: S; jours: S; src: S; dev: S; tz: S; heure: S; os: S }> = {};
    const ajout = (o: S, c: string, n: number) => { o[c] = (o[c] || 0) + n; };
    const de = (c: string) => (par[c] ||= { mois: {}, jours: {}, src: {}, dev: {}, tz: {}, heure: {}, os: {} });
    if (codes.length) {
      const { data: cs } = await sb.from("hop_clicks").select("code,day,n").in("code", codes).gte("day", depuis).limit(20000);
      (cs || []).forEach((x: any) => { ajout(de(x.code).mois, String(x.day).slice(0, 7), x.n); ajout(de(x.code).jours, String(x.day), x.n); });
      const { data: es } = await sb.from("hop_clicks_ext").select("code,k,v,n").in("code", codes).gte("day", depuis).limit(20000);
      (es || []).forEach((x: any) => { const o = (de(x.code) as any)[x.k]; if (o) ajout(o, x.v, x.n); });
      const { data: ds } = await sb.from("hop_clicks_det").select("code,src,dev,n").in("code", codes).gte("day", depuis).limit(20000);
      (ds || []).forEach((x: any) => { ajout(de(x.code).src, x.src, x.n); ajout(de(x.code).dev, x.dev, x.n); });
    }
    return J({ ok: true, liens: par });
  }
  // Après un paiement 1TPE : le client signale son achat, son compte passe « en attente » jusqu'à la validation manuelle
  if (b.action === "pro_demande") {
    const em = await lireJeton(b.t);
    if (!em) return J({ ok: false, raison: "jeton" }, 401);
    const { data: k } = await sb.from("hop_comptes").select("pro_jusqu,pro_demande").eq("email", em).maybeSingle();
    const dejaPro = !!k?.pro_jusqu && new Date(k.pro_jusqu).getTime() > Date.now();
    const recent = !!k?.pro_demande && Date.now() - new Date(k.pro_demande).getTime() < 3600e3;
    if (!recent) {
      await sb.from("hop_comptes").upsert({ email: em, pro_demande: new Date().toISOString() }, { onConflict: "email" });
      await alerte(`💳 Hoplien Pro : paiement à valider (${em})`, [`Compte : ${em}`, dejaPro ? "Déjà Pro : c'est sans doute un renouvellement." : "Compte gratuit pour l'instant.", "Vérifie la vente sur 1TPE, puis demande à Claude d'activer le compte Pro."]);
    }
    return J({ ok: true });
  }
  if (b.action === "moi" || b.action === "supprimer") {
    const em = await lireJeton(b.t);
    if (!em) return J({ ok: false, raison: "jeton" }, 401);
    await sb.from("hop_comptes").upsert({ email: em, last_login: new Date().toISOString() }, { onConflict: "email" });
    if (b.action === "supprimer") {
      const c = String(b.code || "");
      if (SLUG.test(c)) await sb.from("hop_links").delete().eq("code", c).eq("compte", em);
    } else {
      const rat = (Array.isArray(b.liens) ? b.liens.slice(0, 100) : []).filter((x: any) => /^[a-z0-9]{5}$/.test(x?.code) && /^[a-f0-9]{24}$/.test(x?.cle));
      for (const x of rat) await sb.from("hop_links").update({ compte: em }).eq("code", x.code).eq("cle", x.cle).is("compte", null);
    }
    const { data: k } = await sb.from("hop_comptes").select("pro_jusqu,pro_demande,gid,gr_sub").eq("email", em).maybeSingle();
    const pro = (!!k?.pro_jusqu && new Date(k.pro_jusqu).getTime() > Date.now()) || await jeremyPro(em);
    const attente = !!k?.pro_demande && Date.now() - new Date(k.pro_demande).getTime() < 30 * 864e5;
    const { data: ab } = await sb.from("hop_abonnes").select("confirme,actif").eq("email", em).maybeSingle();
    return J({ ok: true, email: em, gid: k?.gid || null, gr_sub: k?.gr_sub || null, pro, pro_jusqu: pro ? k?.pro_jusqu || null : null, pro_attente: attente && !pro, nl: !!(ab?.confirme && ab.actif), liens: await mesLiens(em) });
  }

  if (b.action !== "creer") return J({ ok: false }, 400);
  const c = nettoyer(b.url);
  if (c.refus) return J({ ok: false, raison: c.refus }, 400);
  const bl = await bloque(c.hote!);
  if (bl) return J({ ok: false, raison: bl.motif === "raccourcisseur" ? "raccourcisseur" : bl.motif === "boucle" ? "boucle" : "interdit" }, 400);

  const depuisH = new Date(Date.now() - 3600e3).toISOString(), depuisJ = new Date(Date.now() - 86400e3).toISOString();
  const { data: deja } = await sb.from("hop_links").select("code").eq("ip_hash", ipH).eq("url", c.url!).eq("statut", "ok").gte("created_at", depuisJ).limit(1);
  const compte = b.t ? await lireJeton(b.t) : null;
  let alias = "";
  if (b.alias) {
    if (!compte) return J({ ok: false, raison: "compte" }, 401);
    alias = slugifier(b.alias);
    if (!SLUG.test(alias)) return J({ ok: false, raison: "alias" }, 400);
    if (RESERVES.has(alias)) return J({ ok: false, raison: "reserve" }, 400);
    const { data: pris } = await sb.from("hop_links").select("code").eq("code", alias).maybeSingle();
    if (pris) return J({ ok: false, raison: "pris", alias }, 409);
  }
  if (deja && deja.length && !compte) return J({ ok: true, code: deja[0].code, court: `${SITE}/${deja[0].code}`, url: c.url, deja: true });
  const { count: nh } = await sb.from("hop_links").select("code", { count: "exact", head: true }).eq("ip_hash", ipH).gte("created_at", depuisH);
  const { count: nj } = await sb.from("hop_links").select("code", { count: "exact", head: true }).eq("ip_hash", ipH).gte("created_at", depuisJ);
  if ((nh || 0) >= MAX_HEURE || (nj || 0) >= MAX_JOUR) return J({ ok: false, raison: "limite" }, 429);

  if (await dangereux(c.url!)) {
    await sb.from("hop_bloques").upsert({ hote: c.hote!, motif: "google safe browsing" });
    return J({ ok: false, raison: "dangereux" }, 400);
  }

  if (alias) {
    const kc = cle();
    const { error } = await sb.from("hop_links").insert({ code: alias, url: c.url, hote: c.hote, ip_hash: ipH, cle: kc, compte, perso: true });
    if (!error) return J({ ok: true, code: alias, cle: kc, court: `${SITE}/${alias}`, url: c.url, compte: true });
    if (String(error.code).startsWith("23505")) return J({ ok: false, raison: "pris", alias }, 409);
    return J({ ok: false, raison: "serveur" }, 500);
  }
  for (let essai = 0; essai < 6; essai++) {
    const k = code();
    if (RESERVES.has(k)) continue;
    const kc = cle();
    const { error } = await sb.from("hop_links").insert({ code: k, url: c.url, hote: c.hote, ip_hash: ipH, cle: kc, compte });
    if (!error) return J({ ok: true, code: k, cle: kc, court: `${SITE}/${k}`, url: c.url, compte: !!compte });
    if (!String(error.code).startsWith("23505")) return J({ ok: false, raison: "serveur" }, 500);
  }
  return J({ ok: false, raison: "serveur" }, 500);
});
