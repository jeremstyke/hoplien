# Liens Hoplien de Jeremy utilisés dans ses posts (Facebook...).
# Pour chacun, on crée une vraie page /<nom>/ (statut 200) qui reprend le titre, la description
# et l'image de la page de destination : l'aperçu Facebook montre la page de Qui offre à qui,
# pas une carte Hoplien. La page fait ensuite la même redirection de 10 secondes que 404.html.
# Les liens eux-mêmes sont créés dans son compte avec : select hop_creer_jeremy(url, nom);
import os, re, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
QOAQ = os.path.join(ROOT, "..", "qui-offre-a-qui")

LIENS = {
    "noel-secret-famille": "https://qui-offre-a-qui.fr/pere-noel-secret-famille/?src=fb",
    "ange-gardien": "https://qui-offre-a-qui.fr/jeu-ange-gardien/?src=fb",
    "codes-promo-noel": "https://qui-offre-a-qui.fr/codes-promo/?src=fb",
    "qui-apporte-quoi": "https://qui-offre-a-qui.fr/qui-apporte-quoi/?src=fb",
    "cadeau-100-euros": "https://qui-offre-a-qui.fr/idee-cadeau-100-euros/?src=fb",
    "cadeau-homme": "https://qui-offre-a-qui.fr/idee-cadeau-secret-santa-homme/?src=fb",
    "cadeau-collegue": "https://qui-offre-a-qui.fr/cadeau-secret-santa-collegue/?src=fb",
    "cadeau-10-euros": "https://qui-offre-a-qui.fr/idee-cadeau-10-euros/?src=fb",
    "secret-santa-distance": "https://qui-offre-a-qui.fr/secret-santa-a-distance/?src=fb",
    "cadeau-humour": "https://qui-offre-a-qui.fr/idee-cadeau-humour-secret-santa/?src=fb",
    "cadeau-15-euros": "https://qui-offre-a-qui.fr/idee-cadeau-15-euros/?src=fb",
    "cadeau-20-euros": "https://qui-offre-a-qui.fr/idee-cadeau-20-euros/?src=fb",
    "tirage-secret-santa": "https://qui-offre-a-qui.fr/?src=fb",
    "cadeau-femme": "https://qui-offre-a-qui.fr/idee-cadeau-secret-santa-femme/?src=fb",
    "regles-noel-secret": "https://qui-offre-a-qui.fr/regles-pere-noel-secret/?src=fb",
    "secret-santa-whatsapp": "https://qui-offre-a-qui.fr/tirage-au-sort-secret-santa-whatsapp/?src=fb",
    "cadeau-30-euros": "https://qui-offre-a-qui.fr/idee-cadeau-30-euros/?src=fb",
    "jeux-echange-cadeaux": "https://qui-offre-a-qui.fr/jeux-echange-cadeaux-noel/?src=fb",
    "cadeau-ado": "https://qui-offre-a-qui.fr/cadeau-secret-santa-ado/?src=fb",
    "cadeau-50-euros": "https://qui-offre-a-qui.fr/idee-cadeau-50-euros/?src=fb",
    "cadeau-5-euros": "https://qui-offre-a-qui.fr/idee-cadeau-5-euros/?src=fb",
    "retrouver-tirage": "https://qui-offre-a-qui.fr/retrouver/?src=fb",
    "cadeau-dernier-moment": "https://qui-offre-a-qui.fr/cadeau-secret-santa-dernier-moment/?src=fb",
    "qui-offre-a-qui": "https://qui-offre-a-qui.fr/?src=youtube",
    "idees-cadeaux": "https://qui-offre-a-qui.fr/guides/?src=youtube",
    "cvlibre": "https://pdfdemarches.fr/creer-un-cv/?src=youtube",  # 30 nov 2026 : CVLibre fusionné dans PDF Démarches
}

SITES = {"qui-offre-a-qui.fr": (QOAQ, "Qui offre à qui"), "pdfdemarches.fr": ("/home/claude/jeremstyke.github.io/.work/demarches/site", "PDF Démarches")}

def meta(src, prop):
    m = re.search(r'<meta (?:property|name)="%s" content="([^"]*)"' % re.escape(prop), src)
    return m.group(1) if m else ""

def generer():
    modele = open(os.path.join(ROOT, "404.html"), encoding="utf-8").read()
    for nom, url in LIENS.items():
        hote, base, nom_site = next((h, b, n) for h, (b, n) in SITES.items() if h + "/" in url)
        chemin = url.split(hote + "/")[1].split("?")[0].strip("/")
        f = os.path.join(base, chemin, "index.html") if chemin else os.path.join(base, "index.html")
        src = open(f, encoding="utf-8").read()
        t, d, img = meta(src, "og:title"), meta(src, "og:description"), meta(src, "og:image")
        tete = (f'<title>{t}</title>\n<meta name="description" content="{d}">\n<meta name="robots" content="noindex,follow">\n'
                f'<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">'
                f'<meta property="og:url" content="https://hoplien.fr/{nom}"><meta property="og:type" content="website">'
                f'<meta property="og:site_name" content="{nom_site}"><meta property="og:locale" content="fr_FR">'
                f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
                f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">')
        page = re.sub(r"<title>.*?</title>", lambda m: "", modele, count=1, flags=re.S)
        page = re.sub(r'<meta (?:property="og:[^"]*"|name="(?:description|robots|twitter:[^"]*)") content="[^"]*">', "", page)
        page = page.replace("<meta charset=\"utf-8\">", "<meta charset=\"utf-8\">\n" + tete, 1)
        os.makedirs(os.path.join(ROOT, nom), exist_ok=True)
        open(os.path.join(ROOT, nom, "index.html"), "w", encoding="utf-8").write(page)
    print(len(LIENS), "pages de liens")

if __name__ == "__main__":
    generer()
