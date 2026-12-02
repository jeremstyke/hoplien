# Images de partage (1200x630) de Hoplien : python3 _build/og.py
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, "..")
F = lambda n, s: ImageFont.truetype(os.path.join(D, "fonts", n), s)
CIEL, ENCRE, BLEU, SOLEIL, GRIS, MENTHE = "#EDF1FF", "#12173A", "#2F4BFF", "#FFD23F", "#5A6185", "#11A77F"
W, H = 1200, 630

def fond():
    im = Image.new("RGB", (W, H), CIEL)
    # bandes obliques de la marque, à droite
    calque = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(calque)
    def bande(x, larg, coul):
        d.polygon([(x, H + 40), (x + larg, H + 40), (x + larg + 300, -40), (x + 300, -40)], fill=coul)
    bande(900, 130, (47, 75, 255, 30)); bande(840, 40, (255, 210, 63, 150))
    im.paste(calque, (0, 0), calque)
    return im

def logo(d, x, y, taille=56):
    f = F("fg700.ttf", taille)
    d.text((x, y), "hop", font=f, fill=ENCRE); w = d.textlength("hop", font=f)
    d.text((x + w + 2, y), "/", font=f, fill=BLEU); w2 = d.textlength("/", font=f)
    d.text((x + w + w2 + 4, y), "lien", font=f, fill=ENCRE)

def couper(d, texte, f, largeur):
    mots, lignes, l = texte.split(), [], ""
    for m in mots:
        t = (l + " " + m).strip()
        if d.textlength(t, font=f) <= largeur: l = t
        else: lignes.append(l); l = m
    lignes.append(l); return lignes

def carte(titre, sous, pied, fichier, etiquette=None):
    im = fond(); d = ImageDraw.Draw(im)
    logo(d, 80, 64)
    y = 170
    if etiquette:
        fe = F("ah700.ttf", 26); w = d.textlength(etiquette, font=fe)
        d.rounded_rectangle([80, y, 80 + w + 36, y + 46], radius=23, fill=BLEU); d.text((98, y + 8), etiquette, font=fe, fill="white"); y += 70
    taille = 70
    while True:
        ft = F("fg700.ttf", taille); lignes = couper(d, titre, ft, 820)
        if len(lignes) <= 3 or taille <= 46: break
        taille -= 4
    for l in lignes:
        d.text((80, y), l, font=ft, fill=ENCRE); y += int(taille * 1.08)
    y += 24
    fs = F("ah400.ttf", 32)
    for l in couper(d, sous, fs, 820)[:2]:
        d.text((80, y), l, font=fs, fill=GRIS); y += 42
    fp = F("fg700.ttf", 30); w = d.textlength(pied, font=fp)
    d.rounded_rectangle([80, H - 112, 80 + w + 56, H - 50], radius=18, fill=ENCRE)
    d.text((108, H - 103), pied, font=fp, fill=SOLEIL)
    os.makedirs(os.path.dirname(fichier), exist_ok=True); im.save(fichier, optimize=True)

def apercu_lien(fichier):
    # image des liens courts partagés : mini carte « vous allez être redirigé »
    im = fond(); d = ImageDraw.Draw(im)
    logo(d, 80, 64)
    d.text((80, 168), "Un lien partagé avec Hoplien", font=F("fg700.ttf", 64), fill=ENCRE)
    d.text((80, 250), "Cliquez pour voir où il mène, vérifié contre les arnaques.", font=F("ah400.ttf", 32), fill=GRIS)
    x0, y0, x1, y1 = 80, 330, 800, 560
    d.rounded_rectangle([x0 + 10, y0 + 10, x1 + 10, y1 + 10], radius=28, fill=ENCRE)
    d.rounded_rectangle([x0, y0, x1, y1], radius=28, fill="white", outline=ENCRE, width=3)
    d.text((x0 + 34, y0 + 28), "Vous allez être redirigé vers", font=F("ah700.ttf", 24), fill=GRIS)
    d.rounded_rectangle([x0 + 34, y0 + 72, x0 + 94, y0 + 132], radius=14, fill=CIEL)
    d.ellipse([x0 + 50, y0 + 88, x0 + 78, y0 + 116], fill=MENTHE)
    d.text((x0 + 114, y0 + 76), "votre-site.fr", font=F("fg700.ttf", 44), fill=ENCRE)
    d.ellipse([x0 + 34, y0 + 160, x0 + 88, y0 + 214], outline=BLEU, width=7)
    d.text((x0 + 52, y0 + 168), "5", font=F("fg700.ttf", 32), fill=ENCRE)
    d.rounded_rectangle([x0 + 110, y0 + 164, x1 - 34, y0 + 210], radius=14, fill=BLEU)
    d.text((x0 + 300, y0 + 172), "Y aller", font=F("fg700.ttf", 28), fill="white")
    im.save(fichier, optimize=True)

A = os.path.join(ROOT, "assets")
PAGES = {
    "": ("Un lien trop long ? Hop, il est court.", "Gratuit, sans inscription, QR code offert. Chaque lien est vérifié contre les arnaques.", "hoplien.fr", None),
    "compte": ("Suivez vos liens et leurs clics", "Compte gratuit sans mot de passe : nom personnalisé, clics jour par jour.", "hoplien.fr/compte", "Compte gratuit"),
    "signaler": ("Signaler un lien dangereux", "Arnaque, faux site, virus : dites-le nous, le lien est examiné rapidement.", "hoplien.fr/signaler", "Sécurité"),
    "guides": ("Guides : liens courts et QR codes", "Tout pour partager vos liens plus simplement.", "hoplien.fr/guides", "Guides"),
    "ia": ("Raccourcir un lien depuis votre IA", "Claude, ChatGPT, Le Chat : « raccourcis ce lien », et hop.", "hoplien.fr/ia", "Connecteur IA"),
    "appli": ("L'appli Hoplien", "Android, iPhone, PC : installée en un clic, sans store.", "hoplien.fr/appli", "Appli"),
    "mentions-legales": ("Mentions légales et confidentialité", "Aucune adresse IP des visiteurs enregistrée. Données hébergées en Europe.", "hoplien.fr", None),
}
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides import GUIDES as _G
_SOUS = {
    "comment-scanner-un-qr-code": "iPhone ou Android : l'appareil photo suffit.",
    "transformer-un-lien-en-qr-code": "Collez le lien, téléchargez le QR code. Gratuit.",
    "qr-code-carte-de-visite": "Quel lien, quelle taille, où le placer.",
    "arnaque-qr-code": "Repérer les faux QR codes et se protéger.",
    "qr-code-faire-part-mariage": "Réponses, liste et plan d'accès en un scan.",
    "taille-minimale-qr-code": "La règle simple selon la distance de lecture.",
    "qr-code-dynamique-gratuit": "La différence, et les pièges du gratuit.",
    "qr-code-avec-logo": "Votre logo au centre, sans gêner la lecture.",
    "qr-code-pdf": "Un menu, une brochure, un programme en un scan.",
    "lire-un-qr-code-sur-pc": "Windows ou Mac, avec ou sans webcam.",
    "raccourcir-un-lien-amazon": "De 300 caractères à un lien propre en quelques secondes.",
    "creer-un-qr-code-gratuit": "Sans abonnement caché, pour une affiche, un menu ou une carte.",
    "alternative-francaise-a-bitly": "Comparatif honnête : gratuit, en français, liens vérifiés.",
    "verifier-un-lien-raccourci": "5 méthodes pour voir où il mène, et repérer les arnaques.",
    "raccourcir-un-lien-youtube": "Lien court, démarrage à la bonne minute et QR code.",
    "lien-en-bio-instagram-tiktok": "Un lien propre dans votre bio, et les clics jour par jour.",
    "raccourcir-un-lien-pour-un-sms": "Moins de caractères, plus de confiance, des modèles prêts.",
    "suivre-les-clics-d-un-lien": "Savoir combien de personnes cliquent, sans espionner personne.",
    "nom-personnalise-pour-un-lien": "hoplien.fr/votre-nom, gratuit avec un compte.",
    "meilleur-raccourcisseur-de-lien-gratuit": "Bitly, TinyURL, Cuttly, Short.io : ce qui est vraiment gratuit.",
    "qr-code-avis-google": "Un QR code sur le comptoir qui ouvre la fenêtre d'avis.",
    "alternative-a-tinyurl": "Comparatif clair, en français, sans limite mensuelle.",
    "raccourcir-un-lien-whatsapp": "Un lien wa.me court et un QR code pour qu'on vous écrive.",
    "alternative-a-cuttly": "30 liens par mois chez Cuttly, sans limite chez Hoplien.",
    "qr-code-menu-restaurant": "Un QR code de table qui survit aux changements de carte.",
    "raccourcisseur-de-lien-francais": "Données en Europe, aide en français, RGPD.",
    "raccourcir-un-lien-google-forms-drive": "Inscriptions, sondages, photos : des liens courts et clairs.",
}
for _g in _G:
    PAGES["guides/" + _g["slug"]] = (_g["court"], _SOUS.get(_g["slug"], ""), "hoplien.fr/guides", "Guide")
if __name__ == "__main__":
    for slug, (t, s, p, e) in PAGES.items():
        f = os.path.join(A, "og.png") if not slug else os.path.join(A, "og", slug.replace("/", "-") + ".png")
        carte(t, s, p, f, e)
    apercu_lien(os.path.join(A, "og-lien.png"))
    print("ok", len(PAGES) + 1, "images")
