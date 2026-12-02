# Lot B : YouTube, lien en bio, SMS, suivi des clics
R = {}

R["raccourcir-un-lien-youtube"] = dict(
titre="Raccourcir un lien YouTube : vidéo, chaîne et minute précise",
desc="Comment raccourcir un lien YouTube : lien youtu.be, partage à la seconde près, lien de chaîne, QR code et suivi des clics. Méthodes gratuites, pas à pas.",
chapo="Un lien YouTube copié depuis le navigateur traîne souvent des paramètres inutiles, ou renvoie au début d'une vidéo de 40 minutes. Voici comment partager un lien court, propre, et qui démarre au bon moment.",
corps="""
<h2>Les différents liens YouTube</h2>
<p>YouTube utilise plusieurs formats d'adresse, et tous ne se valent pas pour un partage :</p>
<table class="tab">
<thead><tr><th>Format</th><th>Exemple</th><th>Usage</th></tr></thead>
<tbody>
<tr><td>Lien complet</td><td>youtube.com/watch?v=dQw4w9WgXcQ</td><td>Barre d'adresse du navigateur</td></tr>
<tr><td>Lien court officiel</td><td>youtu.be/dQw4w9WgXcQ</td><td>Bouton Partager</td></tr>
<tr><td>Short</td><td>youtube.com/shorts/dQw4w9WgXcQ</td><td>Vidéos verticales</td></tr>
<tr><td>Chaîne</td><td>youtube.com/@nomdelachaine</td><td>Page d'une chaîne</td></tr>
<tr><td>Playlist</td><td>youtube.com/playlist?list=PL...</td><td>Liste de vidéos</td></tr>
</tbody>
</table>
<p>Le code de 11 caractères après <b>v=</b> (ou après youtu.be/) identifie la vidéo. Tout le reste (&amp;list=, &amp;index=, &amp;si=, &amp;pp=) est facultatif pour une vidéo seule.</p>

<h2>Méthode 1 : le bouton Partager de YouTube</h2>
<ol class="pas">
<li>Sous la vidéo, cliquez ou touchez <b>Partager</b>.</li>
<li>Copiez le lien proposé, du type youtu.be/dQw4w9WgXcQ?si=xxxx.</li>
<li>Supprimez la partie <b>?si=...</b> à la fin si vous voulez un lien encore plus court : elle sert seulement à YouTube pour savoir qui a partagé.</li>
</ol>
<p>Le résultat, youtu.be suivi du code, fait 28 caractères. C'est bien, mais le lien ne dit rien de la vidéo, et vous ne savez pas combien de personnes l'ont ouvert.</p>

<h2>Méthode 2 : partager à la minute près</h2>
<p>Pour envoyer quelqu'un directement au bon passage d'une longue vidéo :</p>
<ol class="pas">
<li>Mettez la vidéo en pause au moment voulu.</li>
<li>Cliquez sur <b>Partager</b>, puis cochez <b>Commencer à</b> : le temps se remplit tout seul.</li>
<li>Le lien devient youtu.be/dQw4w9WgXcQ?t=95, où 95 est le nombre de secondes.</li>
</ol>
<p class="astuce"><b>À la main :</b> ajoutez ?t=95 à la fin d'un lien youtu.be, ou &amp;t=95 à la fin d'un lien youtube.com/watch?v=... Vous pouvez aussi écrire t=1m35s.</p>

<h2>Méthode 3 : un lien court et parlant avec Hoplien</h2>
<p>Pour une vidéo que vous partagez souvent (un tuto, une présentation de votre activité, une bande-annonce), un lien avec un nom clair se retient et se dicte facilement.</p>
<ol class="pas">
<li>Copiez le lien de la vidéo, avec le moment de départ si besoin.</li>
<li>Collez-le sur <a href="{R}">la page d'accueil de Hoplien</a> et cliquez sur Raccourcir.</li>
<li>Avec un <a href="{R}compte/">compte gratuit</a>, nommez-le : hoplien.fr/tuto-montage, hoplien.fr/demo-atelier.</li>
<li>Créez le <a href="{R}guides/creer-un-qr-code-gratuit/">QR code</a> en un clic pour une affiche, un flyer ou une diapositive.</li>
</ol>
<p>Le paramètre de temps est conservé : la vidéo démarre au bon moment. Et vous voyez combien de personnes ont cliqué, jour par jour (voir <a href="{R}guides/suivre-les-clics-d-un-lien/">comment suivre les clics d'un lien</a>).</p>

<h2>Partager votre chaîne YouTube</h2>
<p>Le lien de votre chaîne, youtube.com/@votrenom, est déjà lisible. Un lien court reste utile pour :</p>
<ul>
<li><b>Le papier</b> : carte de visite, affiche, packaging, où un QR code est plus simple à scanner qu'une adresse à taper.</li>
<li><b>Mesurer d'où viennent les visites</b> : un lien par support (hoplien.fr/yt-flyer, hoplien.fr/yt-salon) vous dit lequel amène du monde.</li>
<li><b>Vos autres réseaux</b> : voir le guide du <a href="{R}guides/lien-en-bio-instagram-tiktok/">lien en bio Instagram et TikTok</a>.</li>
</ul>

<h2>Liens dans les descriptions YouTube : ce qu'il faut savoir</h2>
<ul>
<li><b>Vidéos classiques</b> : les liens dans la description sont cliquables. Mettez le plus important dans les deux premières lignes, visibles sans ouvrir la description.</li>
<li><b>Shorts</b> : YouTube ne rend plus les liens cliquables dans les descriptions et commentaires des Shorts. Indiquez « lien dans la bio de la chaîne » et placez le lien dans les liens de votre chaîne.</li>
<li><b>Un lien court par vidéo</b> : vous saurez quelles vidéos amènent vraiment des visites sur votre site.</li>
</ul>

<h2>Les erreurs à éviter</h2>
<ul>
<li><b>Partager un lien de playlist</b> par erreur (&amp;list=...) : la personne enchaîne sur d'autres vidéos que celle voulue.</li>
<li><b>Partager une vidéo privée</b> : elle ne s'ouvrira pas. Passez-la en « Non répertoriée » pour la partager sans qu'elle apparaisse sur votre chaîne.</li>
<li><b>Raccourcir un lien déjà raccourci</b> : collez le lien YouTube d'origine. Hoplien refuse les liens déjà raccourcis, car c'est une technique d'arnaque courante.</li>
</ul>
""",
faq=[
("Comment avoir le lien court d'une vidéo YouTube ?", "Cliquez sur Partager sous la vidéo : YouTube donne un lien youtu.be. Pour un lien avec un nom parlant et le suivi des clics, collez-le sur hoplien.fr."),
("Comment partager une vidéo YouTube à un moment précis ?", "Mettez la vidéo en pause, cliquez sur Partager et cochez Commencer à. Vous pouvez aussi ajouter ?t= suivi du nombre de secondes à la fin d'un lien youtu.be."),
("Le moment de départ est-il conservé avec Hoplien ?", "Oui. Hoplien garde l'adresse complète, paramètres compris : la vidéo démarre au moment indiqué."),
("À quoi sert ?si= dans un lien YouTube ?", "C'est un identifiant de partage ajouté par YouTube. Vous pouvez le supprimer sans que le lien cesse de fonctionner."),
("Les liens sont-ils cliquables dans les Shorts ?", "Non, YouTube ne les rend plus cliquables dans les descriptions et commentaires des Shorts. Placez votre lien dans les liens de votre chaîne et indiquez-le dans la vidéo."),
("Comment savoir combien de personnes ont cliqué sur mon lien YouTube ?", "Raccourcissez-le avec un compte Hoplien gratuit : les clics s'affichent jour par jour dans Mon compte."),
],
liees=["lien-en-bio-instagram-tiktok", "creer-un-qr-code-gratuit", "suivre-les-clics-d-un-lien"],
)

R["lien-en-bio-instagram-tiktok"] = dict(
titre="Lien en bio Instagram et TikTok : le guide complet",
desc="Comment ajouter un lien en bio sur Instagram et TikTok, pourquoi utiliser un lien court, et comment savoir quel réseau vous amène vraiment des visiteurs.",
chapo="Sur Instagram et TikTok, la bio est presque le seul endroit où un lien est cliquable. Voici comment l'ajouter, le rendre lisible, et mesurer ce qu'il vous rapporte vraiment.",
corps="""
<h2>Pourquoi tout passe par la bio</h2>
<p>Instagram ne rend pas les liens cliquables dans les légendes des publications, et TikTok non plus dans les descriptions de vidéos. La bio est donc le passage obligé : c'est là que vos abonnés vont quand vous dites « lien en bio ».</p>
<p>Un bon lien en bio doit être :</p>
<ul>
<li><b>Lisible</b> : hoplien.fr/atelier-noel inspire plus confiance qu'une adresse de 120 caractères coupée par l'application.</li>
<li><b>Prononçable</b> : en vidéo, vous pouvez le dire à voix haute, les gens le retiennent.</li>
<li><b>Mesurable</b> : Instagram et TikTok donnent peu d'informations sur les clics de la bio, surtout pour les comptes personnels.</li>
<li><b>Facile à changer</b> : nouvelle collection, nouvel événement, vous mettez un nouveau lien.</li>
</ul>

<h2>Ajouter un lien en bio sur Instagram</h2>
<ol class="pas">
<li>Créez votre lien court sur <a href="{R}">Hoplien</a>, avec un <a href="{R}guides/nom-personnalise-pour-un-lien/">nom parlant</a> si vous êtes connecté.</li>
<li>Sur Instagram, ouvrez votre profil puis touchez <b>Modifier le profil</b>.</li>
<li>Touchez <b>Liens</b>, puis <b>Ajouter un lien externe</b>.</li>
<li>Collez votre lien, donnez-lui un titre (« Boutique », « Réserver »), et enregistrez.</li>
</ol>
<p class="astuce"><b>Plusieurs liens :</b> Instagram accepte jusqu'à 5 liens en bio, mais n'en affiche qu'un en clair sous votre nom, les autres derrière un « et X autres ». Mettez en premier celui qui compte le plus.</p>

<h2>Ajouter un lien en bio sur TikTok</h2>
<ol class="pas">
<li>Ouvrez votre profil puis <b>Modifier le profil</b>.</li>
<li>Cherchez le champ <b>Site web</b> et collez votre lien court.</li>
<li>Enregistrez : le lien apparaît sous votre bio.</li>
</ol>
<p>Si le champ Site web n'apparaît pas, TikTok ne l'a pas encore ouvert à votre compte : selon le type de compte et le nombre d'abonnés, le lien en bio n'est pas toujours disponible. Un compte professionnel y a généralement accès plus tôt qu'un compte personnel.</p>

<h2>Un lien par réseau pour savoir ce qui marche</h2>
<p>C'est l'astuce la plus utile de ce guide. Créez un lien différent pour chaque endroit, même s'ils mènent tous à la même page :</p>
<table class="tab">
<thead><tr><th>Endroit</th><th>Exemple de lien</th></tr></thead>
<tbody>
<tr><td>Bio Instagram</td><td>hoplien.fr/boutique-insta</td></tr>
<tr><td>Bio TikTok</td><td>hoplien.fr/boutique-tiktok</td></tr>
<tr><td>Story du jour</td><td>hoplien.fr/promo-samedi</td></tr>
<tr><td>Description YouTube</td><td>hoplien.fr/boutique-yt</td></tr>
<tr><td>Message WhatsApp</td><td>hoplien.fr/boutique-wa</td></tr>
</tbody>
</table>
<p>Au bout d'une semaine, votre <a href="{R}compte/">compte Hoplien</a> vous dit quel réseau amène vraiment du monde. C'est souvent une surprise. Le guide pour <a href="{R}guides/suivre-les-clics-d-un-lien/">suivre les clics d'un lien</a> explique comment lire les chiffres.</p>

<h2>Lien unique ou page de liens ?</h2>
<p>Beaucoup de créateurs utilisent une page qui regroupe tous leurs liens. C'est pratique si vous avez vraiment beaucoup de choses à montrer. Mais chaque étape en plus fait perdre des visiteurs : un clic pour la page, un autre pour le bon lien.</p>
<table class="tab">
<thead><tr><th>Votre situation</th><th>Le plus efficace</th></tr></thead>
<tbody>
<tr><td>Une offre ou un message principal</td><td>Un lien direct vers la page</td></tr>
<tr><td>Une promo ou un événement du moment</td><td>Un lien direct, changé à chaque campagne</td></tr>
<tr><td>Beaucoup de contenus différents</td><td>Une page de liens, avec un lien court vers elle</td></tr>
</tbody>
</table>

<h2>Les erreurs à éviter</h2>
<ul>
<li><b>Écrire le lien dans la légende</b> : il ne sera pas cliquable. Écrivez « lien en bio » et mettez-le dans la bio.</li>
<li><b>Changer de lien sans prévenir</b> : si vous avez annoncé hoplien.fr/concours dans une vidéo, gardez ce lien actif jusqu'à la fin du concours.</li>
<li><b>Empiler les redirections</b> : ne raccourcissez pas un lien déjà raccourci ailleurs. Hoplien le refuse, car c'est une technique courante des arnaques.</li>
<li><b>Un lien qui fait peur</b> : un lien court bizarre fait hésiter. Avec Hoplien, vos abonnés voient où ils vont pendant 10 secondes, sans pub, avant d'arriver.</li>
</ul>
<p>Vous partagez aussi des vidéos ? Lisez <a href="{R}guides/raccourcir-un-lien-youtube/">comment raccourcir un lien YouTube</a>.</p>
""",
faq=[
("Comment mettre un lien cliquable sur Instagram ?", "Seule la bio accepte des liens cliquables (ainsi que les stories avec l'autocollant Lien). Allez dans Modifier le profil, puis Liens, puis Ajouter un lien externe."),
("Pourquoi je ne peux pas mettre de lien dans ma bio TikTok ?", "Le champ Site web n'est pas ouvert à tous les comptes : il dépend du type de compte et du nombre d'abonnés. Un compte professionnel y a généralement accès plus tôt."),
("Combien de liens peut-on mettre en bio Instagram ?", "Jusqu'à 5, mais un seul est affiché en clair sous votre nom. Mettez le plus important en premier."),
("Comment savoir combien de personnes cliquent sur mon lien en bio ?", "Utilisez un lien Hoplien créé avec un compte gratuit : les clics s'affichent jour par jour. Avec un lien différent par réseau, vous comparez Instagram, TikTok et les autres."),
("Faut-il une page de liens type Linktree ?", "Pas forcément. Si vous avez une offre principale, un lien direct convertit mieux. Une page de liens devient utile quand vous avez beaucoup de contenus à proposer."),
("Le lien Hoplien est-il gratuit pour une bio ?", "Oui, sans limite mensuelle pour un usage normal, avec un nom personnalisé si vous créez un compte gratuit."),
],
liees=["suivre-les-clics-d-un-lien", "nom-personnalise-pour-un-lien", "raccourcir-un-lien-youtube"],
)

R["raccourcir-un-lien-pour-un-sms"] = dict(
titre="Raccourcir un lien pour un SMS sans faire peur",
desc="Pourquoi raccourcir un lien dans un SMS, combien de caractères il prend, et comment envoyer un lien qui ne ressemble pas à une arnaque. Conseils et modèles.",
chapo="Un lien long coupe votre SMS en plusieurs messages et ressemble à du spam. Un lien court mal choisi ressemble à une arnaque. Voici comment trouver le bon équilibre, avec des modèles prêts à envoyer.",
corps="""
<h2>Pourquoi un lien court dans un SMS</h2>
<p>Un SMS classique tient en <b>160 caractères</b>. Au-delà, le message est découpé en plusieurs morceaux, recollés à l'arrivée mais facturés et comptés séparément par les plateformes d'envoi groupé. Et certains caractères (emojis, certaines lettres accentuées) font passer la limite à <b>70 caractères</b> par SMS.</p>
<p>Un lien de site marchand ou de formulaire peut faire 100 à 200 caractères à lui seul. Résultat : un message coupé, un lien sur trois lignes, et souvent un lien qui ne fonctionne plus parce qu'il a été tronqué.</p>
<table class="tab">
<thead><tr><th>Lien</th><th>Longueur</th><th>Place restante dans un SMS</th></tr></thead>
<tbody>
<tr><td>Lien de formulaire en ligne complet</td><td>Environ 110 caractères</td><td>50 caractères</td></tr>
<tr><td>Lien de produit avec suivi</td><td>Environ 180 caractères</td><td>Aucune, message coupé</td></tr>
<tr><td>hoplien.fr/rdv-cabinet</td><td>22 caractères</td><td>138 caractères</td></tr>
</tbody>
</table>

<h2>Le problème : les liens courts font peur</h2>
<p>Les arnaques par SMS (faux colis, fausse amende, faux remboursement) utilisent massivement des liens courts. Beaucoup de gens ont appris à ne plus cliquer, et c'est une bonne chose. Votre lien doit donc rassurer autant qu'il raccourcit.</p>
<p>Les signes qui font penser à une arnaque, et que votre message doit éviter :</p>
<ul>
<li>pas de nom d'expéditeur identifiable ;</li>
<li>un ton urgent ou menaçant ;</li>
<li>un lien fait de lettres au hasard (x7k2q9) ;</li>
<li>une demande de paiement ou de connexion.</li>
</ul>
<p>Pour comprendre ce que voient vos destinataires, lisez notre guide pour <a href="{R}guides/verifier-un-lien-raccourci/">vérifier un lien raccourci</a>.</p>

<h2>Envoyer un lien qui rassure, en 4 points</h2>
<ol class="pas">
<li><b>Présentez-vous dès le début</b> : « Cabinet Dupont : », « Boulangerie Martin : ».</li>
<li><b>Dites ce que contient le lien</b> : « votre rendez-vous de jeudi », « notre carte de Noël ».</li>
<li><b>Utilisez un lien avec un nom parlant</b> : hoplien.fr/noel-martin plutôt que hoplien.fr/x7k2. Avec un <a href="{R}compte/">compte Hoplien gratuit</a>, vous choisissez le nom (voir <a href="{R}guides/nom-personnalise-pour-un-lien/">comment bien nommer un lien</a>).</li>
<li><b>Ne demandez jamais de paiement par lien SMS</b> si vous pouvez l'éviter : vos clients ont appris à s'en méfier.</li>
</ol>
<p>Bonus : avec Hoplien, la personne qui clique voit pendant 10 secondes le nom du site où elle va, sans publicité. De quoi lever le doute.</p>

<h2>Modèles de SMS avec lien</h2>
<div class="modeles">
<p><b>Rappel de rendez-vous</b><br>Cabinet Dupont : rappel de votre rendez-vous jeudi 14h. Pour déplacer : hoplien.fr/rdv-dupont</p>
<p><b>Commerce</b><br>Boulangerie Martin : notre carte des bûches de Noël est en ligne, commandes jusqu'au 20/12 : hoplien.fr/buches-martin</p>
<p><b>Association</b><br>Club de foot d'Ambérieu : le planning des matchs de décembre est ici : hoplien.fr/planning-club</p>
<p><b>Entre proches</b><br>Coucou, voilà l'idée de cadeau dont je te parlais : hoplien.fr/cadeau-mamie</p>
</div>
<p>Pour un tirage au sort de cadeaux en famille, <a href="https://qui-offre-a-qui.fr/?src=hoplien">Qui offre à qui</a> envoie lui-même le résultat à chacun, sans que l'organisateur le voie.</p>

<h2>SMS professionnels : les règles à respecter</h2>
<ul>
<li><b>Le consentement</b> : pour un SMS commercial, la personne doit avoir accepté d'en recevoir.</li>
<li><b>Le désabonnement</b> : chaque SMS commercial doit permettre de se désinscrire facilement (la mention « STOP » avec un numéro court est l'usage).</li>
<li><b>Les horaires</b> : évitez les envois tôt le matin, tard le soir et le dimanche.</li>
<li><b>L'identification</b> : votre nom ou celui de votre entreprise doit apparaître.</li>
</ul>
<p class="attention">Ces règles s'appliquent aux SMS de prospection. Pour un usage précis (campagne importante, gros volume), vérifiez les obligations à jour auprès de la CNIL.</p>

<h2>Savoir si votre SMS a été lu</h2>
<p>Un SMS ne dit pas s'il a été ouvert. Le lien, si : avec un compte Hoplien, chaque clic est compté jour par jour. Pour un envoi groupé, un lien par campagne (hoplien.fr/noel-sms, hoplien.fr/soldes-sms) vous montre laquelle a le mieux marché. Voir <a href="{R}guides/suivre-les-clics-d-un-lien/">comment suivre les clics</a>.</p>
""",
faq=[
("Combien de caractères dans un SMS ?", "160 caractères pour un SMS classique, 70 si le message contient des emojis ou certains caractères spéciaux. Au-delà, il est découpé en plusieurs SMS."),
("Pourquoi raccourcir un lien dans un SMS ?", "Pour garder de la place pour le message, éviter que le lien soit coupé, et le rendre lisible. Un lien Hoplien avec un nom fait une vingtaine de caractères."),
("Comment éviter que mon SMS ressemble à une arnaque ?", "Présentez-vous dès le début, dites ce que contient le lien, utilisez un lien avec un nom parlant et évitez de demander un paiement par lien."),
("Les liens courts sont-ils bloqués par les opérateurs ?", "Les filtres anti-spam se méfient surtout des messages anonymes, urgents ou envoyés en masse. Un message identifié avec un lien clair passe en général sans problème."),
("Puis-je savoir qui a cliqué sur mon lien SMS ?", "Hoplien compte le nombre de clics par jour, sans enregistrer l'identité ni l'adresse IP des personnes. Vous savez si le lien est utilisé, pas qui l'a ouvert."),
("Faut-il la mention STOP dans un SMS commercial ?", "Un SMS de prospection doit permettre de se désinscrire facilement, et la mention STOP avec un numéro court est l'usage. Vérifiez les règles à jour auprès de la CNIL pour vos envois."),
],
liees=["verifier-un-lien-raccourci", "nom-personnalise-pour-un-lien", "raccourcir-un-lien-whatsapp"],
)

R["suivre-les-clics-d-un-lien"] = dict(
titre="Suivre les clics d'un lien gratuitement",
desc="Comment savoir combien de personnes cliquent sur un lien : suivre les clics gratuitement avec un lien court, comparer vos canaux et lire vos chiffres.",
chapo="Vous partagez un lien sur une affiche, dans une bio ou par SMS, mais vous ne savez pas si quelqu'un clique. Voici comment compter les clics de n'importe quel lien, gratuitement et sans rien installer.",
corps="""
<h2>Comment un lien court compte les clics</h2>
<p>Un lien court passe par un serveur avant d'envoyer la personne vers la page de destination. À ce moment-là, le service compte un clic. C'est ce qui permet de suivre n'importe quel lien, même vers un site qui ne vous appartient pas : une annonce Leboncoin, une vidéo, un document partagé, une fiche Amazon, un formulaire.</p>
<p>Sur Hoplien, nous comptons seulement <b>le nombre de clics par jour</b>. Nous n'enregistrons ni l'adresse IP ni l'identité des personnes qui cliquent. Vous savez si votre lien marche, sans espionner personne.</p>

<h2>Suivre un lien en 3 étapes</h2>
<ol class="pas">
<li><b>Créez un compte Hoplien gratuit</b> avec votre adresse e-mail : vous recevez un code à 6 chiffres, sans mot de passe.</li>
<li><b>Raccourcissez votre lien en étant connecté.</b> Les liens créés avant sur le même appareil s'ajoutent tout seuls à votre compte.</li>
<li><b>Ouvrez <a href="{R}compte/">Mon compte</a></b> : chaque lien affiche son total de clics, le tableau de bord montre les clics des 30 derniers jours, et vous pouvez trier vos liens par nombre de clics.</li>
</ol>
<p class="astuce"><b>Depuis votre IA :</b> avec le <a href="{R}ia/">connecteur Hoplien</a>, demandez simplement à Claude ou ChatGPT « quels sont mes liens les plus cliqués cette semaine ? ».</p>

<h2>Lire vos chiffres</h2>
<table class="tab">
<thead><tr><th>Ce que vous voyez</th><th>Ce que ça veut dire</th></tr></thead>
<tbody>
<tr><td>Un pic le jour du partage, puis plus rien</td><td>Normal pour un post sur les réseaux : sa vie est courte</td></tr>
<tr><td>Quelques clics chaque jour, réguliers</td><td>Lien bien placé : bio, affiche, signature d'e-mail</td></tr>
<tr><td>Zéro clic après une semaine</td><td>Lien mal placé, ou message pas assez clair</td></tr>
<tr><td>Des clics surtout le week-end</td><td>Affiche vue par des passants, activité de loisirs</td></tr>
<tr><td>Des clics la nuit</td><td>Public sur téléphone, souvent depuis les réseaux sociaux</td></tr>
</tbody>
</table>

<h2>Comparer plusieurs canaux</h2>
<p>La vraie force du suivi, c'est la comparaison. Pour une même page, créez un lien par canal :</p>
<ul>
<li>hoplien.fr/salon-flyer pour les flyers distribués ;</li>
<li>hoplien.fr/salon-facebook pour le post Facebook ;</li>
<li>hoplien.fr/salon-mail pour la newsletter ;</li>
<li>hoplien.fr/salon-affiche pour le <a href="{R}guides/creer-un-qr-code-gratuit/">QR code</a> de l'affiche.</li>
</ul>
<p>Une semaine plus tard, vous savez où mettre votre énergie la prochaine fois. Pour les réseaux sociaux en particulier, voir <a href="{R}guides/lien-en-bio-instagram-tiktok/">le lien en bio Instagram et TikTok</a>.</p>
<p class="astuce"><b>Vous utilisez déjà Google Analytics ?</b> Ajoutez des paramètres UTM à votre lien (utm_source=flyer, par exemple) avant de le raccourcir. Hoplien les garde intacts, et vous avez les deux mesures.</p>

<h2>Le cas du CV : savoir si votre candidature est lue</h2>
<p>Un recruteur qui s'intéresse à votre profil clique sur votre portfolio, votre LinkedIn ou votre projet en ligne. Mettez sur votre CV un lien court différent par candidature, par exemple hoplien.fr/portfolio-durand-acme : un clic, c'est le signe que votre CV a été ouvert et lu.</p>
<p>Pour faire un CV propre qui met ce lien en valeur, utilisez <a href="https://pdfdemarches.fr/creer-un-cv/?src=hoplien">PDF Démarches</a>, le créateur de CV gratuit, sans inscription et sans filigrane.</p>

<h2>Autres idées de suivi</h2>
<ul>
<li><b>Annonce de vente</b> : un lien vers vos photos ou votre annonce, pour voir si elle intéresse.</li>
<li><b>Restaurant</b> : combien de clients scannent le <a href="{R}guides/qr-code-menu-restaurant/">QR code du menu</a>.</li>
<li><b>Avis clients</b> : combien de personnes ouvrent votre <a href="{R}guides/qr-code-avis-google/">lien d'avis Google</a>.</li>
<li><b>SMS</b> : savoir si une campagne a été lue (voir <a href="{R}guides/raccourcir-un-lien-pour-un-sms/">le lien dans un SMS</a>).</li>
</ul>

<h2>Ce que Hoplien ne mesure pas, et pourquoi</h2>
<p>Pas de pays, pas de modèle de téléphone, pas de profil des visiteurs. C'est un choix : ces données demandent d'enregistrer des informations sur des personnes qui n'ont rien demandé. Le nombre de clics par jour suffit pour savoir si un lien marche et comparer vos canaux.</p>
<p>Si vous avez besoin de statistiques détaillées par pays ou par appareil pour une grosse campagne, un outil d'analyse sur votre propre site, ou une offre professionnelle spécialisée, sera plus adapté.</p>
""",
faq=[
("Comment savoir combien de personnes ont cliqué sur mon lien ?", "Raccourcissez-le avec un compte Hoplien gratuit. Le nombre de clics s'affiche jour par jour dans Mon compte."),
("Le suivi des clics est-il gratuit ?", "Oui, avec un compte Hoplien gratuit et sans mot de passe. Il n'y a pas de limite mensuelle de liens pour un usage normal."),
("Peut-on suivre un lien vers un site qui n'est pas le mien ?", "Oui. Le clic est compté au passage par le lien court, quelle que soit la destination : vidéo, annonce, document, fiche produit."),
("Hoplien sait-il qui a cliqué ?", "Non. Hoplien compte seulement le nombre de clics par jour, sans adresse IP ni identité des visiteurs."),
("Les paramètres UTM sont-ils conservés ?", "Oui. Ajoutez-les à votre lien avant de le raccourcir : ils arrivent intacts sur votre site, et Google Analytics les voit."),
("Un scan de QR code compte-t-il comme un clic ?", "Oui. Le QR code mène vers le lien court, donc chaque scan est compté comme un clic."),
],
liees=["lien-en-bio-instagram-tiktok", "nom-personnalise-pour-un-lien", "creer-un-qr-code-gratuit"],
)
