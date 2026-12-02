# Génère le site Hoplien dans /hoplien/ (servi sur hoplien.fr par le Worker Cloudflare)
import os, json, datetime
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BASE = "https://hoplien.fr"
AUJ = datetime.date.today().isoformat()
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;700&family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet">'
ICON = "<link rel=\"icon\" href=\"data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='16' fill='%232F4BFF'/><path d='M38 12 24 52' stroke='%23FFD23F' stroke-width='8' stroke-linecap='round'/></svg>\">"
pages = []

def esc(s): return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


# 2 déc 2026 (Jeremy) : bannières Adsterra (468x60 sur ordinateur, 300x250 sur téléphone et dans les guides).
# Jamais pour les comptes Pro (hop_pro), jamais sur l'aperçu de redirection ni la page de l'appli (promesse « sans pub »).
def pub(guide=False):
    # Code Adsterra tel quel (300x250, s'adapte à tous les écrans). Caché pour les comptes Pro.
    return ('<div class="hop-pub" style="text-align:center;margin:22px auto">'
            '<p style="margin:0 0 4px;font-size:12px;color:#667">Publicité</p>'
            '<script>try{if(localStorage.getItem("hop_pro"))document.currentScript.parentNode.style.display="none"}catch(e){}</script>'
            '<script type="text/javascript">atOptions = {\'key\' : \'e1f6acea8321bb5e5f8ec30ef004cfff\',\'format\' : \'iframe\',\'height\' : 250,\'width\' : 300,\'params\' : {}};</script>'
            '<script data-cfasync="false" src="https://bauval.org/22/e1f6acea8321bb5e5f8ec30ef004cfff"></script></div>')

def pub468():
    # 2 déc 2026 (Jeremy) : 468x60 sous l'outil de création de lien, accueil seulement. Caché pour les comptes Pro.
    return ('<style>.hopw{width:468px;height:60px;max-width:100%;overflow:hidden;position:relative;margin:0 auto}@media(max-width:520px){.hopw{width:328px;height:42px}.hopw>div{position:absolute;left:0;top:0;transform:scale(.7);transform-origin:0 0}}</style>'
            '<div class="hop-pub" style="text-align:center;margin:14px auto 4px">'
            '<p style="margin:0 0 4px;font-size:12px;color:#667">Publicité</p>'
            '<script>try{if(localStorage.getItem("hop_pro"))document.currentScript.parentNode.style.display="none"}catch(e){}</script>'
            '<div class="hopw"><div style="width:468px;height:60px">'
            '<script type="text/javascript">atOptions = {\'key\' : \'d0c1f8c57928dac11d7b8e84f8536b5b\',\'format\' : \'iframe\',\'height\' : 60,\'width\' : 468,\'params\' : {}};</script>'
            '<script data-cfasync="false" src="https://bauval.org/22/d0c1f8c57928dac11d7b8e84f8536b5b"></script></div></div></div>')

def page(path, title, desc, body, robots="index,follow", schema=None, qr=False, sitemap=True):
    depth = path.strip("/").count("/") + 1 if path.strip("/") else 0
    R = "../" * depth
    _o = path.strip("/").replace("/", "-")
    og = f"/assets/og/{_o}.png" if _o and os.path.exists(os.path.join(ROOT, "assets", "og", _o + ".png")) else "/assets/og.png"
    sch = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (schema or []))
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="nbIy-r7whwkumXVwqpboYm7amM0GwXnXpwzXJyjg6N4">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:type" content="website"><meta property="og:site_name" content="Hoplien"><meta property="og:locale" content="fr_FR"><meta property="og:image" content="{BASE}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}{og}">
{ICON}
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icon-32.png"><link rel="apple-touch-icon" href="/assets/icon-180.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#2F4BFF">
{FONTS}
<link rel="stylesheet" href="{R}assets/hop.css?v=29">
{sch}
</head>
<body>
<header class="wrap">
<nav aria-label="Principal">
  <a class="logo" href="{R}./">hop<i>/</i>lien</a>
  <ul>
    <li><a href="{R}lien-en-bio/">Lien en bio</a></li>
    <li><a href="{R}guides/">Guides</a></li>
    <li><a href="{R}ia/">Dans votre IA</a></li>
    <li><a href="{R}signaler/">Signaler un lien</a></li>
    <li><a class="co" href="{R}compte/">Mon compte</a></li>
  </ul>
</nav>
</header>
<main>
{body.replace("{R}", R)}
</main>
<footer>
  <div class="wrap nl-pied">
    <form class="nl-f" data-src="pied"><label for="nl-email"><b>Les nouveautés Hoplien</b>, 2 e-mails par mois au maximum. Désinscription en un clic.</label><div class="nl-l"><input id="nl-email" type="email" required placeholder="votre@email.fr" autocomplete="email"><button class="btn" type="submit">S'inscrire</button></div><p class="nl-msg" role="status"></p></form>
  </div>
  <div class="wrap">
    <span><b class="logo" style="font-size:18px;color:var(--encre)">hop<i>/</i>lien</b>, raccourcisseur de liens fait en France.</span>
    <span>Nos autres outils gratuits : <a href="https://pdfdemarches.fr/?src=hoplien">PDF Démarches</a>, pour vos papiers, votre CV et vos lettres, <a href="https://adresse-temporaire.fr/?src=hoplien">Adresse temporaire</a>, adresse mail jetable, et <a href="https://pdfdemarches.fr/?src=hoplien">PDF Démarches</a>, pour préparer ses documents administratifs.</span>
    <span><a href="{R}lien-en-bio/">Lien en bio gratuit</a> <a href="{R}guides/">Guides</a> <a href="{R}ia/">Connecteur IA</a> <a href="{R}appli/">Installer l'appli</a> <a href="{R}mentions-legales/">Mentions légales</a> <a href="{R}signaler/">Signaler un abus</a> <a href="mailto:contact@hoplien.fr">Contact</a></span>
  </div>
</footer>
<div class="toast" id="toast" role="status"></div>
{f'<script src="{R}assets/qrcode.js"></script>' if qr else ''}
<script src="{R}assets/hop.js?v=32"></script>
</body>
</html>
'''
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html)
    if sitemap and "noindex" not in robots: pages.append(path)

OUTIL = '''<form class="outil" id="f" autocomplete="off">
    <label for="url" class="sr">Lien à raccourcir</label>
    <input id="url" type="text" inputmode="url" placeholder="Collez votre long lien ici">
    <button class="btn" type="submit">Raccourcir</button>
  </form>
  <div class="perso" id="perso">
    <label for="alias">Nom personnalisé <small>(facultatif, avec un compte)</small></label>
    <div class="perso-l"><span>hoplien.fr/</span><input id="alias" type="text" autocomplete="off" autocapitalize="none" spellcheck="false" maxlength="40" placeholder="soldes-noel"></div>
    <p class="perso-info" id="perso-info"><a href="{R}compte/">Connectez-vous gratuitement</a> pour choisir le nom de vos liens.</p>
  </div>
  <p class="err" id="err" role="alert"></p>
  <ul class="rassure">
    <li>Gratuit et sans inscription</li>
    <li>Chaque lien vérifié contre les arnaques</li>
    <li>Aperçu de sécurité, sans pub</li>
  </ul>
  <div class="resultat" id="res" aria-live="polite">
    <div>
      <p class="long" id="r-long"></p>
      <p class="court" id="r-court"></p>
      <p class="gain" id="r-gain"></p>
    </div>
    <div class="act">
      <button class="btn petit" id="copier" type="button">Copier</button>
      <button class="btn petit clair" id="voirqr" type="button">QR code</button>
    </div>
    <div class="qr" id="qr">
      <canvas id="cv" class="vrai" aria-label="QR code de votre lien court"></canvas>
      <div><p>Imprimez-le sur une affiche, un menu ou une carte de visite : on le scanne avec un téléphone et on arrive sur votre page.</p><button class="btn petit dl" id="dlqr" type="button">Télécharger le QR code</button></div>
    </div>
    <p class="cta-compte" id="cta-compte">Envie de choisir le nom de vos liens et de savoir combien de personnes cliquent ? <a href="{R}compte/">Créez votre compte gratuit</a>, sans mot de passe.</p>
  </div>
  <div class="mes cache" id="mes"><h2>Vos derniers liens</h2><ul id="mes-l"></ul></div>'''

FAQ = [
 ("Comment raccourcir un lien gratuitement ?", "Collez votre lien dans la case en haut de la page et cliquez sur Raccourcir. Votre lien court apparaît tout de suite, prêt à copier. Pas besoin de compte."),
 ("Faut-il créer un compte ?", "Non, pas pour raccourcir un lien. Le compte, gratuit et sans mot de passe, sert à choisir un nom personnalisé (hoplien.fr/soldes-noel), à retrouver tous vos liens et à voir combien de personnes ont cliqué, jour par jour."),
 ("Comment choisir le nom de mon lien ?", "Connectez-vous à votre compte gratuit, puis remplissez la case Nom personnalisé sous le lien à raccourcir. Lettres, chiffres et tirets, de 3 à 40 caractères. Si le nom est déjà pris, essayez une variante."),
 ("Mes liens courts expirent-ils ?", "Non. Un lien créé reste actif, sauf s'il mène vers un site dangereux ou s'il est signalé comme une arnaque."),
 ("Que voient les personnes qui cliquent ?", "Une page Hoplien de 5 secondes qui montre le site de destination, pour vérifier qu'il n'y a pas d'arnaque. Aucune pub, et un bouton « Y aller maintenant » pour passer tout de suite."),
 ("Je peux créer un QR code avec mon lien ?", "Oui, en un clic après avoir raccourci votre lien, puis vous le téléchargez en image pour l'imprimer."),
 ("Puis-je raccourcir un lien depuis ChatGPT ou Claude ?", "Oui. Ajoutez le connecteur Hoplien à votre IA (Claude, ChatGPT, Le Chat) et demandez simplement « raccourcis ce lien ». Les étapes sont sur hoplien.fr/ia/."),
 ("Un problème, une question ?", "Écrivez-nous à contact@hoplien.fr, nous répondons rapidement."),
 ("Que deviennent les données de mes visiteurs ?", "Nous comptons seulement le nombre de clics par jour. Nous n'enregistrons ni l'adresse IP de vos visiteurs ni leur identité."),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
faq_schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

import sys, re as _re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides import GUIDES as _TOUS
_PARIS = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)
JOUR = _PARIS.date().isoformat()
GUIDES = [g for g in _TOUS if g["date"] <= JOUR]
GPAR = {g["slug"]: g for g in GUIDES}
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
def date_fr(iso):
    y, m, d = map(int, iso.split("-")); return f"{d} {MOIS[m-1]} {y}"
def slugid(t):
    import unicodedata
    t = unicodedata.normalize("NFD", _re.sub(r"<[^>]+>", "", t)).encode("ascii", "ignore").decode().lower()
    return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60]
def minutes(g):
    n = len(_re.sub(r"<[^>]+>", " ", g["corps"] + " ".join(q + r for q, r in g["faq"])).split())
    return max(3, round(n / 200))
def carte_guide(g, R):
    return f'<a class="gcarte" href="{R}guides/{g["slug"]}/"><img src="{R}assets/og/guides-{g["slug"]}.png" alt="" width="1200" height="630" loading="lazy"><span class="gc-t">{g["court"]}</span><span class="gc-d">{g["desc"]}</span><span class="gc-m">{minutes(g)} min de lecture</span></a>'

# Accueil
page("/", "Raccourcir un lien gratuitement avec Hoplien, outil français", "Raccourcissez un lien en 1 clic, gratuitement et sans inscription. QR code offert, aperçu de sécurité avant chaque redirection, liens vérifiés anti-arnaque.", f'''
<div class="wrap hero">
  <p class="compteur cache" id="compteur"></p>
  <h1>Un lien trop long ? Hop<span class="slash">/</span> il est court.</h1>
  <p class="chapo">Collez votre lien, il devient court, propre et facile à partager. Gratuit, sans compte, fait en France.</p>
  {OUTIL}
  {pub468()}
  <p class="install"><a class="btn petit clair" id="installer" href="appli/">Installer l'appli (téléphone et PC)</a></p>
</div>
<section class="lb-promo"><div class="wrap"><a href="lien-en-bio/"><span class="lb-new">Nouveau</span><b>Votre page lien en bio, gratuite</b><span>Tous vos liens et réseaux sur hoplien.fr/@vous, pour Instagram et TikTok.</span><i aria-hidden="true">Créer ma page</i></a></div></section>
<section class="blanc">
  <div class="wrap">
    <h2>Simple, propre, sans mauvaise surprise.</h2>
    <p class="sous">Un raccourcisseur qui fait une seule chose, et la fait bien.</p>
    <div class="trois">
      <div><h3>Un aperçu qui rassure</h3><p>Avant d'arriver, vos visiteurs voient pendant 5 secondes où mène le lien. Jamais de pub, et un bouton pour y aller tout de suite.</p></div>
      <div><h3>Un QR code offert</h3><p>Chaque lien court a son QR code, à télécharger et imprimer sur une affiche, un menu ou une carte.</p></div>
      <div><h3>Un compte gratuit</h3><p>Sans mot de passe : choisissez le nom de vos liens (hoplien.fr/soldes-noel) et voyez combien de personnes cliquent, jour par jour.</p></div>
    </div>
  </div>
</section>
<section class="anti">
  <div class="wrap">
    <h2>Pas d'arnaque derrière nos liens<span class="slash">.</span></h2>
    <p class="sous">Les raccourcisseurs servent parfois à cacher des liens dangereux. Chez nous, chaque lien est contrôlé.</p>
    <div class="etapes">
      <div><h3>Avant</h3><p>Le lien est vérifié avant d'être créé. Les sites dangereux, les traceurs d'adresse IP et les liens déjà raccourcis sont refusés.</p></div>
      <div><h3>Ensuite</h3><p>Un lien qui devient dangereux est bloqué : vos visiteurs voient un avertissement au lieu d'arriver sur le site.</p></div>
      <div><h3>Grâce à vous</h3><p>Tout le monde peut <a href="signaler/" style="color:var(--soleil)">signaler un lien</a>. Nous l'examinons rapidement.</p></div>
    </div>
  </div>
</section>
<section class="blanc" id="faq">
  <div class="wrap">
    <h2>Questions fréquentes</h2>
    {faq_html}
  </div>
</section>
<section class="appli" id="appli">
  <div class="wrap">
    <h2>Hoplien sur votre téléphone et votre ordinateur</h2>
    <p class="sous">Installez Hoplien comme une appli, gratuitement et sans passer par un store : une icône sur votre écran, et vos liens à portée de main.</p>
    <p class="install-gros"><button class="btn cache" id="installer2" type="button">Installer Hoplien maintenant</button> <a href="appli/">Toutes les explications</a></p>
    <div class="etapes">
      <div><h3>Android</h3><p>Dans Chrome, touchez le menu ⋮ puis « Installer l'application ». Ensuite, Hoplien apparaît dans le menu Partager de vos applis : partagez une page, elle est raccourcie aussitôt.</p></div>
      <div><h3>iPhone et iPad</h3><p>Dans Safari ou Chrome, touchez le bouton Partager puis « Sur l'écran d'accueil ». Hoplien s'ouvre ensuite en plein écran, comme une appli.</p></div>
      <div><h3>Ordinateur</h3><p>Dans Chrome ou Edge, cliquez sur l'icône d'installation à droite de la barre d'adresse. Hoplien s'ouvre dans sa propre fenêtre et se lance depuis le menu Démarrer ou le Dock.</p></div>
    </div>
  </div>
</section>
<section class="guides-zone">
  <div class="wrap">
    <h2>Nos guides</h2>
    <p class="sous">Partager un lien, imprimer un QR code, éviter les arnaques : nos conseils pas à pas.</p>
    <div class="gcartes">{"".join(carte_guide(g, "") for g in GUIDES[::-1][:3])}</div>
    <p><a class="btn" href="guides/" style="display:inline-block;text-decoration:none">Voir tous les guides</a></p>
  </div>
</section>''', schema=[faq_schema, {"@context": "https://schema.org", "@type": "WebApplication", "name": "Hoplien", "url": BASE + "/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Tous", "inLanguage": "fr", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}], qr=True)

# Compte
page("/compte/", "Mon compte Hoplien : mes liens courts et leurs clics", "Retrouvez tous vos liens courts Hoplien et le nombre de clics, jour par jour. Compte gratuit, sans mot de passe.", '''
<div class="wrap" id="compte">
  <div id="v-co" class="co-grille">
    <div class="co-gauche">
      <h1>Votre espace Hoplien</h1>
      <p class="chapo">Gratuit et sans mot de passe. Entrez votre e-mail, recevez un code, c'est tout.</p>
      <ul class="atouts">
        <li><b>Des liens à votre nom</b><span>hoplien.fr/soldes-noel plutôt qu'une suite de lettres.</span></li>
        <li><b>Les clics jour par jour</b><span>Pour savoir si un post, une affiche ou un SMS a marché.</span></li>
        <li><b>Tous vos liens au même endroit</b><span>Ceux créés sur cet appareil s'ajoutent tout seuls.</span></li>
      </ul>
    </div>
    <div class="co-carte">
      <ol class="co-etapes" aria-label="Étapes"><li class="on" id="et1">Votre e-mail</li><li id="et2">Le code reçu</li></ol>
      <form id="co-f">
        <label for="co-email">Adresse e-mail</label>
        <input id="co-email" type="email" inputmode="email" autocomplete="email" placeholder="vous@exemple.fr">
        <button class="btn" type="submit">Recevoir mon code</button>
      </form>
      <form class="cache" id="code-f" autocomplete="off">
        <label for="co-code">Code à 6 chiffres</label>
        <input id="co-code" class="code6" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="000000">
        <button class="btn" type="submit">Me connecter</button>
        <button class="lien-btn" id="co-retour" type="button">Changer d'adresse e-mail</button>
      </form>
      <p class="co-msg" id="co-msg" role="status"></p>
      <p class="co-note">Le code arrive de nepasrepondre@cvlibre.com, le service frère de Hoplien. Rien reçu ? Regardez dans les indésirables. Un souci : <a href="mailto:contact@hoplien.fr">contact@hoplien.fr</a></p>
    </div>
  </div>

  <div id="v-moi" class="cache">
    <div class="tb-tete">
      <div><h1>Mes liens</h1><p class="tb-mail" id="moi-email"></p><p class="tb-mail cache" id="moi-abo"></p></div>
      <div class="tb-act"><a class="btn" href="{R}">Nouveau lien</a><button class="btn clair" id="deco" type="button">Se déconnecter</button></div>
    </div>
    <div class="tb-chiffres">
      <div><span>Liens</span><strong id="k-liens">0</strong></div>
      <div><span>Clics au total</span><strong id="k-clics">0</strong></div>
      <div><span>Clics sur 7 jours</span><strong id="k-7j">0</strong></div>
      <div><span>Lien le plus cliqué</span><strong class="k-top" id="k-top">-</strong></div>
    </div>
    <section class="tb-graph" aria-label="Clics des 30 derniers jours">
      <div class="tb-graph-t"><h2>Clics des 30 derniers jours</h2><span id="g-tot"></span></div>
      <div class="barres30" id="g30"></div>
      <div class="g-axe"><span id="g-debut"></span><span>Aujourd'hui</span></div>
    </section>
    <section class="tb-pro" id="pro-stats" aria-label="Statistiques détaillées"></section>
    <section class="tb-bio" id="tb-bio" aria-label="Ma page lien en bio"></section>
    <section class="tb-nl cache" id="tb-nl"><p id="tb-nl-t"></p><button class="btn petit" id="tb-nl-b" type="button"></button></section>
    <div class="tb-outils">
      <label class="cache-v" for="filtre">Chercher un lien</label>
      <input id="filtre" type="search" placeholder="Chercher un lien ou une destination">
      <select id="tri" aria-label="Trier les liens"><option value="date">Les plus récents</option><option value="clics">Les plus cliqués</option></select>
    </div>
    <ul class="tb-liste" id="moi-l"></ul>
    <section class="tb-ia" aria-labelledby="ia-t">
      <div class="tb-ia-txt"><h2 id="ia-t">Hoplien dans votre IA</h2>
      <p>Raccourcissez vos liens, créez des QR codes et voyez vos clics directement depuis Claude, ChatGPT ou Le Chat, en écrivant simplement « raccourcis ce lien ». Ajoutez votre adresse personnelle comme connecteur (MCP) dans les réglages de votre IA.</p></div>
      <div class="tb-ia-zone" id="ia-zone"><button class="btn" id="ia-voir" type="button">Afficher mon adresse</button></div>
      <p class="petit-txt">Cette adresse donne accès à votre compte : ne la partagez pas. En cas de doute, générez-en une nouvelle, l'ancienne cessera de fonctionner.</p>
    </section>
    <details class="zone-sup"><summary>Supprimer mon compte</summary>
      <p>Votre compte, votre adresse e-mail et <b>tous vos liens courts</b> sont effacés définitivement. Les liens déjà partagés cesseront de fonctionner. Cette action ne peut pas être annulée.</p>
      <button class="btn rouge" id="sup-compte" type="button">Supprimer définitivement mon compte</button>
    </details>
  </div>
  <script src="/assets/bio-edit.js?v=10" defer></script>
  <div class="qr-modal cache" id="st-m" role="dialog" aria-modal="true" aria-label="Statistiques du lien"><div class="st-boite"><div class="st-tete"><h2 id="st-t"></h2><button class="btn clair petit" id="st-x" type="button">Fermer</button></div><div id="st-c"></div></div></div>
  <div class="qr-modal cache" id="qr-m" role="dialog" aria-modal="true" aria-label="QR code du lien">
    <div class="qr-boite"><p class="qr-titre" id="qr-t"></p><canvas id="qr-cv" width="240" height="240"></canvas><div class="qr-act"><button class="btn" id="qr-dl" type="button">Télécharger</button><button class="btn clair" id="qr-x" type="button">Fermer</button></div></div>
  </div>
</div>''', robots="noindex,follow", qr=True)

# Offre Pro : 1 dec 2026 (Jeremy) 4,99 € pour 1 an, paiement unique Gumroad flkvpv, sans renouvellement ; activation automatique par le ping (fonction annuel)
page("/pro/", "Hoplien Pro : liens courts pour les professionnels", "Redirection directe, liens modifiables, QR codes à votre logo, votre propre domaine, statistiques détaillées. 4,99 € pour 1 an, payé une seule fois, sans abonnement.", '''
<div class="g-tete"><div class="wrap">
<h1>Hoplien Pro</h1>
<p class="chapo">Le raccourcisseur de liens français pour les pros.</p>
</div></div>
<div class="wrap g-index">
<div class="gcartes">
<div class="gcarte" style="padding:20px"><span class="gc-t" style="padding:0">Redirection directe</span><span class="gc-d" style="padding:0">Vos visiteurs arrivent tout de suite sur votre page, sans aperçu de 5 secondes.</span></div>
<div class="gcarte" style="padding:20px"><span class="gc-t" style="padding:0">Liens modifiables <small>(bientôt)</small></span><span class="gc-d" style="padding:0">Changez la destination sans changer le lien ni réimprimer le QR code.</span></div>
<div class="gcarte" style="padding:20px"><span class="gc-t" style="padding:0">QR codes à votre logo</span><span class="gc-d" style="padding:0">Votre logo au centre du QR code, prêt à imprimer.</span></div>
<div class="gcarte" style="padding:20px"><span class="gc-t" style="padding:0">Votre propre domaine <small>(bientôt)</small></span><span class="gc-d" style="padding:0">Des liens à votre nom, comme go.votresite.fr/promo, au lieu de hoplien.fr.</span></div>
<div class="gcarte" style="padding:20px"><span class="gc-t" style="padding:0">Votre page lien en bio</span><span class="gc-d" style="padding:0">Tous vos liens sur une seule page à votre nom, hoplien.fr/@vous, à mettre dans votre bio Instagram, TikTok ou LinkedIn. Gratuite, avec un petit bouton Hoplien en bas. En Pro : jusqu'à 10 pages, sans mention Hoplien, et toute la personnalisation (dégradés, couleurs, styles de boutons, polices).</span></div>
<div class="gcarte" style="padding:20px"><span class="gc-t" style="padding:0">Statistiques détaillées</span><span class="gc-d" style="padding:0">D'où viennent vos clics (Facebook, Google, e-mail...), mobile ou ordinateur, et l'évolution mois par mois sur un an.</span></div>
</div>
<div class="encart"><p>🎄 <b>Offre spéciale jusqu'au 31 décembre</b> : 0,99 € TTC pour 1 an au lieu de 4,99 €, avec le code NOEL appliqué automatiquement.</p><p><b>4,99 € TTC pour 1 an, payé une seule fois.</b> Pas d'abonnement, pas de renouvellement automatique : vous recevez un rappel avant la fin, et vous décidez si vous reprenez une année. Sans publicité, données hébergées en Europe.</p><p>Votre compte passe en Pro tout seul, quelques secondes après la validation. Les fonctions marquées « bientôt » s'ajoutent sans supplément dès leur sortie.</p><p id="payer"><a class="btn" id="pro-payer" href="{R}compte/" style="display:inline-block;text-decoration:none">Créer mon compte ou me connecter</a></p><p class="petit-txt" id="pro-qui">Un compte Hoplien gratuit est nécessaire avant de payer : c'est lui qui passera en Pro.</p><p class="petit-txt">Paiement sécurisé. Une question : <a href="mailto:contact@hoplien.fr">contact@hoplien.fr</a></p><p><a href="{R}" style="text-decoration:none">Ou continuer avec Hoplien gratuit</a></p></div>
</div>''')
page("/pro/bienvenue/", "Bienvenue dans Hoplien Pro", "Merci pour votre confiance.", '''
<div class="g-tete"><div class="wrap">
<h1>Merci, bienvenue dans Hoplien Pro</h1>
<p class="chapo">Votre compte Hoplien est maintenant Pro : redirection directe, statistiques détaillées de chaque lien et QR codes à votre logo sont actifs. Vous recevez le reçu par e-mail, avec le lien pour gérer ou arrêter votre abonnement.</p>
<p><a class="btn" href="{R}compte/" style="display:inline-block;text-decoration:none">Ouvrir mon compte</a></p>
<p class="petit-txt">Un souci avec votre abonnement ? Écrivez à <a href="mailto:contact@hoplien.fr">contact@hoplien.fr</a>, nous répondons rapidement.</p>
</div></div>''', robots="noindex,nofollow", sitemap=False)

page("/newsletter/", "Newsletter Hoplien", "Inscription et désinscription aux nouveautés Hoplien.", '''
<div class="g-tete"><div class="wrap">
<h1 id="nl-titre">Les nouveautés Hoplien</h1>
<p class="chapo" id="nl-texte">Recevez les nouvelles fonctions et nos astuces pour vos liens, 2 e-mails par mois au maximum.</p>
<form class="nl-f" data-src="page" style="max-width:520px"><div class="nl-l"><input type="email" required placeholder="votre@email.fr" autocomplete="email" aria-label="Votre adresse e-mail"><button class="btn" type="submit">S'inscrire</button></div><p class="nl-msg" role="status"></p></form>
</div></div>''', robots="noindex,follow", sitemap=False)

# Page lien en bio (2 déc 2026) : alternative française à Linktree. Mots-clés : lien en bio, linktree gratuit, linktree français, créer un linktree.
BIO_FAQ = [
 ("La page lien en bio Hoplien est-elle vraiment gratuite ?", "Oui. Vous créez votre page, ajoutez jusqu'à 30 liens et 18 réseaux sociaux et voyez les clics, sans payer. Un bouton « Créez votre page » s'affiche en bas de la page gratuite."),
 ("Quelle est la différence avec Linktree ?", "Le principe est le même : une page qui regroupe tous vos liens, à mettre dans votre bio. Hoplien est en français, sans mot de passe, avec une adresse courte hoplien.fr/@vous, et il est relié au raccourcisseur de liens et aux QR codes Hoplien."),
 ("Comment mettre ma page dans ma bio Instagram ou TikTok ?", "Copiez l'adresse hoplien.fr/@votrenom depuis Mon compte, puis collez-la dans Modifier le profil, au champ Liens (Instagram) ou Site web (TikTok)."),
 ("Puis-je voir combien de personnes cliquent ?", "Oui : le nombre de visites de la page et le nombre de clics de chaque lien sur 30 jours, dans Mon compte."),
 ("Que contient l'offre Pro ?", "Jusqu'à 10 pages, plus de bouton Hoplien en bas, fond uni ou dégradé, couleurs libres pour le texte et les boutons, 5 styles et 3 formes de boutons, 6 polices, photo ronde ou carrée en 3 tailles et un lien mis en avant qui pulse ou brille. 0,99 € pour un an jusqu'au 31 décembre, puis 4,99 €."),
 ("Mes liens sont-ils vérifiés ?", "Oui. Comme pour les liens courts, les sites dangereux connus sont refusés, et chaque page peut être signalée."),
]
_BIO_FAQ_HTML = "".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in BIO_FAQ)
page("/lien-en-bio/", "Lien en bio gratuit : l'alternative française à Linktree", "Créez gratuitement votre page lien en bio : tous vos liens, vos réseaux et votre photo sur une seule page, hoplien.fr/@vous. En français, sans mot de passe, avec les clics de chaque lien.", """
<div class="g-tete lb-tete"><div class="wrap lb-hero">
<div class="lb-txt">
<p class="fil"><a href="{R}">Hoplien</a> <span aria-hidden="true">/</span> Lien en bio</p>
<h1>Tous vos liens sur une seule page, gratuite.</h1>
<p class="chapo">Votre lien en bio pour Instagram, TikTok ou LinkedIn : une page à votre nom, <b>hoplien.fr/@vous</b>, avec votre photo, vos réseaux sociaux et tous vos boutons. En français, sans mot de passe.</p>
<p class="lb-cta"><a class="btn" href="{R}compte/?src=lien-en-bio#bio">Créer ma page gratuite</a> <a class="lien-btn" href="{R}@hoplien">Voir un exemple</a></p>
<ul class="lb-pts"><li>Prête en 2 minutes</li><li>Les clics de chaque lien</li><li>Aperçu en direct pendant que vous la créez</li></ul>
</div>
<div class="lb-tel" aria-hidden="true"><iframe src="{R}@hoplien/" title="Exemple de page lien en bio" loading="lazy" tabindex="-1"></iframe></div>
</div></div>
<div class="wrap g-corps lb-corps">
<h2>Ce que vous mettez sur votre page</h2>
<div class="trois">
<div><h3>Vos liens</h3><p>Boutique, prise de rendez-vous, dernière vidéo, formulaire : jusqu'à 30 lignes, avec un emoji, une image ou le logo du site, et des titres de section pour ranger.</p></div>
<div><h3>Vos réseaux</h3><p>Instagram, TikTok, YouTube, WhatsApp, Snapchat, LinkedIn, Spotify, Twitch et d'autres : tapez votre pseudo, l'icône et le lien se font tout seuls.</p></div>
<div><h3>Votre style</h3><p>Photo ou logo, nom, présentation et thème de couleurs. En Pro : dégradés, couleurs libres, styles de boutons, polices.</p></div>
</div>
<h2>Créer votre page en 3 étapes</h2>
<ol class="pas">
<li><b>Ouvrez Mon compte</b> et entrez votre e-mail : un code arrive, pas de mot de passe à retenir.</li>
<li><b>Touchez « Ma page bio »</b>, choisissez votre adresse hoplien.fr/@vous et ajoutez vos liens. L'aperçu se met à jour à chaque modification.</li>
<li><b>Copiez l'adresse</b> et collez-la dans la bio de vos réseaux. C'est en ligne.</li>
</ol>
<h2>Gratuit ou Pro</h2>
<table class="lb-tab">
<thead><tr><th scope="col"></th><th scope="col">Gratuit</th><th scope="col">Pro</th></tr></thead>
<tbody>
<tr><th scope="row">Pages</th><td>1</td><td>Jusqu'à 10</td></tr>
<tr><th scope="row">Liens, réseaux, image par lien</th><td>Oui</td><td>Oui</td></tr>
<tr><th scope="row">Visites et clics sur 30 jours</th><td>Oui</td><td>Oui</td></tr>
<tr><th scope="row">Thèmes</th><td>3</td><td>6, plus vos couleurs</td></tr>
<tr><th scope="row">Dégradés, styles de boutons, polices</th><td>Non</td><td>Oui</td></tr>
<tr><th scope="row">Lien mis en avant (animation)</th><td>Non</td><td>Oui</td></tr>
<tr><th scope="row">Bouton Hoplien en bas</th><td>Oui</td><td>Non</td></tr>
</tbody></table>
<p class="petit-txt">Pro : 0,99 € pour un an jusqu'au 31 décembre, puis 4,99 €, payé une fois. <a href="{R}pro/?src=lien-en-bio">Voir l'offre Pro</a></p>
<h2>Pourquoi Hoplien pour votre lien en bio</h2>
<ul>
<li><b>En français, de bout en bout</b> : l'éditeur, l'aide et le support.</li>
<li><b>Une adresse courte</b> qui se dit à voix haute et tient sur une carte de visite : hoplien.fr/@vous.</li>
<li><b>Tout au même endroit</b> : votre page, vos <a href="{R}">liens courts</a> et vos QR codes dans le même compte.</li>
<li><b>Des liens vérifiés</b> contre les sites dangereux connus, et des données hébergées en Europe.</li>
</ul>
<h2 id="questions">Questions fréquentes</h2>
<div class="faq">""" + _BIO_FAQ_HTML + """</div>
<h2>Nos guides sur le lien en bio</h2>
<ul>
<li><a href="{R}guides/linktree-c-est-quoi/">Linktree, c'est quoi ?</a></li>
<li><a href="{R}guides/lien-en-bio-instagram/">Lien en bio Instagram : l'ajouter et mettre plusieurs liens</a></li>
<li><a href="{R}guides/mettre-un-lien-en-bio-tiktok/">Mettre un lien en bio TikTok</a></li>
<li><a href="{R}guides/que-veut-dire-lien-en-bio/">Que veut dire « lien en bio » ?</a></li>
<li><a href="{R}guides/creer-un-linktree-gratuit/">Créer un Linktree gratuit en français</a></li>
</ul>
<p class="lb-cta"><a class="btn" href="{R}compte/?src=lien-en-bio-bas#bio">Créer ma page lien en bio</a></p>
</div>""", schema=[{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in BIO_FAQ]},
 {"@context": "https://schema.org", "@type": "WebApplication", "name": "Hoplien, lien en bio", "url": BASE + "/lien-en-bio/", "applicationCategory": "SocialNetworkingApplication", "operatingSystem": "Tous", "inLanguage": "fr", "offers": [{"@type": "Offer", "price": "0", "priceCurrency": "EUR", "name": "Gratuit"}, {"@type": "Offer", "price": "0.99", "priceCurrency": "EUR", "name": "Pro, 1 an (offre jusqu'au 31 décembre 2026)"}]},
 {"@context": "https://schema.org", "@type": "HowTo", "name": "Créer sa page lien en bio gratuite", "step": [{"@type": "HowToStep", "text": "Ouvrez Mon compte et entrez votre e-mail, puis le code reçu."}, {"@type": "HowToStep", "text": "Touchez Ma page bio, choisissez votre adresse hoplien.fr/@vous et ajoutez vos liens."}, {"@type": "HowToStep", "text": "Copiez l'adresse et collez-la dans la bio de vos réseaux."}]}])

# Connecteur IA (MCP)
MCP_URL = "https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/hop-mcp"
IA_FAQ = [
 ("C'est quoi un connecteur MCP ?", "MCP (Model Context Protocol) est la norme qui permet à une IA comme Claude, ChatGPT ou Le Chat d'utiliser un service extérieur. Une fois le connecteur Hoplien ajouté, votre IA peut créer de vrais liens courts hoplien.fr au lieu d'inventer une adresse."),
 ("Le connecteur est-il gratuit ?", "Oui, comme Hoplien. Il faut juste un compte Hoplien gratuit, sans mot de passe, pour obtenir votre adresse personnelle. Vos liens arrivent ensuite dans votre tableau de bord."),
 ("Faut-il un abonnement payant à l'IA ?", "Ça dépend de l'IA. Sur Claude, toutes les offres acceptent les connecteurs personnalisés, avec un seul connecteur personnalisé sur l'offre gratuite. Sur ChatGPT, il faut activer le mode développeur, réservé à certaines offres. Le Chat de Mistral accepte aussi les connecteurs MCP, et Gemini les applications personnalisées depuis sa version web."),
 ("Mes liens créés depuis l'IA sont-ils vérifiés ?", "Oui. Ils passent par les mêmes contrôles anti-arnaque que sur le site : sites dangereux, traceurs d'adresse IP et liens déjà raccourcis sont refusés."),
 ("L'IA voit-elle mes données ?", "L'IA ne voit que ce que le connecteur lui renvoie : le lien court créé, le QR code, ou la liste de vos liens et de leurs clics. Votre adresse e-mail n'est jamais transmise."),
 ("J'ai partagé mon adresse personnelle par erreur, que faire ?", "Allez dans Mon compte, rubrique Hoplien dans votre IA, et cliquez sur Générer une nouvelle adresse. L'ancienne cesse de fonctionner tout de suite."),
]
IA_JSON = '{\n  "mcpServers": {\n    "hoplien": {\n      "type": "http",\n      "url": "VOTRE_ADRESSE"\n    }\n  }\n}'
page("/ia/", "Raccourcir un lien depuis Claude, ChatGPT ou Le Chat : Hoplien", "Ajoutez Hoplien à votre IA : demandez « raccourcis ce lien » à Claude, ChatGPT ou Le Chat et obtenez un lien court hoplien.fr et son QR code. Gratuit.", '''
<div class="g-tete"><div class="wrap">
<p class="fil"><a href="{R}">Hoplien</a> <span aria-hidden="true">/</span> Connecteur IA</p>
<h1>Raccourcir un lien depuis votre IA</h1>
<p class="chapo">Écrivez « raccourcis ce lien » à Claude, ChatGPT ou Le Chat, et recevez un vrai lien hoplien.fr, vérifié contre les arnaques, avec son QR code. Connectez-vous à votre compte gratuit, copiez votre adresse de connecteur et ajoutez-la une fois à votre IA, en deux minutes.</p>
</div></div>
<div class="wrap g-index ia-page">
<section class="tb-ia" aria-labelledby="ia-adr">
  <h2 id="ia-adr">Votre adresse de connecteur</h2>
  <div id="ia-perso"><p>Chaque compte Hoplien a sa propre adresse de connecteur : vos liens arrivent dans votre tableau de bord, vous pouvez choisir leur nom et demander à l'IA combien de clics ils ont reçus.</p>
  <p><a class="btn" href="{R}compte/?retour=ia" style="display:inline-block;text-decoration:none">Obtenir mon adresse</a></p>
  <p class="petit-txt">Compte gratuit et sans mot de passe : un code à 6 chiffres arrive par e-mail.</p></div>
  <p class="petit-txt">Cette adresse donne accès à votre compte : ne la partagez pas.</p>
</section>

<article class="g-corps ia-corps">
<h2>Ce que vous pouvez demander</h2>
<ul class="ia-ex">
<li>« Raccourcis ce lien : https://www.exemple.fr/une-tres-longue-adresse »</li>
<li>« Fais un lien court nommé soldes-noel vers ma page promo » </li>
<li>« Donne-moi le QR code de hoplien.fr/soldes-noel »</li>
<li>« Quels sont mes liens les plus cliqués cette semaine ? »</li>
</ul>
<p>L'IA choisit seule le bon outil parmi les trois que propose le connecteur : raccourcir un lien, créer un QR code et lister vos liens avec leurs clics.</p>

<h2>Ajouter Hoplien à Claude</h2>
<ol class="pas">
<li>Le plus simple : connectez-vous plus haut et cliquez sur <b>Ajouter à Claude</b>, la fenêtre d'ajout s'ouvre déjà remplie.</li>
<li>Sinon, sur claude.ai, ouvrez <b>Personnaliser</b>, puis <b>Connecteurs</b>, et cliquez sur <b>Ajouter un connecteur personnalisé</b>.</li>
<li>Nommez-le Hoplien et collez votre adresse de connecteur, puis validez.</li>
<li>Dans une conversation, vérifiez que Hoplien est activé dans le menu des outils, et demandez « raccourcis ce lien ».</li>
</ol>

<h2>Ajouter Hoplien à ChatGPT</h2>
<ol class="pas">
<li>Ouvrez <b>Paramètres</b>, puis <b>Applications et connecteurs</b>.</li>
<li>Dans les réglages avancés, activez le <b>mode développeur</b>.</li>
<li>Cliquez sur <b>Créer</b>, nommez le connecteur Hoplien, collez l'adresse et choisissez <b>sans authentification</b>.</li>
<li>Dans une nouvelle conversation, ajoutez Hoplien depuis le menu des outils.</li>
</ol>
<p class="astuce">Les menus de ChatGPT changent souvent. Si vous ne trouvez pas le mode développeur, il n'est peut-être pas inclus dans votre offre.</p>

<h2>Ajouter Hoplien au Chat de Mistral</h2>
<ol class="pas">
<li>Ouvrez le menu <b>Connecteurs</b> du Chat.</li>
<li>Choisissez <b>Ajouter un connecteur</b>, puis connecteur MCP personnalisé.</li>
<li>Collez l'adresse du connecteur et enregistrez.</li>
</ol>

<h2>Ajouter Hoplien à Gemini</h2>
<ol class="pas">
<li>Sur ordinateur, ouvrez gemini.google.com, puis <b>Paramètres</b> et <b>Applications connectées</b> (Connected Apps).</li>
<li>Dans <b>Applications personnalisées</b>, choisissez <b>Ajouter une application</b> (Add a custom app).</li>
<li>Collez l'adresse du connecteur, validez, puis approuvez la connexion.</li>
<li>L'application apparaît ensuite aussi dans Gemini sur votre téléphone.</li>
</ol>
<p class="astuce">Google déploie cette option progressivement, d'abord avec l'interface en anglais. Si vous ne la voyez pas, passez Gemini en anglais ou réessayez plus tard.</p>

<h2>Pour les développeurs : Claude Code, Cursor, VS Code</h2>
<p>Le connecteur utilise le transport HTTP de MCP, sans authentification à configurer : la clé est dans votre adresse personnelle. Remplacez VOTRE_ADRESSE par celle affichée plus haut une fois connecté. Dans un fichier de configuration MCP :</p>
<pre class="code">''' + IA_JSON + '''</pre>
<p>Avec Claude Code, une seule commande suffit :</p>
<pre class="code">claude mcp add --transport http hoplien VOTRE_ADRESSE</pre>

<h2>Questions fréquentes</h2>
''' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in IA_FAQ) + '''
<div class="g-cta-bas"><p>Pas d'IA sous la main ? Hoplien marche aussi directement sur le site.</p><a class="btn" href="{R}" style="display:inline-block;text-decoration:none">Raccourcir un lien</a></div>
</article>
</div>''', schema=[
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in IA_FAQ]},
 {"@context": "https://schema.org", "@type": "HowTo", "name": "Ajouter le connecteur Hoplien à Claude", "step": [{"@type": "HowToStep", "text": t} for t in ["Ouvrez Paramètres, puis Connecteurs.", "Cliquez sur Ajouter un connecteur personnalisé.", "Nommez-le Hoplien, collez l'adresse du connecteur et validez.", "Activez Hoplien dans une conversation et demandez de raccourcir un lien."]]},
 {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Connecteur IA", "item": BASE + "/ia/"}]}])

# Appli (PWA)
APP_FAQ = [
 ("L'appli Hoplien est-elle gratuite ?", "Oui, entièrement. Elle s'installe directement depuis le site, sans passer par l'App Store ni le Play Store, sans pub et sans inscription."),
 ("Pourquoi Hoplien n'est pas sur le Play Store ou l'App Store ?", "Hoplien est une appli web installable (PWA). Elle s'installe depuis le navigateur, prend très peu de place et se met à jour toute seule, sans téléchargement."),
 ("Comment raccourcir un lien depuis une autre appli ?", "Sur Android, une fois Hoplien installé, ouvrez la page à raccourcir (YouTube, Amazon, un article...), touchez Partager puis Hoplien : le lien court est créé tout de suite. Sur iPhone, copiez le lien et collez-le dans l'appli Hoplien."),
 ("L'appli marche-t-elle sans connexion ?", "Elle s'ouvre même sans réseau, mais il faut une connexion pour créer un lien court, puisque le lien doit être enregistré sur nos serveurs."),
 ("Comment désinstaller Hoplien ?", "Comme n'importe quelle appli : appui long sur l'icône puis Supprimer sur téléphone. Sur ordinateur, ouvrez Hoplien, cliquez sur le menu de la fenêtre puis Désinstaller."),
 ("Mes liens sont-ils synchronisés entre le téléphone et l'ordinateur ?", "Oui, si vous êtes connecté à votre compte gratuit sur les deux : vos liens et leurs clics apparaissent partout."),
]
page("/appli/", "Appli Hoplien : raccourcir un lien depuis téléphone ou PC", "Installez gratuitement l'appli Hoplien sur Android, iPhone, Windows ou Mac, sans store. Raccourcissez un lien depuis le menu Partager de vos applis.", '''
<div class="g-tete"><div class="wrap">
<p class="fil"><a href="{R}">Hoplien</a> <span aria-hidden="true">/</span> Appli</p>
<h1>L'appli Hoplien, sur téléphone et ordinateur</h1>
<p class="chapo">Une icône Hoplien sur votre écran, et vos liens courts en deux secondes. L'appli est gratuite, sans pub et s'installe directement depuis le site, sans passer par un store.</p>
<p class="install-gros"><button class="btn cache" id="installer2" type="button">Installer Hoplien maintenant</button></p>
</div></div>
<div class="wrap g-index ia-page">
<article class="g-corps ia-corps">
<h2>Ce que l'appli change</h2>
<ul class="ia-ex">
<li>Hoplien s'ouvre en plein écran, comme une vraie appli, depuis son icône.</li>
<li>Sur Android, Hoplien apparaît dans le menu Partager : partagez une page, elle est raccourcie aussitôt.</li>
<li>Un appui long sur l'icône donne accès à Mes liens et au connecteur IA.</li>
<li>Elle pèse presque rien et se met à jour toute seule.</li>
</ul>

<h2>Installer Hoplien sur Android</h2>
<ol class="pas">
<li>Ouvrez <b>hoplien.fr</b> dans Chrome.</li>
<li>Touchez le bouton <b>Installer Hoplien maintenant</b> en haut de cette page, ou le menu <b>⋮</b> puis <b>Installer l'application</b>.</li>
<li>Confirmez : l'icône Hoplien apparaît sur votre écran d'accueil.</li>
<li>Pour raccourcir un lien depuis une autre appli, touchez <b>Partager</b> puis <b>Hoplien</b>.</li>
</ol>

<h2>Installer Hoplien sur iPhone et iPad</h2>
<ol class="pas">
<li>Ouvrez <b>hoplien.fr</b> dans Safari ou Chrome.</li>
<li>Touchez le bouton <b>Partager</b> (le carré avec une flèche vers le haut, en bas dans Safari, dans la barre d'adresse dans Chrome).</li>
<li>Faites défiler et choisissez <b>Sur l'écran d'accueil</b>, puis <b>Ajouter</b>.</li>
</ol>
<p class="astuce">Sur iPhone, Apple ne permet pas aux applis web d'apparaître dans le menu Partager. Copiez simplement le lien et collez-le dans Hoplien.</p>

<h2>Installer Hoplien sur ordinateur (Windows, Mac, Linux)</h2>
<ol class="pas">
<li>Ouvrez <b>hoplien.fr</b> dans Chrome ou Edge.</li>
<li>Cliquez sur l'icône d'installation à droite de la barre d'adresse, ou sur le bouton <b>Installer Hoplien maintenant</b>.</li>
<li>Hoplien s'ouvre dans sa propre fenêtre. Vous le retrouvez dans le menu Démarrer, le Dock ou le lanceur d'applis.</li>
</ol>
<p class="astuce">Sur Mac avec Safari, utilisez le menu <b>Fichier</b> puis <b>Ajouter au Dock</b>.</p>

<h2>Questions fréquentes</h2>
''' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in APP_FAQ) + '''
<div class="g-cta-bas"><p>Vous préférez votre IA ? Hoplien marche aussi dans Claude, ChatGPT et Le Chat.</p><a class="btn" href="{R}ia/" style="display:inline-block;text-decoration:none">Connecteur IA</a></div>
</article>
</div>''', schema=[
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in APP_FAQ]},
 {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Hoplien", "url": BASE + "/appli/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Android, iOS, Windows, macOS, Linux", "inLanguage": "fr", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}},
 {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Appli", "item": BASE + "/appli/"}]}])

# Signaler
page("/signaler/", "Signaler un lien Hoplien dangereux ou frauduleux", "Un lien hoplien.fr mène vers une arnaque, un virus ou un contenu illégal ? Signalez-le, nous l'examinons rapidement.", '''
<div class="wrap hero">
  <h1>Signaler un lien</h1>
  <p class="chapo">Un lien hoplien.fr vous semble mener vers une arnaque, un faux site, un virus ou un contenu illégal ? Dites-le nous. Un lien signalé plusieurs fois est bloqué automatiquement en attendant notre vérification.</p>
  <form class="signal-f" id="sig">
    <label for="s-code">Le lien Hoplien</label>
    <input id="s-code" type="text" placeholder="hoplien.fr/ab3k9" required>
    <label for="s-motif">Ce qui ne va pas (facultatif)</label>
    <select id="s-motif" name="motif"><option>Arnaque ou faux site</option><option>Virus ou téléchargement dangereux</option><option>Contenu illégal</option><option>Spam</option><option>Autre</option></select>
    <button class="btn" type="submit">Signaler ce lien</button>
    <p class="err" id="sig-msg" role="status" style="color:var(--encre)"></p>
  </form>
  <p class="petit-txt">Une urgence ou une demande officielle ? Écrivez-nous à <a href="mailto:contact@hoplien.fr">contact@hoplien.fr</a>.</p>
</div>''')

# Lien bloqué et lien introuvable (servis par le Worker)
page("/bloque/", "Lien bloqué par Hoplien", "Ce lien court a été bloqué.", '''
<div class="wrap hero">
  <h1>Ce lien a été bloqué<span class="slash">.</span></h1>
  <p class="chapo">Ce lien court menait vers un site signalé comme dangereux ou frauduleux. Pour votre sécurité, nous ne vous y envoyons pas.</p>
  <p><a class="btn" href="{R}" style="display:inline-block;text-decoration:none">Aller sur Hoplien</a></p>
</div>''', robots="noindex,nofollow", sitemap=False)
page("/introuvable/", "Lien introuvable : Hoplien", "Ce lien court n'existe pas.", '''
<div class="wrap hero">
  <h1>Ce lien n'existe pas<span class="slash">.</span></h1>
  <p class="chapo">Le lien court que vous avez ouvert n'existe pas ou a été supprimé par son créateur. Vérifiez qu'il n'y a pas d'erreur de frappe.</p>
  <p><a class="btn" href="{R}" style="display:inline-block;text-decoration:none">Raccourcir un lien</a></p>
</div>''', robots="noindex,nofollow", sitemap=False)

# Mentions légales
page("/mentions-legales/", "Mentions légales et confidentialité : Hoplien", "Mentions légales, données personnelles et conditions d'utilisation de Hoplien.", '''
<div class="wrap hero"><article>
<h1>Mentions légales</h1>
<h2>Éditeur</h2><p>Hoplien est édité par Jérémy Dacier-Jury, 9 passage des Tisserands, 38790 Charantonnay. Contact : <a href="mailto:contact@hoplien.fr">contact@hoplien.fr</a>.</p>
<h2>Hébergement</h2><p>Site servi par Cloudflare, Inc. (101 Townsend St, San Francisco, CA 94107, États-Unis) et GitHub, Inc. Base de données hébergée dans l'Union européenne par Supabase.</p>
<h2>Utilisation du service</h2><p>Hoplien permet de raccourcir des liens. Il est interdit de l'utiliser pour des arnaques, de l'hameçonnage, des logiciels malveillants, du spam, des contenus illégaux ou pour masquer la destination d'un lien de façon trompeuse. Tout lien de ce type est bloqué ou supprimé, sans préavis. Vous pouvez <a href="{R}signaler/">signaler un lien</a> à tout moment.</p>
<h2>Données personnelles</h2><p>Quand vous créez un lien, nous enregistrons le lien d'origine, la date et une empreinte chiffrée de votre adresse IP (qui ne permet pas de la retrouver), pour limiter les abus. Si vous créez un compte, nous gardons votre adresse e-mail pour vous envoyer vos codes de connexion, et rien d'autre. Pour les clics, nous comptons seulement leur nombre par jour : nous n'enregistrons pas l'adresse IP ni l'identité des personnes qui cliquent. Vous pouvez supprimer vos liens depuis votre compte, et supprimer vous-même votre compte à tout moment (en bas de la page <a href="{R}compte/">Mon compte</a>) : votre adresse e-mail et tous vos liens sont alors effacés immédiatement. Vous pouvez aussi écrire à <a href="mailto:contact@hoplien.fr">contact@hoplien.fr</a> pour exercer vos droits d'accès, de rectification ou d'effacement (RGPD).</p>
<h2>Liens affiliés</h2><p>Certains guides contiennent des liens vers Amazon. En tant que Partenaire Amazon, Hoplien réalise un bénéfice sur les achats remplissant les conditions requises, sans surcoût pour vous. Les liens courts créés par les visiteurs ne sont jamais modifiés.</p>
<h2>Mesure d'audience</h2><p>Nous mesurons l'audience du site de façon anonyme (pages vues), sans cookie publicitaire.</p>
</article></div>''')

# Guides
def page_guide(g):
    corps = g["corps"]
    sommaire = []
    def _h2(m):
        t = m.group(1); i = slugid(t); sommaire.append((i, _re.sub(r"<[^>]+>", "", t)))
        return f'<h2 id="{i}">{t}</h2>'
    corps = _re.sub(r"<h2>(.*?)</h2>", _h2, corps)
    som = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in sommaire) + '<li><a href="#questions">Questions fréquentes</a></li>'
    mat = ""
    if g.get("produits"):
        from urllib.parse import quote_plus
        cartes = "".join(f'<a class="prod" href="https://www.amazon.fr/s?k={quote_plus(r)}&tag=hoplienfr-21" rel="sponsored nofollow noopener" target="_blank"><span class="prod-t">{t}</span><span class="prod-d">{d}</span><span class="prod-v">Voir les modèles sur Amazon</span></a>' for t, d, r in g["produits"])
        mat = f'<h2 id="materiel">Le matériel utile</h2><p>Quelques accessoires qui facilitent la vie, choisis pour cet usage.</p><div class="prods">{cartes}</div><p class="petit-txt">En tant que Partenaire Amazon, Hoplien réalise un bénéfice sur les achats remplissant les conditions requises. Cela ne change rien au prix pour vous.</p>'
        som = som.replace('<li><a href="#questions">', '<li><a href="#materiel">Le matériel utile</a></li><li><a href="#questions">')
    faq = "".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in g["faq"])
    liees = [GPAR[x] for x in g["liees"] if x in GPAR and x != g["slug"]]
    if len(liees) < 3:
        liees += [x for x in GUIDES[::-1] if x["slug"] != g["slug"] and x not in liees][:3 - len(liees)]
    lire = "".join(carte_guide(x, "{R}") for x in liees[:3])
    maj = "Publié le " + date_fr(g["date"]) if g["maj"] == g["date"] else "Mis à jour le " + date_fr(g["maj"])
    body = f"""<div class="g-tete"><div class="wrap">
<p class="fil"><a href="{{R}}">Hoplien</a> <span aria-hidden="true">/</span> <a href="{{R}}guides/">Guides</a></p>
<h1>{g["titre"]}</h1>
<p class="chapo">{g["chapo"]}</p>
<p class="g-meta">{maj}, {minutes(g)} min de lecture</p>
</div></div>
<div class="wrap g-grille">
<article class="g-corps">
<nav class="g-som" aria-label="Sommaire"><p>Dans ce guide</p><ol>{som}</ol></nav>
{corps}
{mat}
<h2 id="questions">Questions fréquentes</h2>
{faq}
</article>
<aside class="g-cote">
<div class="g-cta"><p class="g-cta-t">Raccourcir un lien</p><p>Gratuit, sans compte, QR code offert. Chaque lien est vérifié contre les arnaques.</p>
<form action="{{R}}" method="get"><label class="cache-v" for="u-cote">Votre lien</label><input id="u-cote" name="u" type="text" inputmode="url" placeholder="Collez votre lien" required><button class="btn" type="submit">Raccourcir</button></form></div>
</aside>
</div>
<section class="g-lire"><div class="wrap"><h2>À lire aussi</h2><div class="gcartes">{lire}</div></div></section>"""
    url = f"{BASE}/guides/{g['slug']}/"
    schema = [
      {"@context": "https://schema.org", "@type": "Article", "headline": g["titre"], "description": g["desc"], "inLanguage": "fr", "datePublished": g["date"], "dateModified": g["maj"], "image": f"{BASE}/assets/og/guides-{g['slug']}.png", "mainEntityOfPage": url, "author": {"@type": "Organization", "name": "Hoplien", "url": BASE + "/"}, "publisher": {"@type": "Organization", "name": "Hoplien", "logo": {"@type": "ImageObject", "url": BASE + "/assets/icon-512.png"}}},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in g["faq"]]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Hoplien", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": BASE + "/guides/"}, {"@type": "ListItem", "position": 3, "name": g["court"], "item": url}]},
    ]
    page(f"/guides/{g['slug']}/", g["titre"], g["desc"], body, schema=schema, qr=bool(g.get("qr")))
for g in GUIDES:
    page_guide(g)
page("/guides/", "Guides Hoplien : liens courts, QR codes et sécurité des liens", "Nos guides pas à pas pour raccourcir un lien, créer un QR code gratuit, suivre ses clics et repérer les liens d'arnaque.", """<div class="g-tete"><div class="wrap">
<h1>Guides</h1><p class="chapo">Raccourcir un lien, imprimer un QR code, suivre ses clics, repérer une arnaque : nos conseils pas à pas, en français.</p>
</div></div>
<div class="wrap g-index"><div class="gcartes">""" + "".join(carte_guide(g, "{R}") for g in GUIDES[::-1]) + "</div></div>")

open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{AUJ}</lastmod></url>\n" for p in pages) + "</urlset>\n")
ROBOTS = """User-agent: *
Allow: /
Disallow: /compte/
Disallow: /bloque/
Disallow: /introuvable/

# Moteurs de réponse et assistants IA : bienvenus
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: Bingbot
Allow: /

Sitemap: https://hoplien.fr/sitemap.xml
"""
open(os.path.join(ROOT, "robots.txt"), "w").write(ROBOTS)
LLMS = "# Hoplien\n\n> Hoplien (hoplien.fr) est un raccourcisseur de liens français, gratuit et sans inscription. Il transforme un long lien en lien court (hoplien.fr/ab3k9), crée un QR code téléchargeable, affiche un aperçu de 5 secondes sans pub qui montre la destination avant la redirection, et vérifie chaque lien contre les arnaques.\n\n## Fonctions\n\n- Raccourcir un lien gratuitement, sans compte : collez le lien sur https://hoplien.fr/\n- QR code gratuit, sans expiration, à télécharger en image\n- Compte gratuit sans mot de passe (code à 6 chiffres par e-mail) : nom personnalisé (hoplien.fr/soldes-noel), liste de ses liens et nombre de clics par jour\n- Anti-arnaque : sites dangereux, traceurs d'adresse IP et liens déjà raccourcis refusés ; signalement public des liens (https://hoplien.fr/signaler/)\n- Connecteur IA (MCP) pour Claude, ChatGPT et Le Chat : https://hoplien.fr/ia/ (adresse personnelle dans Mon compte, compte gratuit requis ; transport HTTP ; outils raccourcir_lien, qr_code, mes_liens)\n- Page lien en bio gratuite (alternative française à Linktree) : https://hoplien.fr/lien-en-bio/ ; chaque page a l'adresse hoplien.fr/@nom (réseaux sociaux, liens, images, statistiques de clics ; en Pro jusqu'à 10 pages et personnalisation complète)\n- Appli installable (PWA) sur Android, iPhone et ordinateur, avec partage de lien depuis le menu Partager sur Android : https://hoplien.fr/appli/\n- Données hébergées dans l'Union européenne, aucune adresse IP des visiteurs enregistrée\n\n## Pages utiles\n\n" + "".join(f"- [{g['titre']}]({BASE}/guides/{g['slug']}/): {g['desc']}\n" for g in GUIDES) + "- [Mentions légales](https://hoplien.fr/mentions-legales/)\n\n## Contact\n\ncontact@hoplien.fr\n"
open(os.path.join(ROOT, "llms.txt"), "w").write(LLMS)
MANIF = {"id": "/", "name": "Hoplien : raccourcisseur de liens", "short_name": "Hoplien", "description": "Raccourcisseur de liens gratuit, QR codes et clics", "start_url": "/?pwa=1", "scope": "/", "display": "standalone", "orientation": "portrait", "categories": ["utilities", "productivity"], "share_target": {"action": "/", "method": "GET", "params": {"title": "t", "text": "x", "url": "u"}}, "shortcuts": [{"name": "Mes liens", "url": "/compte/", "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192"}]}, {"name": "Connecteur IA", "url": "/ia/", "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192"}]}], "background_color": "#EDF1FF", "theme_color": "#2F4BFF", "lang": "fr", "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
open(os.path.join(ROOT, "site.webmanifest"), "w").write(json.dumps(MANIF, ensure_ascii=False, indent=1))
print("ok", len(pages), "pages")
