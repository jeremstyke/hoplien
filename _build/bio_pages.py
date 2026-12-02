# Crée une vraie page par nom (hoplien.fr/@nom/) pour que le partage sur les réseaux
# affiche le nom, la présentation et une image de la personne.
# Lancé toutes les 30 minutes par .github/workflows/bio.yml. La page reste vivante grâce à
# assets/bio.js, qui recharge le contenu à jour ; ce fichier ne sert qu'à l'aperçu et au repli.
import base64, html, io, json, os, shutil, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SB = "https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/rpc/hop_bio_liste"
KEY = "sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe"
THEMES = {"bleu": ("#EDF1FF", "#12173A", "#2F4BFF"), "nuit": ("#12173A", "#FFFFFF", "#8FA2FF"), "sable": ("#F3EBDD", "#3A2A1A", "#B4572E"),
          "menthe": ("#DDF3EA", "#10382A", "#1E8A5E"), "rose": ("#FCE4EC", "#4A1530", "#D63A7A"), "noir": ("#000000", "#FFFFFF", "#FFFFFF")}
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT2 = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def lire():
    if os.environ.get("BIO_JSON"):
        return json.load(open(os.environ["BIO_JSON"]))
    r = urllib.request.Request(SB, data=b"{}", headers={"apikey": KEY, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=30))

def clair(h):
    n = int(h[1:], 16)
    return 0.299 * (n >> 16) + 0.587 * (n >> 8 & 255) + 0.114 * (n & 255) > 150

def couleurs(p):
    f, e, a = THEMES.get(p.get("theme"), THEMES["bleu"])
    x = p.get("perso") or {}
    if x.get("fond"):
        f = x["fond"]; e = "#12173A" if clair(f) else "#FFFFFF"; a = x.get("bouton") or e
    return f, e, a

def image(p, dest):
    from PIL import Image, ImageDraw, ImageFont
    f, e, a = couleurs(p)
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), f)
    d = ImageDraw.Draw(im)
    av = 260
    ax, ay = 110, (H - av) // 2
    ph = None
    if p.get("photo", "") and "," in p["photo"]:
        try:
            ph = Image.open(io.BytesIO(base64.b64decode(p["photo"].split(",", 1)[1]))).convert("RGB").resize((av, av))
        except Exception:
            ph = None
    m = Image.new("L", (av, av), 0); ImageDraw.Draw(m).ellipse((0, 0, av - 1, av - 1), fill=255)
    d.ellipse((ax - 8, ay - 8, ax + av + 7, ay + av + 7), fill=a)
    if ph:
        im.paste(ph, (ax, ay), m)
    else:
        d.ellipse((ax, ay, ax + av - 1, ay + av - 1), fill=a)
        lettre = (p.get("titre") or p["nom"]).strip()[:1].upper() or "?"
        fl = ImageFont.truetype(FONT, 130)
        d.text((ax + av / 2, ay + av / 2), lettre, font=fl, fill=f, anchor="mm")
    x0, larg = ax + av + 70, W - (ax + av + 70) - 80
    titre = p.get("titre") or "@" + p["nom"]
    taille = 72
    ft = ImageFont.truetype(FONT, taille)
    while d.textlength(titre, font=ft) > larg and taille > 40:
        taille -= 4; ft = ImageFont.truetype(FONT, taille)
    while d.textlength(titre, font=ft) > larg and len(titre) > 4:
        titre = titre[:-2].rstrip() + "…"
    d.text((x0, H / 2 - 30), titre, font=ft, fill=e, anchor="ls")
    fs = ImageFont.truetype(FONT2, 38)
    d.text((x0, H / 2 + 40), "hoplien.fr/@" + p["nom"], font=fs, fill=a if a != f else e, anchor="ls")
    n = len([l for l in p.get("liens") or [] if l.get("u")])
    d.text((x0, H / 2 + 100), f"{n} lien{'s' if n > 1 else ''}", font=ImageFont.truetype(FONT2, 30), fill=e, anchor="ls")
    im.save(dest, "PNG", optimize=True)

def page(p, v):
    nom, e = p["nom"], html.escape
    titre = p.get("titre") or "@" + nom
    desc = (p.get("bio") or f"Tous les liens de {titre}.").replace("\n", " ")[:200]
    f, _, _ = couleurs(p)
    liens = "".join(f'<li><a href="{e(l["u"])}" rel="noopener nofollow ugc">{e(l.get("t") or l["u"])}</a></li>' for l in (p.get("liens") or []) if str(l.get("u", "")).startswith(("http://", "https://")))
    img = f"https://hoplien.fr/@{nom}/apercu.png?v={v}"
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titre)} | Hoplien</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://hoplien.fr/@{nom}">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="https://hoplien.fr/@{nom}">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Hoplien">
<meta property="og:locale" content="fr_FR">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icon-32.png"><link rel="apple-touch-icon" href="/assets/icon-180.png">
<meta name="theme-color" content="{f}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;700&family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet">
<style>body{{margin:0;background:{f};font:17px/1.5 'Atkinson Hyperlegible',system-ui,sans-serif;text-align:center;padding:48px 18px}}ul{{list-style:none;padding:0;max-width:560px;margin:0 auto}}li{{margin:0 0 14px}}a{{color:inherit}}</style>
</head>
<body>
<main><h1>{e(titre)}</h1>{f"<p>{e(p['bio'])}</p>" if p.get("bio") else ""}<ul>{liens}</ul></main>
<script src="/assets/bio.js?v=10"></script>
</body>
</html>
'''

def main():
    data = lire()
    vus = set()
    for p in data:
        nom = p.get("nom", "")
        if not nom or "/" in nom or nom.startswith("."):
            continue
        vus.add(nom)
        dossier = os.path.join(ROOT, "@" + nom)
        os.makedirs(dossier, exist_ok=True)
        cle = json.dumps(p, sort_keys=True, ensure_ascii=False)
        import hashlib
        v = hashlib.sha1(cle.encode()).hexdigest()[:8]
        ancien = os.path.join(dossier, ".v")
        if os.path.exists(ancien) and open(ancien).read() == v:
            continue
        image(p, os.path.join(dossier, "apercu.png"))
        open(os.path.join(dossier, "index.html"), "w").write(page(p, v))
        open(ancien, "w").write(v)
    for d in os.listdir(ROOT):
        if d.startswith("@") and d[1:] not in vus and os.path.isdir(os.path.join(ROOT, d)):
            shutil.rmtree(os.path.join(ROOT, d))
    print(len(vus), "pages")

if __name__ == "__main__":
    main()
