# Bannière 300x250 de Hoplien Pro (affiliés 1TPE) : python3 _build/banniere.py
# Dessinée en x2 (600x500) pour rester nette sur écran Retina, puis réduite.
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, "..")
F = lambda n, s: ImageFont.truetype(os.path.join(D, "fonts", n), s)
CIEL, ENCRE, BLEU, SOLEIL, GRIS, MENTHE = "#EDF1FF", "#12173A", "#2F4BFF", "#FFD23F", "#5A6185", "#11A77F"
K = 2; W, H = 300 * K, 250 * K

im = Image.new("RGB", (W, H), ENCRE)
calque = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c = ImageDraw.Draw(calque)
def bande(x, larg, coul):
    c.polygon([(x, H + 20), (x + larg, H + 20), (x + larg + 230, -20), (x + 230, -20)], fill=coul)
bande(400, 90, (47, 75, 255, 120)); bande(350, 28, (255, 210, 63, 200))
im.paste(calque, (0, 0), calque)
d = ImageDraw.Draw(im)

# logo
f = F("fg700.ttf", 34); x, y = 36, 32
d.text((x, y), "hop", font=f, fill="white"); w = d.textlength("hop", font=f)
d.text((x + w + 2, y), "/", font=f, fill=SOLEIL); w2 = d.textlength("/", font=f)
d.text((x + w + w2 + 4, y), "lien", font=f, fill="white")
fp = F("ah700.ttf", 20); wp = d.textlength("PRO", font=fp)
lx = x + w + w2 + 4 + d.textlength("lien", font=f) + 12
d.rounded_rectangle([lx, y + 6, lx + wp + 22, y + 38], radius=16, fill=SOLEIL)
d.text((lx + 11, y + 10), "PRO", font=fp, fill=ENCRE)

# titre
ft = F("fg700.ttf", 50)
d.text((36, 108), "Vos liens courts,", font=ft, fill="white")
d.text((36, 164), "version pro.", font=ft, fill=SOLEIL)

# avantages
fa = F("ah400.ttf", 24)
for i, t in enumerate(["Sans page d'attente ni pub", "Liens modifiables, QR codes", "Fait en France"]):
    yy = 246 + i * 38
    d.ellipse([38, yy + 8, 52, yy + 22], fill=MENTHE)
    d.text((64, yy), t, font=fa, fill="#D7DBF7")

# prix + bouton
fpx = F("fg700.ttf", 40); fpe = F("ah400.ttf", 22)
d.text((36, 384), "4,90 €", font=fpx, fill="white")
d.text((36 + d.textlength("4,90 €", font=fpx) + 8, 400), "/ mois", font=fpe, fill="#AEB4DA")
fb = F("fg700.ttf", 28); tb = "Essayer"
bw = d.textlength(tb, font=fb) + 56; bx = W - 36 - bw
d.rounded_rectangle([bx + 6, 386, bx + bw + 6, 450], radius=18, fill=BLEU)
d.rounded_rectangle([bx, 380, bx + bw, 444], radius=18, fill=SOLEIL)
d.text((bx + 28, 394), tb, font=fb, fill=ENCRE)

os.makedirs(os.path.join(ROOT, "assets", "bannieres"), exist_ok=True)
im.save(os.path.join(ROOT, "assets", "bannieres", "hoplien-pro-300x250@2x.png"), optimize=True)
im.resize((300, 250), Image.LANCZOS).save(os.path.join(ROOT, "assets", "bannieres", "hoplien-pro-300x250.png"), optimize=True)
print("ok")
