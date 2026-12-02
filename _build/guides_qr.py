# Guides QR code (décembre 2026), demande de Jeremy du 2 déc : « fais tous les guides QR code ».
# Un guide par jour ouvré à partir du 3 déc (règle : une page par site et par jour au maximum).
# Les QR codes sont les recherches les plus nombreuses du site (Ubersuggest France : comment scanner un qr code 18 100/mois,
# qr code carte de visite, taille minimale qr code, arnaque qr code, qr code dynamique...).

CTA = '<div class="astuce"><p><b>Votre QR code gratuit avec Hoplien.</b> Collez votre lien sur <a href="{R}">hoplien.fr</a> : vous obtenez un lien court et son QR code à télécharger, gratuit, sans inscription et sans date d\'expiration.</p></div>'

QR = [
{
 "slug": "comment-scanner-un-qr-code",
 "date": "2026-12-03", "maj": "2026-12-03",
 "titre": "Comment scanner un QR code avec son téléphone (iPhone et Android)",
 "court": "Scanner un QR code",
 "desc": "Scanner un QR code avec l'appareil photo d'un iPhone ou d'un Android, sans application, et que faire quand ça ne marche pas. Le guide simple, pas à pas.",
 "chapo": "Un QR code sur une affiche, un menu ou un courrier, et vous ne savez pas comment l'ouvrir ? Bonne nouvelle : sur presque tous les téléphones récents, l'appareil photo suffit. Voici comment faire, et quoi vérifier avant de toucher le lien.",
 "corps": """
<h2>Sur iPhone</h2>
<ol class="pas">
<li><b>Ouvrez l'appareil photo</b>, comme pour prendre une photo.</li>
<li><b>Visez le QR code</b> en le gardant entier dans l'écran, à 15 ou 20 cm.</li>
<li><b>Touchez le lien jaune</b> qui apparaît en bas de l'image. Il s'ouvre dans Safari.</li>
</ol>
<p>Si rien n'apparaît, ouvrez le Centre de contrôle (glissez depuis le coin en haut à droite) et touchez l'icône du scanner de code, si elle y est. Elle s'ajoute dans Réglages, Centre de contrôle.</p>

<h2>Sur Android</h2>
<ol class="pas">
<li><b>Ouvrez l'appareil photo</b> et visez le QR code.</li>
<li><b>Touchez le lien</b> ou la bulle qui s'affiche à l'écran.</li>
<li><b>Rien ne se passe ?</b> Essayez Google Lens : dans l'appli Google, touchez l'icône de l'appareil photo, puis visez le code.</li>
</ol>
<p>Sur un Samsung, la lecture des QR codes peut se désactiver dans les réglages de l'appareil photo : vérifiez que l'option « Scanner les codes QR » est bien activée.</p>

<h2>Le QR code ne se lit pas : les solutions</h2>
<ul>
<li><b>Nettoyez l'objectif</b> : une trace de doigt suffit à brouiller la lecture.</li>
<li><b>Changez de distance</b> : trop près, le téléphone ne fait pas la mise au point ; trop loin, le code est trop petit.</li>
<li><b>Ajoutez de la lumière</b> et évitez les reflets sur un écran ou une vitre.</li>
<li><b>Le code est sur une photo de votre téléphone ?</b> Ouvrez l'image et utilisez Google Lens (Android) ou appuyez longuement sur le code (iPhone récent).</li>
</ul>

<h2>Avant de toucher le lien : un réflexe de sécurité</h2>
<p>Un QR code cache une adresse : on ne la voit qu'après l'avoir scanné. Regardez toujours l'adresse affichée avant d'ouvrir. Méfiez-vous d'un QR code collé par-dessus un autre (horodateur, borne de recharge), ou d'une page qui demande tout de suite votre carte bancaire. Notre guide sur les <a href="{R}guides/arnaque-qr-code/">arnaques au QR code</a> détaille les pièges courants.</p>
<p>Les QR codes créés avec Hoplien affichent d'abord une page qui montre le site de destination : vous savez où vous allez avant d'y arriver.</p>
""" + CTA,
 "faq": [
  ("Faut-il une application pour scanner un QR code ?", "Non, sur un iPhone ou un Android récent, l'appareil photo suffit. Sur un téléphone plus ancien, l'appli Google (Google Lens) fait l'affaire."),
  ("Comment scanner un QR code reçu en photo ou en capture d'écran ?", "Ouvrez l'image puis utilisez Google Lens sur Android, ou faites un appui long sur le code sur un iPhone récent : le lien s'affiche."),
  ("Pourquoi mon téléphone ne lit pas le QR code ?", "Le plus souvent : objectif sale, mauvaise distance, manque de lumière ou reflet. Sur Samsung, vérifiez que la lecture des codes QR est activée dans l'appareil photo."),
  ("Scanner un QR code est-il dangereux ?", "Scanner ne fait rien en soi. Le risque vient de la page ouverte : vérifiez l'adresse et ne donnez jamais vos coordonnées bancaires sur une page arrivée par un QR code douteux."),
  ("Peut-on scanner un QR code avec un ordinateur ?", "Oui, avec une webcam et une appli de lecture, ou avec Google Lens dans Chrome si le code est dans une image. C'est expliqué dans notre guide pour lire un QR code sur PC."),
 ],
 "liees": ["creer-un-qr-code-gratuit", "arnaque-qr-code", "lire-un-qr-code-sur-pc"],
},
{
 "slug": "transformer-un-lien-en-qr-code",
 "date": "2026-12-04", "maj": "2026-12-04",
 "titre": "Transformer un lien en QR code gratuitement, en 10 secondes",
 "court": "Transformer un lien en QR code",
 "desc": "Comment créer un QR code à partir d'un lien, gratuitement et sans inscription : collez l'adresse, téléchargez l'image. Conseils pour qu'il se scanne bien.",
 "chapo": "Vous avez un lien (un site, un formulaire, une vidéo) et vous voulez qu'on puisse l'ouvrir en scannant ? Il suffit de transformer ce lien en QR code. C'est gratuit et ça prend dix secondes.",
 "corps": """
<h2>La méthode en 3 étapes</h2>
<ol class="pas">
<li><b>Copiez le lien</b> à partager, depuis la barre d'adresse de votre navigateur ou le bouton Partager d'une application.</li>
<li><b>Collez-le sur <a href="{R}">hoplien.fr</a></b> et touchez Raccourcir. Vous obtenez un lien court, par exemple hoplien.fr/ab3k9.</li>
<li><b>Touchez QR code</b>, puis Télécharger : l'image est prête à imprimer ou à envoyer.</li>
</ol>

<h2>Pourquoi passer par un lien court</h2>
<p>Un QR code contient l'adresse elle-même. Plus l'adresse est longue, plus le code est chargé de petits carrés, et plus il est difficile à lire, surtout imprimé petit. Avec un lien court, le QR code reste simple et se scanne du premier coup, même de loin.</p>
<p>Autre avantage : avec un compte gratuit, vous voyez combien de personnes ont scanné votre QR code, jour par jour.</p>

<h2>Bien utiliser votre QR code</h2>
<ul>
<li><b>Testez-le</b> avec deux téléphones différents avant d'imprimer.</li>
<li><b>Écrivez une phrase à côté</b> : « Scannez pour voir le menu », « Scannez pour réserver ». On scanne plus volontiers quand on sait ce qu'on va trouver.</li>
<li><b>Gardez du blanc autour</b> du code : une marge vide est nécessaire à la lecture.</li>
<li><b>Visez une taille minimale</b> d'environ 2 cm de côté pour un document tenu en main. Plus de détails dans notre guide sur la <a href="{R}guides/taille-minimale-qr-code/">taille minimale d'un QR code</a>.</li>
</ul>

<h2>Un QR code qui ne disparaît pas</h2>
<p>Certains générateurs gratuits créent des QR codes qui cessent de fonctionner après une période d'essai. Les liens et QR codes Hoplien n'ont pas de date d'expiration : votre affiche ou votre carte reste valable.</p>
""" + CTA,
 "faq": [
  ("Comment transformer un lien en QR code gratuitement ?", "Collez le lien sur hoplien.fr, touchez Raccourcir puis QR code, et téléchargez l'image. C'est gratuit, sans inscription."),
  ("Le QR code fonctionne-t-il pour toujours ?", "Les QR codes Hoplien n'ont pas de date d'expiration. Ils fonctionnent tant que la page de destination existe."),
  ("Puis-je savoir combien de personnes scannent mon QR code ?", "Oui, avec un compte Hoplien gratuit : chaque scan compte comme un clic sur votre lien, visible jour par jour."),
  ("Quel format d'image est fourni ?", "Une image PNG, prête à insérer dans un document, une affiche ou une présentation."),
  ("Peut-on faire un QR code pour n'importe quel lien ?", "Oui, pour tout lien web. Les liens vers des sites signalés comme dangereux sont refusés par Hoplien."),
 ],
 "liees": ["creer-un-qr-code-gratuit", "comment-scanner-un-qr-code", "taille-minimale-qr-code"],
},
{
 "slug": "qr-code-carte-de-visite",
 "date": "2026-12-07", "maj": "2026-12-07",
 "titre": "QR code sur une carte de visite : quoi mettre et comment le placer",
 "court": "QR code carte de visite",
 "desc": "Ajouter un QR code sur sa carte de visite : vers quel lien le faire pointer, quelle taille choisir, où le placer. Gratuit avec Hoplien.",
 "chapo": "Un QR code sur une carte de visite, c'est la garantie qu'on retrouve votre site, votre profil ou votre prise de rendez-vous sans recopier une adresse. Encore faut-il choisir le bon lien et la bonne taille.",
 "corps": """
<h2>Vers quoi faire pointer le QR code</h2>
<ul>
<li><b>Votre site ou votre page de présentation</b> : le plus courant.</li>
<li><b>Votre prise de rendez-vous</b> (Calendly, Doctolib, Planity) : idéal pour les métiers de service.</li>
<li><b>Votre profil LinkedIn ou votre portfolio</b> : pour le réseau professionnel.</li>
<li><b>Votre fiche Google</b> pour laisser un avis : voir notre guide <a href="{R}guides/qr-code-avis-google/">QR code avis Google</a>.</li>
</ul>
<p>Choisissez un seul lien, le plus utile pour la personne qui reçoit la carte.</p>

<h2>Créer le QR code</h2>
<ol class="pas">
<li><b>Collez votre lien</b> sur <a href="{R}">hoplien.fr</a> et touchez Raccourcir.</li>
<li><b>Avec un compte gratuit</b>, donnez-lui un nom lisible, par exemple hoplien.fr/marie-photographe : il pourra aussi être imprimé en clair sous le code.</li>
<li><b>Téléchargez le QR code</b> et envoyez-le à votre imprimeur ou ajoutez-le dans Canva.</li>
</ol>

<h2>Taille et emplacement</h2>
<ul>
<li><b>Au moins 2 cm de côté</b> : sur une carte de 85 x 55 mm, c'est la taille minimale confortable.</li>
<li><b>Au verso</b>, pour garder le recto lisible, avec une petite phrase : « Scannez pour prendre rendez-vous ».</li>
<li><b>Noir sur fond clair</b>, avec une marge blanche autour. Évitez les couleurs pâles et les fonds photo.</li>
<li><b>Testez une épreuve imprimée</b> avant de commander tout le lot.</li>
</ul>

<h2>Et si votre lien change ?</h2>
<p>Une carte de visite se garde des années. Si vous changez de site, un QR code qui pointe directement vers l'ancienne adresse devient inutile. En passant par un lien court Hoplien, vous gardez un lien stable ; la modification de la destination arrive bientôt dans Hoplien Pro.</p>
""" + CTA,
 "faq": [
  ("Quelle taille pour un QR code sur une carte de visite ?", "Au moins 2 cm de côté, avec une marge blanche autour. En dessous, certains téléphones ont du mal à le lire."),
  ("Faut-il mettre une vCard ou un lien ?", "Un lien est plus simple et plus léger : il mène à votre site ou votre profil, que vous pouvez mettre à jour. Une vCard enregistre vos coordonnées mais rend le QR code très chargé."),
  ("Peut-on mettre son logo dans le QR code ?", "Oui avec Hoplien Pro, qui place votre logo au centre du code. La version gratuite donne un QR code noir et blanc classique."),
  ("Le QR code d'une carte de visite expire-t-il ?", "Pas avec Hoplien : les liens et QR codes n'ont pas de date d'expiration."),
  ("Où placer le QR code sur la carte ?", "Le plus souvent au verso, avec une courte phrase qui dit ce qu'on trouve en le scannant."),
 ],
 "liees": ["transformer-un-lien-en-qr-code", "taille-minimale-qr-code", "qr-code-avis-google"],
},
{
 "slug": "arnaque-qr-code",
 "date": "2026-12-08", "maj": "2026-12-08",
 "titre": "Arnaque au QR code : comment la reconnaître et se protéger",
 "court": "Arnaque au QR code",
 "desc": "Faux QR codes sur les horodateurs, courriers et colis : comment fonctionne l'arnaque au QR code (quishing), les signes qui doivent alerter, et que faire si vous avez scanné.",
 "chapo": "Le QR code est pratique, et les escrocs l'ont bien compris : un faux code collé au bon endroit suffit à envoyer quelqu'un vers une fausse page de paiement. Voici comment repérer le piège.",
 "corps": """
<h2>Comment fonctionne l'arnaque</h2>
<p>On parle de « quishing », contraction de QR code et de phishing (hameçonnage). Le principe : un QR code mène vers un faux site qui imite un vrai (stationnement, banque, livraison, impôts) et vous demande de payer ou de vous connecter. Comme l'adresse n'est pas visible avant de scanner, on se méfie moins.</p>

<h2>Les pièges les plus courants</h2>
<ul>
<li><b>L'autocollant sur un horodateur ou une borne de recharge</b>, collé par-dessus le vrai code ou ajouté à côté.</li>
<li><b>Le faux avis de passage ou d'amende</b> dans la boîte aux lettres, avec un QR code « pour régulariser ».</li>
<li><b>L'e-mail avec un QR code</b> qui prétend venir de votre banque ou d'un service en ligne, pour « sécuriser votre compte ».</li>
<li><b>Le QR code sur une petite annonce</b> pour « recevoir le paiement ».</li>
</ul>

<h2>Les signes qui doivent alerter</h2>
<ul>
<li>Un autocollant qui recouvre un autre code, ou qui se décolle.</li>
<li>Une adresse qui ne correspond pas au service : nom bizarre, fautes, extension inhabituelle.</li>
<li>Une page qui demande tout de suite votre carte bancaire ou vos identifiants.</li>
<li>Un ton urgent : « dernier délai », « votre compte sera bloqué ».</li>
</ul>

<h2>Les bons réflexes</h2>
<ol class="pas">
<li><b>Lisez l'adresse</b> qui s'affiche après le scan, avant de l'ouvrir.</li>
<li><b>Passez par l'application officielle</b> ou tapez vous-même l'adresse du service pour payer.</li>
<li><b>Ne saisissez jamais</b> vos coordonnées bancaires sur une page arrivée par un QR code dont vous doutez.</li>
</ol>

<h2>Vous avez scanné et payé ?</h2>
<p>Faites opposition sur votre carte auprès de votre banque sans attendre, changez vos mots de passe si vous les avez saisis, puis signalez l'arnaque sur la plateforme officielle de signalement Pharos (internet-signalement.gouv.fr) ou auprès de la police ou de la gendarmerie.</p>

<h2>Ce que fait Hoplien contre ces pièges</h2>
<p>Chaque lien Hoplien est vérifié contre les sites dangereux connus, et chaque scan passe par une page qui affiche le site de destination avant la redirection. Un lien suspect peut être <a href="{R}signaler/">signalé</a> : après plusieurs signalements, il est bloqué.</p>
""" + CTA,
 "faq": [
  ("Qu'est-ce que le quishing ?", "C'est une arnaque par QR code : le code mène vers une fausse page qui imite un vrai service pour voler un paiement ou des identifiants."),
  ("Scanner un QR code peut-il pirater mon téléphone ?", "Scanner seul ne fait rien. Le danger vient de ce que vous faites ensuite sur la page : payer, vous connecter ou installer une application."),
  ("Comment vérifier un QR code avant de l'ouvrir ?", "Regardez l'adresse affichée par l'appareil photo avant de toucher le lien, et vérifiez qu'elle correspond bien au service attendu."),
  ("Que faire si j'ai donné ma carte bancaire ?", "Faites opposition immédiatement auprès de votre banque, puis signalez l'arnaque. Gardez une trace (photo du QR code, adresse du site)."),
  ("Un QR code Hoplien peut-il être une arnaque ?", "Hoplien refuse les sites dangereux connus et affiche la destination avant chaque redirection. Si un lien Hoplien vous semble suspect, signalez-le sur hoplien.fr/signaler."),
 ],
 "liees": ["comment-scanner-un-qr-code", "creer-un-qr-code-gratuit", "transformer-un-lien-en-qr-code"],
},
{
 "slug": "qr-code-faire-part-mariage",
 "date": "2026-12-09", "maj": "2026-12-09",
 "titre": "QR code sur un faire-part de mariage : RSVP, liste et photos",
 "court": "QR code faire-part mariage",
 "desc": "Mettre un QR code sur son faire-part de mariage pour la réponse des invités, la liste de mariage, le plan d'accès ou le partage des photos. Gratuit, sans expiration.",
 "chapo": "Sur un faire-part, un QR code évite d'imprimer une longue adresse : les invités scannent pour répondre, voir la liste ou trouver la salle. Voici quoi y mettre et comment le réussir.",
 "corps": """
<h2>Les usages les plus pratiques</h2>
<ul>
<li><b>La réponse des invités (RSVP)</b> : un formulaire Google Forms ou la page de votre site de mariage.</li>
<li><b>La liste de mariage</b> : la page de votre liste en ligne. Pour en créer une, <a href="https://malistedemariage.fr/?src=hoplien">Ma liste mariage</a> donne des idées par budget.</li>
<li><b>Le plan d'accès</b> : un lien Google Maps vers la salle ou l'église.</li>
<li><b>Le partage des photos</b> le jour J : un album partagé (Google Photos, iCloud) sur les tables.</li>
</ul>
<p>Un seul QR code par faire-part, c'est mieux : faites-le pointer vers votre site de mariage, qui rassemble tout.</p>

<h2>Créer le QR code</h2>
<ol class="pas">
<li><b>Copiez le lien</b> de votre formulaire, de votre liste ou de votre site.</li>
<li><b>Collez-le sur <a href="{R}">hoplien.fr</a></b>. Avec un compte gratuit, choisissez un nom lisible : hoplien.fr/julie-et-tom.</li>
<li><b>Téléchargez le QR code</b> et ajoutez-le à votre modèle de faire-part (Canva, imprimeur en ligne).</li>
</ol>

<h2>Pour un faire-part élégant</h2>
<ul>
<li><b>2 à 2,5 cm de côté</b>, au dos ou en bas du carton réponse.</li>
<li><b>Une couleur sombre sur fond clair</b> : un QR code doré pâle sur crème se lit mal.</li>
<li><b>Une phrase à côté</b> : « Scannez pour nous répondre avant le 15 mai ».</li>
<li><b>Écrivez aussi le lien court</b> sous le code, pour les invités qui préfèrent le taper.</li>
<li><b>Testez une épreuve imprimée</b> avec plusieurs téléphones, dont celui d'un proche plus âgé.</li>
</ul>
<p>Bonus : avec un compte Hoplien, vous voyez combien d'invités ont scanné, utile pour relancer les retardataires.</p>
""" + CTA,
 "faq": [
  ("Quel lien mettre dans le QR code d'un faire-part ?", "Le plus simple est un lien vers votre site de mariage ou votre formulaire de réponse. Un seul lien qui rassemble tout est plus clair qu'un code par sujet."),
  ("Quelle taille pour un QR code sur un faire-part ?", "Environ 2 à 2,5 cm de côté, avec une marge blanche autour, en couleur foncée sur fond clair."),
  ("Le QR code va-t-il expirer avant le mariage ?", "Non, les liens et QR codes Hoplien n'ont pas de date d'expiration."),
  ("Peut-on faire un QR code doré ?", "Un QR code doit garder un fort contraste. Un doré foncé sur fond blanc peut marcher ; testez toujours une épreuve imprimée."),
  ("Comment savoir si les invités ont scanné ?", "Avec un compte Hoplien gratuit, vous voyez le nombre de clics sur votre lien, jour par jour."),
 ],
 "liees": ["transformer-un-lien-en-qr-code", "taille-minimale-qr-code", "creer-un-qr-code-gratuit"],
},
{
 "slug": "taille-minimale-qr-code",
 "date": "2026-12-10", "maj": "2026-12-10",
 "titre": "Taille minimale d'un QR code : la règle simple selon la distance",
 "court": "Taille minimale d'un QR code",
 "desc": "Quelle taille pour un QR code imprimé ? La règle selon la distance de lecture, les tailles conseillées (carte, flyer, affiche, vitrine) et les erreurs qui empêchent de scanner.",
 "chapo": "Un QR code trop petit, et personne n'arrive à le scanner. Trop gros, il mange votre mise en page. Voici la règle simple pour choisir la bonne taille, selon l'endroit où il sera lu.",
 "corps": """
<h2>La règle des 10</h2>
<p>Une règle pratique : <b>le côté du QR code doit faire au moins un dixième de la distance de lecture</b>. Lu à 30 cm (une carte en main), il faut environ 3 cm ; lu à 2 mètres (une affiche au mur), environ 20 cm. En dessous de 2 cm, même de près, beaucoup de téléphones peinent.</p>

<h2>Les tailles conseillées</h2>
<ul>
<li><b>Carte de visite, étiquette</b> : 2 à 2,5 cm.</li>
<li><b>Flyer, menu, faire-part</b> : 3 à 4 cm.</li>
<li><b>Affiche A4 ou A3 sur un mur</b> : 8 à 12 cm.</li>
<li><b>Vitrine, kakémono, lu de loin</b> : 20 cm et plus.</li>
</ul>

<h2>La longueur du lien compte aussi</h2>
<p>Plus le lien est long, plus le QR code contient de petits carrés, et plus ces carrés sont minuscules à taille égale. Un lien court produit un code simple, lisible même imprimé petit. C'est l'intérêt de passer par un lien court : collez votre adresse sur <a href="{R}">hoplien.fr</a>, puis téléchargez le QR code.</p>

<h2>Les erreurs qui empêchent la lecture</h2>
<ul>
<li><b>Pas de marge blanche</b> autour du code : il faut un cadre vide d'au moins quelques millimètres.</li>
<li><b>Contraste trop faible</b> : gris clair, pastel, code clair sur fond foncé selon les téléphones.</li>
<li><b>Code déformé</b> : étiré, coupé par un pli ou posé sur une surface courbe.</li>
<li><b>Papier brillant</b> sous une lumière forte : les reflets gênent la lecture.</li>
<li><b>Image basse définition</b> agrandie : utilisez l'image d'origine, pas une capture d'écran.</li>
</ul>
<p>Le dernier réflexe : imprimez une épreuve et scannez-la avec deux téléphones différents, à la distance réelle.</p>
""" + CTA,
 "faq": [
  ("Quelle est la taille minimale d'un QR code ?", "Environ 2 cm de côté pour un document lu de près. Pour une lecture plus lointaine, comptez un dixième de la distance."),
  ("Quelle taille pour un QR code sur une affiche ?", "Pour une affiche lue à 1 ou 2 mètres, 10 à 20 cm de côté."),
  ("Pourquoi un lien court donne un QR code plus lisible ?", "Le QR code contient l'adresse. Une adresse courte demande moins de carrés, qui peuvent donc être plus gros à taille égale."),
  ("Faut-il une marge autour du QR code ?", "Oui, un cadre vide clair autour du code est nécessaire pour que le téléphone le repère."),
  ("Peut-on imprimer un QR code en couleur ?", "Oui, si la couleur est foncée sur un fond clair et bien contrastée. Testez toujours avant d'imprimer en série."),
 ],
 "liees": ["transformer-un-lien-en-qr-code", "qr-code-carte-de-visite", "creer-un-qr-code-gratuit"],
},
{
 "slug": "qr-code-dynamique-gratuit",
 "date": "2026-12-11", "maj": "2026-12-11",
 "titre": "QR code dynamique ou statique : la différence, et les pièges du gratuit",
 "court": "QR code dynamique",
 "desc": "QR code statique ou dynamique : ce qui change, quand l'un ou l'autre est utile, et pourquoi certains QR codes « gratuits » cessent de marcher après l'essai.",
 "chapo": "On vous propose un « QR code dynamique » et vous ne savez pas si vous en avez besoin ? La différence est simple, et elle évite une mauvaise surprise : des QR codes imprimés qui cessent de fonctionner.",
 "corps": """
<h2>Statique : l'adresse est dans le code</h2>
<p>Un QR code statique contient directement l'adresse de destination. Il marche sans intermédiaire, pour toujours, mais on ne peut pas changer sa destination une fois imprimé. Pour un lien qui ne bougera pas, c'est parfait.</p>

<h2>Dynamique : le code passe par un lien court</h2>
<p>Un QR code dynamique contient un lien court, qui redirige ensuite vers la vraie destination. Avantages : le code reste simple, on peut compter les scans, et selon le service, changer la destination sans réimprimer.</p>

<h2>Le piège de certains générateurs « gratuits »</h2>
<p>Certains sites créent gratuitement un QR code dynamique, puis le désactivent après une période d'essai si vous ne prenez pas d'abonnement. Résultat : des menus, des cartes ou des affiches déjà imprimés qui ne mènent plus nulle part. Avant d'imprimer, vérifiez les conditions du service : durée, nombre de scans, abonnement.</p>

<h2>Avec Hoplien</h2>
<ul>
<li><b>Gratuit, sans date d'expiration</b> : votre QR code passe par un lien court hoplien.fr qui reste actif.</li>
<li><b>Les scans comptés</b> avec un compte gratuit, jour par jour.</li>
<li><b>Changer la destination</b> d'un lien déjà imprimé arrive bientôt dans Hoplien Pro.</li>
</ul>

<h2>Lequel choisir ?</h2>
<ul>
<li><b>Wifi, contact, lien définitif</b> : statique. Pour le wifi, voir notre <a href="{R}guides/qr-code-wifi/">générateur de QR code wifi</a>.</li>
<li><b>Menu, affiche, carte, campagne</b> : un code qui passe par un lien court, pour compter les scans et garder un code simple.</li>
</ul>
""" + CTA,
 "faq": [
  ("Quelle est la différence entre QR code statique et dynamique ?", "Le statique contient l'adresse finale ; le dynamique contient un lien court qui redirige, ce qui permet de compter les scans et parfois de changer la destination."),
  ("Un QR code dynamique gratuit peut-il expirer ?", "Chez certains services, oui, après une période d'essai. Les QR codes Hoplien n'ont pas de date d'expiration."),
  ("Peut-on modifier un QR code déjà imprimé ?", "Seulement s'il passe par un lien court dont on peut changer la destination. Cette fonction arrive bientôt dans Hoplien Pro."),
  ("Un QR code statique expire-t-il ?", "Non, il fonctionne tant que la page de destination existe."),
  ("Comment compter les scans d'un QR code ?", "Faites-le pointer vers un lien court Hoplien et créez un compte gratuit : chaque scan est compté."),
 ],
 "liees": ["transformer-un-lien-en-qr-code", "creer-un-qr-code-gratuit", "qr-code-menu-restaurant"],
},
{
 "slug": "qr-code-avec-logo",
 "date": "2026-12-14", "maj": "2026-12-14",
 "titre": "QR code avec logo : comment le faire sans qu'il devienne illisible",
 "court": "QR code avec logo",
 "desc": "Mettre son logo au centre d'un QR code : pourquoi ça marche, la taille maximale du logo, les couleurs à éviter et comment le tester avant d'imprimer.",
 "chapo": "Un QR code avec votre logo au milieu est plus reconnaissable et inspire davantage confiance. Bien fait, il se scanne aussi bien qu'un code classique. Voici les règles à respecter.",
 "corps": """
<h2>Pourquoi on peut cacher une partie du code</h2>
<p>Un QR code contient une correction d'erreurs : une partie des informations est répétée pour qu'il reste lisible même abîmé ou sali. C'est ce qui permet de poser un logo au centre sans casser la lecture, à condition de ne pas en cacher trop.</p>

<h2>Les règles pour un logo lisible</h2>
<ul>
<li><b>Un logo petit</b> : il ne doit pas couvrir plus d'environ un cinquième de la largeur du code.</li>
<li><b>Au centre</b>, jamais sur les trois grands carrés des coins, qui servent de repères au téléphone.</li>
<li><b>Un fond blanc autour du logo</b>, pour le détacher des carrés du code.</li>
<li><b>Un code foncé sur fond clair</b> : gardez un bon contraste.</li>
<li><b>Un lien court</b> : moins le code est chargé, mieux il supporte le logo.</li>
</ul>

<h2>Le faire avec Hoplien</h2>
<ol class="pas">
<li><b>Raccourcissez votre lien</b> sur <a href="{R}">hoplien.fr</a>.</li>
<li><b>Avec Hoplien Pro</b>, ajoutez votre logo : il est placé au centre du QR code, avec un fond blanc.</li>
<li><b>Téléchargez l'image</b> et testez-la avant d'imprimer.</li>
</ol>
<p>La version gratuite donne un QR code noir et blanc classique, sans logo, déjà parfaitement utilisable.</p>

<h2>Tester avant d'imprimer</h2>
<p>Scannez le code à l'écran puis sur une épreuve imprimée, avec au moins deux téléphones différents, dont un plus ancien. S'il hésite, réduisez le logo.</p>
""" + CTA,
 "faq": [
  ("Peut-on mettre un logo dans un QR code ?", "Oui, au centre, s'il reste petit : la correction d'erreurs du QR code compense la partie cachée."),
  ("Quelle taille maximale pour le logo ?", "Environ un cinquième de la largeur du code, avec un fond blanc autour."),
  ("Le QR code avec logo est-il gratuit sur Hoplien ?", "Le logo au centre fait partie de Hoplien Pro. Le QR code classique est gratuit."),
  ("Un logo peut-il empêcher la lecture ?", "Oui s'il est trop grand, posé sur un coin, ou si le contraste est faible. Testez toujours avant d'imprimer."),
  ("Peut-on changer la couleur du QR code ?", "Gardez une couleur foncée sur fond clair. Les couleurs pâles ou un code clair sur fond foncé passent mal sur certains téléphones."),
 ],
 "liees": ["taille-minimale-qr-code", "qr-code-carte-de-visite", "creer-un-qr-code-gratuit"],
},
{
 "slug": "qr-code-pdf",
 "date": "2026-12-15", "maj": "2026-12-15",
 "titre": "Créer un QR code pour un PDF : la méthode gratuite et sans abonnement",
 "court": "QR code pour un PDF",
 "desc": "Faire un QR code qui ouvre un PDF (menu, brochure, fiche, programme) : où héberger le fichier, comment obtenir le lien, et créer le QR code gratuitement.",
 "chapo": "Un menu, une brochure, un programme ou une fiche produit en PDF, et vous voulez qu'on l'ouvre en scannant ? Un QR code ne contient pas le fichier, mais un lien vers lui. Voici comment faire, en trois étapes.",
 "corps": """
<h2>Étape 1 : mettre le PDF en ligne</h2>
<p>Le fichier doit être accessible par un lien. Les solutions gratuites les plus simples :</p>
<ul>
<li><b>Google Drive</b> : déposez le PDF, puis Partager, « Tous les utilisateurs disposant du lien », et copiez le lien.</li>
<li><b>Dropbox ou OneDrive</b> : même principe, créez un lien de partage en lecture.</li>
<li><b>Votre site</b>, si vous en avez un : envoyez le fichier dans la bibliothèque de médias et copiez son adresse.</li>
</ul>
<p>Votre PDF est trop lourd pour s'ouvrir vite sur un téléphone ? Réduisez-le d'abord avec l'outil gratuit <a href="https://pdfdemarches.fr/compresser-pdf-2-mo/?src=hoplien">compresser un PDF</a> de PDF Démarches.</p>

<h2>Étape 2 : raccourcir le lien</h2>
<p>Les liens de partage Google Drive ou Dropbox sont longs. Collez-le sur <a href="{R}">hoplien.fr</a> : vous obtenez un lien court, et donc un QR code plus simple et plus lisible.</p>

<h2>Étape 3 : télécharger le QR code</h2>
<p>Touchez QR code puis Télécharger. Ajoutez l'image sur votre affiche, votre table ou votre document, avec une phrase : « Scannez pour voir le programme ».</p>

<h2>Mettre à jour le PDF sans changer le QR code</h2>
<ul>
<li><b>Sur Google Drive</b>, utilisez « Gérer les versions » pour remplacer le fichier : le lien de partage reste le même.</li>
<li><b>Sur votre site</b>, remplacez le fichier en gardant exactement le même nom.</li>
</ul>
<p>Ainsi, le QR code déjà imprimé mène toujours vers la dernière version.</p>
""" + CTA,
 "faq": [
  ("Peut-on mettre un PDF directement dans un QR code ?", "Non, un QR code contient un lien. Il faut mettre le PDF en ligne (Google Drive, Dropbox, votre site) puis créer le QR code de ce lien."),
  ("Le QR code d'un PDF est-il gratuit ?", "Oui avec Hoplien : raccourcissez le lien du PDF et téléchargez le QR code, sans abonnement ni date d'expiration."),
  ("Comment mettre à jour le PDF sans refaire le QR code ?", "Remplacez le fichier en gardant le même lien : « Gérer les versions » sur Google Drive, ou même nom de fichier sur votre site."),
  ("Pourquoi mon PDF s'ouvre lentement après le scan ?", "Il est sans doute trop lourd. Compressez-le avant de le mettre en ligne."),
  ("Qui peut voir le PDF ?", "Toute personne qui a le lien ou scanne le QR code. N'y mettez pas de document confidentiel."),
 ],
 "liees": ["transformer-un-lien-en-qr-code", "qr-code-menu-restaurant", "creer-un-qr-code-gratuit"],
},
{
 "slug": "lire-un-qr-code-sur-pc",
 "date": "2026-12-16", "maj": "2026-12-16",
 "titre": "Lire un QR code sur PC : les méthodes gratuites, avec ou sans webcam",
 "court": "Lire un QR code sur PC",
 "desc": "Lire un QR code sur un ordinateur Windows ou Mac : avec la webcam, depuis une image ou une capture d'écran, et l'astuce du téléphone. Méthodes gratuites.",
 "chapo": "Un QR code dans un e-mail, un PDF ou sur une page web, et vous êtes sur ordinateur ? Pas besoin de sortir le téléphone à chaque fois : voici comment le lire directement sur PC ou sur Mac.",
 "corps": """
<h2>Le QR code est dans une image ou à l'écran</h2>
<ol class="pas">
<li><b>Dans Google Chrome</b>, faites un clic droit sur l'image du QR code, puis « Rechercher avec Google Lens » (ou « Rechercher l'image avec Google »).</li>
<li><b>Lens analyse l'image</b> et affiche le lien contenu dans le code.</li>
<li><b>Vérifiez l'adresse</b> avant de cliquer.</li>
</ol>
<p>Le QR code est dans un PDF ou un e-mail sans clic droit possible ? Faites une capture d'écran de la zone, puis ouvrez la capture dans Chrome ou envoyez-la à Google Lens.</p>

<h2>Avec la webcam (Windows)</h2>
<p>Sur Windows 11, l'application Caméra sait lire les codes : ouvrez-la, choisissez le mode code-barres si votre version le propose, et présentez le QR code devant la webcam. Le lien s'affiche à l'écran. Sinon, des applications gratuites de lecture de QR code existent dans le Microsoft Store.</p>

<h2>Sur Mac</h2>
<p>Le plus simple est souvent de passer par Chrome et Google Lens, comme ci-dessus, pour un code affiché à l'écran. Pour un code imprimé, l'iPhone reste le moyen le plus rapide : visez-le avec l'appareil photo, et si vos appareils sont liés, envoyez le lien vers le Mac.</p>

<h2>L'astuce inverse : envoyer un lien du PC au téléphone</h2>
<p>Vous lisez une page sur l'ordinateur et voulez la continuer sur le téléphone ? Raccourcissez son adresse sur <a href="{R}">hoplien.fr</a> et affichez le QR code : un scan avec le téléphone suffit pour l'ouvrir.</p>

<h2>Prudence</h2>
<p>Un QR code reçu par e-mail est un piège classique d'hameçonnage. Lisez toujours l'adresse avant d'ouvrir. Plus de détails dans notre guide sur les <a href="{R}guides/arnaque-qr-code/">arnaques au QR code</a>.</p>
""" + CTA,
 "faq": [
  ("Comment lire un QR code sur un ordinateur sans webcam ?", "Faites une capture d'écran ou un clic droit sur l'image dans Chrome, puis « Rechercher avec Google Lens » : le lien s'affiche."),
  ("Windows sait-il lire les QR codes ?", "Sur Windows 11, l'application Caméra peut lire les codes avec la webcam selon la version. Sinon, une application gratuite du Microsoft Store fait l'affaire."),
  ("Comment lire un QR code sur Mac ?", "Pour un code à l'écran, utilisez Google Lens dans Chrome. Pour un code imprimé, l'iPhone est le plus rapide."),
  ("Peut-on lire un QR code dans un PDF ?", "Oui : faites une capture d'écran du code et analysez-la avec Google Lens."),
  ("Comment envoyer un lien de mon PC vers mon téléphone ?", "Raccourcissez-le sur hoplien.fr et scannez le QR code affiché avec votre téléphone."),
 ],
 "liees": ["comment-scanner-un-qr-code", "arnaque-qr-code", "transformer-un-lien-en-qr-code"],
},
]
for _g in QR:
    _g["qr"] = True
