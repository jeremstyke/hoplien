# Bannières 300x250 de Hoplien (affiliés 1TPE) : python3 _build/banniere.py
# Dessinées en x2 (600x500) pour rester nettes sur écran Retina, puis réduites.
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, "..")
F = lambda n, s: ImageFont.truetype(os.path.join(D, "fonts", n), s)
ENCRE, BLEU, SOLEIL, MENTHE = "#12173A", "#2F4BFF", "#FFD23F", "#11A77F"
K = 2; W, H = 300 * K, 250 * K

VARIANTES = {
    "hoplien-gratuit": {"badge": None, "l1": "Un lien trop long ?", "l2": "Hop, il est court.",
                        "points": ["Sans inscription, sans pub", "QR code offert", "Liens vérifiés anti-arnaque"],
                        "prix": ("100 % gratuit", ""), "bouton": "Raccourcir"},
    "hoplien-pro": {"badge": "PRO", "l1": "Vos liens courts,", "l2": "version pro.",
                    "points": ["Sans page d'attente ni pub", "Liens modifiables, QR codes", "Fait en France"],
                    "prix": ("4,90 €", "/ mois"), "bouton": "Essayer"},
}

def dessiner(nom, v):
    im = Image.new("RGB", (W, H), ENCRE)
    calque = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c = ImageDraw.Draw(calque)
    def bande(x, larg, coul):
        c.polygon([(x, H + 20), (x + larg, H + 20), (x + larg + 230, -20), (x + 230, -20)], fill=coul)
    bande(400, 90, (47, 75, 255, 120)); bande(350, 28, (255, 210, 63, 200))
    im.paste(calque, (0, 0), calque)
    d = ImageDraw.Draw(im)
    f = F("fg700.ttf", 34); x, y = 36, 32
    d.text((x, y), "hop", font=f, fill="white"); w = d.textlength("hop", font=f)
    d.text((x + w + 2, y), "/", font=f, fill=SOLEIL); w2 = d.textlength("/", font=f)
    d.text((x + w + w2 + 4, y), "lien", font=f, fill="white")
    if v["badge"]:
        fp = F("ah700.ttf", 20); wp = d.textlength(v["badge"], font=fp)
        lx = x + w + w2 + 4 + d.textlength("lien", font=f) + 12
        d.rounded_rectangle([lx, y + 6, lx + wp + 22, y + 38], radius=16, fill=SOLEIL)
        d.text((lx + 11, y + 10), v["badge"], font=fp, fill=ENCRE)
    ft = F("fg700.ttf", 50)
    d.text((36, 108), v["l1"], font=ft, fill="white")
    d.text((36, 164), v["l2"], font=ft, fill=SOLEIL)
    fa = F("ah400.ttf", 24)
    for i, t in enumerate(v["points"]):
        yy = 246 + i * 38
        d.ellipse([38, yy + 8, 52, yy + 22], fill=MENTHE)
        d.text((64, yy), t, font=fa, fill="#D7DBF7")
    fpx = F("fg700.ttf", 40); fpe = F("ah400.ttf", 22)
    d.text((36, 384), v["prix"][0], font=fpx, fill="white")
    if v["prix"][1]:
        d.text((36 + d.textlength(v["prix"][0], font=fpx) + 8, 400), v["prix"][1], font=fpe, fill="#AEB4DA")
    fb = F("fg700.ttf", 28); tb = v["bouton"]
    bw = d.textlength(tb, font=fb) + 56; bx = W - 36 - bw
    d.rounded_rectangle([bx + 6, 386, bx + bw + 6, 450], radius=18, fill=BLEU)
    d.rounded_rectangle([bx, 380, bx + bw, 444], radius=18, fill=SOLEIL)
    d.text((bx + 28, 394), tb, font=fb, fill=ENCRE)
    dos = os.path.join(ROOT, "assets", "bannieres"); os.makedirs(dos, exist_ok=True)
    im.save(os.path.join(dos, f"{nom}-300x250@2x.png"), optimize=True)
    im.resize((300, 250), Image.LANCZOS).save(os.path.join(dos, f"{nom}-300x250.png"), optimize=True)

for nom, v in VARIANTES.items():
    dessiner(nom, v)
print("ok", len(VARIANTES), "bannières")
