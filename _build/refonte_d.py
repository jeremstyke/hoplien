# Lot D : WhatsApp, avis Google, menu restaurant, raccourcisseur français, Google Forms et Drive
from guides_suite import NOTE_PRIX
R = {}

R["raccourcir-un-lien-whatsapp"] = dict(
titre="Lien WhatsApp court (wa.me) : se faire écrire en un clic",
desc="Créer un lien WhatsApp wa.me vers votre numéro, avec un message déjà écrit, puis un lien court et un QR code gratuit pour votre vitrine, vos flyers ou votre bio.",
chapo="Un lien WhatsApp ouvre directement une conversation avec vous, sans que la personne enregistre votre numéro. Voici comment le créer, y ajouter un message tout prêt, et le transformer en lien court et en QR code.",
corps="""
<h2>Comment fonctionne un lien WhatsApp</h2>
<p>WhatsApp propose un format de lien officiel, appelé « click to chat » : <b>wa.me/</b> suivi d'un numéro. Quand quelqu'un l'ouvre sur son téléphone, WhatsApp démarre une conversation avec ce numéro, sans avoir à l'ajouter aux contacts. Sur ordinateur, il ouvre WhatsApp Web ou l'application.</p>
<p>C'est l'outil idéal pour se faire contacter facilement : artisans, commerçants, associations, vendeurs particuliers.</p>

<h2>Étape 1 : créer le lien wa.me</h2>
<p>Le numéro doit être au format international, sans le 0 du début, sans espace et sans le signe +.</p>
<ol class="pas">
<li><b>Prenez votre numéro</b>, par exemple 06 12 34 56 78.</li>
<li><b>Remplacez le 0 initial par 33</b>, l'indicatif de la France : 33612345678. Pour la Belgique, c'est 32 ; pour la Suisse, 41.</li>
<li><b>Écrivez le lien</b> : wa.me/33612345678.</li>
<li><b>Testez-le depuis un autre téléphone</b> : la conversation avec vous doit s'ouvrir.</li>
</ol>

<h2>Étape 2 : ajouter un message déjà écrit</h2>
<p>Vous pouvez préremplir le premier message. La personne n'a plus qu'à appuyer sur Envoyer, et vous savez tout de suite d'où vient le contact. Ajoutez <b>?text=</b> puis le message, en remplaçant les espaces par <b>%20</b> :</p>
<p class="code">wa.me/33612345678?text=Bonjour,%20je%20viens%20de%20votre%20flyer</p>
<p>Les accents et la ponctuation doivent aussi être encodés (é devient %C3%A9). Ce lien devient vite long et illisible : c'est là qu'un lien court devient indispensable.</p>
<p class="astuce"><b>WhatsApp Business :</b> l'application professionnelle propose aussi un lien court officiel (wa.me/message/...) et un QR code, dans les outils professionnels. Il fonctionne, mais ne dit rien de vous et ne compte pas les clics.</p>

<h2>Étape 3 : le raccourcir et créer le QR code</h2>
<ol class="pas">
<li>Collez le lien wa.me sur <a href="{R}">Hoplien</a> et cliquez sur Raccourcir.</li>
<li>Avec un <a href="{R}compte/">compte gratuit</a>, choisissez un nom clair : hoplien.fr/whatsapp-martin (voir <a href="{R}guides/nom-personnalise-pour-un-lien/">comment bien nommer un lien</a>).</li>
<li>Téléchargez le <a href="{R}guides/creer-un-qr-code-gratuit/">QR code</a> pour votre vitrine, vos flyers ou votre carte de visite.</li>
</ol>
<p>La personne qui clique voit d'abord, pendant 5 secondes, qu'elle part vers WhatsApp, sans pub. Un bouton permet d'y aller tout de suite.</p>

<h2>Un lien par support pour savoir d'où viennent vos contacts</h2>
<table class="tab">
<thead><tr><th>Support</th><th>Message prérempli</th><th>Lien court</th></tr></thead>
<tbody>
<tr><td>Flyer</td><td>Bonjour, je viens de votre flyer</td><td>hoplien.fr/wa-flyer-martin</td></tr>
<tr><td>Vitrine</td><td>Bonjour, je suis passé devant la boutique</td><td>hoplien.fr/wa-vitrine-martin</td></tr>
<tr><td>Instagram</td><td>Bonjour, je viens d'Instagram</td><td>hoplien.fr/wa-insta-martin</td></tr>
<tr><td>Camion ou véhicule</td><td>Bonjour, j'ai vu votre véhicule</td><td>hoplien.fr/wa-camion-martin</td></tr>
</tbody>
</table>
<p>Le message vous dit d'où vient chaque conversation, et votre compte Hoplien compte les clics de chaque lien. Voir <a href="{R}guides/suivre-les-clics-d-un-lien/">comment suivre les clics</a>.</p>

<h2>Idées d'usages</h2>
<ul>
<li><b>Artisans</b> : « Envoyez-moi une photo de votre problème » sur le camion ou la carte de visite.</li>
<li><b>Commerçants</b> : commande ou réservation par WhatsApp depuis la vitrine.</li>
<li><b>Restaurants</b> : commandes à emporter, en complément du <a href="{R}guides/qr-code-menu-restaurant/">QR code du menu</a>.</li>
<li><b>Associations et clubs</b> : contact direct avec l'organisateur.</li>
<li><b>Particuliers</b> : un objet à vendre, une annonce de location.</li>
<li><b>Bio des réseaux</b> : un bouton « Écrivez-moi » (voir <a href="{R}guides/lien-en-bio-instagram-tiktok/">le lien en bio</a>).</li>
</ul>

<h2>Lien de groupe WhatsApp</h2>
<p>Pour inviter dans un groupe, WhatsApp fournit un lien du type chat.whatsapp.com/... dans les infos du groupe, rubrique « Inviter via un lien ». Il se raccourcit de la même façon. Attention : toute personne qui a ce lien peut rejoindre le groupe. Ne le publiez pas pour un groupe privé, et réinitialisez-le s'il circule trop.</p>

<h2>Attention à votre vie privée</h2>
<p>Un lien wa.me contient votre numéro de téléphone en clair. Une fois publié, il peut être récupéré par n'importe qui, y compris pour du démarchage. Pour un usage professionnel, préférez un numéro dédié (WhatsApp Business sur un second numéro). Et ne publiez pas un lien vers le numéro de quelqu'un d'autre sans son accord.</p>
""",
faq=[
("Comment créer un lien WhatsApp vers mon numéro ?", "Écrivez wa.me/ suivi de votre numéro au format international, sans le 0 du début, sans espace ni +. Pour 06 12 34 56 78 en France : wa.me/33612345678."),
("Comment ajouter un message automatique au lien WhatsApp ?", "Ajoutez ?text= puis votre message, avec %20 à la place des espaces. Raccourcissez ensuite le lien pour qu'il reste lisible."),
("Peut-on faire un QR code WhatsApp gratuit ?", "Oui. Raccourcissez votre lien wa.me sur Hoplien et cliquez sur QR code : il est gratuit, téléchargeable et n'expire pas."),
("Le lien WhatsApp fonctionne-t-il sur ordinateur ?", "Oui, il ouvre WhatsApp Web ou l'application WhatsApp de l'ordinateur, si la personne y est connectée."),
("Mon numéro est-il visible dans le lien ?", "Oui, le numéro apparaît en clair dans le lien wa.me. Pour un usage public, envisagez un numéro dédié à votre activité."),
("Puis-je savoir combien de personnes ont cliqué ?", "Oui, si vous créez le lien court avec un compte Hoplien gratuit : les clics s'affichent jour par jour. WhatsApp ne vous le dit pas."),
],
liees=["creer-un-qr-code-gratuit", "nom-personnalise-pour-un-lien", "raccourcir-un-lien-pour-un-sms"],
)

R["qr-code-avis-google"] = dict(
titre="QR code avis Google : obtenir plus d'avis clients",
desc="Créer un QR code qui ouvre directement le formulaire d'avis Google de votre commerce : trouver le lien, l'imprimer, où le placer et les phrases qui font scanner.",
chapo="Les clients satisfaits laissent rarement un avis, faute d'y penser ou de trouver où cliquer. Un QR code qui ouvre directement la fenêtre de notation change tout. Voici comment le créer gratuitement et bien le placer.",
corps="""
<h2>Pourquoi les avis Google comptent autant</h2>
<p>Les avis sont souvent la première chose qu'un client regarde avant de choisir un restaurant, un artisan ou une boutique. Ils jouent aussi sur la place de votre fiche dans Google Maps. Le problème : ce sont surtout les mécontents qui pensent à écrire. Il faut donc faciliter le geste des clients contents, au bon moment.</p>

<h2>Étape 1 : trouver le lien d'avis de votre établissement</h2>
<p>Google fournit un lien qui ouvre directement le formulaire d'avis. Pour l'obtenir, il faut gérer la fiche de l'établissement (Google Business Profile).</p>
<ol class="pas">
<li>Cherchez le nom de votre commerce sur Google en étant connecté au compte qui gère la fiche.</li>
<li>Dans le panneau de gestion de la fiche, cherchez le bouton qui permet de demander des avis, souvent intitulé <b>Demander des avis</b>.</li>
<li>Copiez le lien proposé. Il commence généralement par g.page ou contient un identifiant de lieu.</li>
<li>Testez-le sur votre téléphone : il doit ouvrir la fenêtre de notation avec les étoiles.</li>
</ol>
<p class="attention"><b>Vous ne gérez pas encore la fiche ?</b> Revendiquez-la d'abord depuis Google, c'est gratuit. Sans cela, vous ne pourrez ni répondre aux avis ni obtenir ce lien.</p>

<h2>Étape 2 : le raccourcir et créer le QR code</h2>
<ol class="pas">
<li>Collez le lien d'avis sur <a href="{R}">Hoplien</a>.</li>
<li>Avec un <a href="{R}compte/">compte gratuit</a>, donnez-lui un nom comme hoplien.fr/avis-boulangerie-martin.</li>
<li>Cliquez sur <b>QR code</b>, puis sur <b>Télécharger</b>.</li>
<li>Intégrez l'image dans votre affichette, votre carte de visite ou votre ticket de caisse. Pour la taille d'impression, voir <a href="{R}guides/creer-un-qr-code-gratuit/">le guide du QR code gratuit</a>.</li>
</ol>

<h2>Où placer le QR code</h2>
<table class="tab">
<thead><tr><th>Commerce</th><th>Le meilleur endroit</th></tr></thead>
<tbody>
<tr><td>Restaurant, café</td><td>Sur la table, ou avec l'addition</td></tr>
<tr><td>Boutique</td><td>Près de la caisse, au moment du paiement</td></tr>
<tr><td>Artisan, dépannage</td><td>Sur la facture ou une carte laissée après l'intervention</td></tr>
<tr><td>Coiffeur, institut</td><td>Sur le miroir ou la carte de rendez-vous</td></tr>
<tr><td>Hébergement</td><td>Dans le livret d'accueil de la chambre</td></tr>
<tr><td>Professionnel de santé ou du bien-être</td><td>En salle d'attente, avec discrétion</td></tr>
</tbody>
</table>
<p>Le bon moment, c'est juste après une bonne expérience : le plat qui a plu, la réparation réussie, le client qui vous remercie.</p>

<h2>Les phrases qui donnent envie de scanner</h2>
<div class="modeles">
<p>« Vous avez aimé ? Dites-le en 30 secondes. »</p>
<p>« Votre avis nous aide énormément. Merci ! »</p>
<p>« Scannez, notez, c'est tout. »</p>
<p>« Petit commerce, grand merci pour votre avis. »</p>
</div>

<h2>Le lien aussi, pas seulement le QR code</h2>
<p>Le même lien court sert partout :</p>
<ul>
<li><b>Par SMS ou e-mail</b> après une prestation (voir <a href="{R}guides/raccourcir-un-lien-pour-un-sms/">le lien dans un SMS</a>).</li>
<li><b>Par WhatsApp</b>, si vous échangez déjà avec vos clients (voir <a href="{R}guides/raccourcir-un-lien-whatsapp/">le lien WhatsApp</a>).</li>
<li><b>Dans votre signature d'e-mail.</b></li>
<li><b>En bio de vos réseaux</b>, de temps en temps.</li>
</ul>
<p>Avec un lien différent par support, votre compte vous dit lequel fait le plus scanner. Voir <a href="{R}guides/suivre-les-clics-d-un-lien/">comment suivre les clics</a>.</p>

<h2>Ce qu'il ne faut pas faire</h2>
<ul>
<li><b>Récompenser un avis</b> (réduction, cadeau) ou ne demander qu'aux clients satisfaits en filtrant les autres : les règles de Google l'interdisent et la fiche peut être sanctionnée.</li>
<li><b>Écrire de faux avis</b> ou en acheter : c'est interdit et puni par la loi en France (pratique commerciale trompeuse).</li>
<li><b>Insister lourdement</b> : une demande simple au bon moment suffit.</li>
<li><b>Oublier de répondre</b> : répondez aux avis, bons ou mauvais. Les futurs clients lisent aussi vos réponses.</li>
</ul>
<p>Vous êtes restaurateur ? Le guide du <a href="{R}guides/qr-code-menu-restaurant/">QR code pour menu</a> complète bien celui-ci.</p>
""",
faq=[
("Comment créer un QR code pour les avis Google ?", "Récupérez le lien d'avis depuis la gestion de votre fiche Google (bouton Demander des avis), collez-le sur Hoplien puis cliquez sur QR code et téléchargez l'image."),
("Où trouver le lien pour laisser un avis Google ?", "Dans le panneau de gestion de votre fiche d'établissement Google, avec le bouton Demander des avis. Il faut être gestionnaire de la fiche."),
("Le QR code avis Google est-il gratuit ?", "Oui avec Hoplien : le QR code est gratuit, sans limite et n'expire pas."),
("Peut-on offrir une réduction contre un avis ?", "Non. Les règles de Google interdisent de récompenser les avis, et les faux avis sont interdits par la loi. Demandez simplement, au bon moment."),
("Comment savoir si mes clients scannent le QR code ?", "Créez le lien avec un compte Hoplien gratuit : chaque scan compte comme un clic, visible jour par jour."),
("Quelle taille pour un QR code d'avis sur un comptoir ?", "3 à 4 cm suffisent pour un chevalet ou une carte posée sur le comptoir, avec une marge blanche autour."),
],
liees=["creer-un-qr-code-gratuit", "qr-code-menu-restaurant", "suivre-les-clics-d-un-lien"],
)

R["qr-code-menu-restaurant"] = dict(
titre="QR code menu restaurant : la méthode gratuite et durable",
desc="Créer un QR code gratuit pour le menu de votre restaurant : mettre la carte en ligne, un QR code qui ne change pas quand le menu change, taille d'impression et erreurs à éviter.",
chapo="Le QR code sur la table fait gagner du temps au service et permet de changer la carte sans tout réimprimer. À condition de le faire bien : un QR code qui expire au milieu de la saison, ce sont des clients qui attendent avec leur téléphone en l'air.",
corps="""
<h2>Les avantages d'un menu en QR code</h2>
<ul>
<li><b>Moins d'impression</b> : la carte change, le QR code reste.</li>
<li><b>Plus de lisibilité</b> : le client zoome, voit les photos, les allergènes.</li>
<li><b>Plus de langues</b> : une version en anglais en un lien de plus.</li>
<li><b>Un service plus fluide</b> : le client consulte la carte pendant que vous servez les autres tables.</li>
</ul>
<p>Mais gardez toujours une carte papier pour ceux qui n'ont pas de téléphone, plus de batterie, ou qui préfèrent tout simplement le papier.</p>

<h2>Étape 1 : mettre le menu en ligne</h2>
<p>Le QR code mène vers une page. Il vous faut donc d'abord une adresse où se trouve le menu. Plusieurs options gratuites :</p>
<ul>
<li><b>Un PDF du menu</b> déposé sur Google Drive, en partage « Tous les utilisateurs disposant du lien » (voir <a href="{R}guides/raccourcir-un-lien-google-forms-drive/">comment partager un fichier Drive</a>).</li>
<li><b>Une page de votre site</b>, si vous en avez un.</li>
<li><b>Une photo du menu</b> sur votre fiche Google ou votre page Facebook.</li>
</ul>
<p class="astuce"><b>Astuce lisibilité :</b> sur téléphone, un PDF en une seule colonne, en gros caractères, se lit bien mieux qu'une photo de l'ardoise. Mettez les prix bien en face des plats.</p>

<h2>Étape 2 : un QR code qui ne dépend pas du menu</h2>
<p>Le secret, c'est de ne jamais mettre l'adresse du menu directement dans le QR code. Passez par un lien court :</p>
<ol class="pas">
<li>Créez un <a href="{R}compte/">compte Hoplien gratuit</a>.</li>
<li>Raccourcissez l'adresse du menu avec un nom simple : hoplien.fr/menu-chez-paul.</li>
<li>Téléchargez le QR code et faites imprimer vos chevalets.</li>
<li><b>Quand la carte change</b>, le plus simple est de remplacer le fichier en gardant la même adresse (sur Google Drive : « Gérer les versions » puis importer la nouvelle version). Sinon, supprimez le lien dans votre compte et recréez-le avec le même nom vers le nouveau menu : les QR codes déjà imprimés mènent au nouveau menu.</li>
</ol>

<h2>Bien imprimer le QR code de table</h2>
<table class="tab">
<thead><tr><th>Support</th><th>Taille du QR code</th></tr></thead>
<tbody>
<tr><td>Chevalet de table</td><td>3 à 4 cm</td></tr>
<tr><td>Autocollant sur la table</td><td>4 à 5 cm, plastifié mat</td></tr>
<tr><td>Affiche en vitrine</td><td>8 cm et plus</td></tr>
<tr><td>Ardoise ou panneau extérieur</td><td>15 cm et plus</td></tr>
</tbody>
</table>
<ul>
<li>Ajoutez une phrase : « Scannez pour voir la carte ».</li>
<li>Écrivez le lien en dessous (hoplien.fr/menu-chez-paul) pour ceux qui ne scannent pas.</li>
<li>Évitez la plastification brillante : les reflets des lampes empêchent le scan.</li>
<li>Testez le QR code sur plusieurs téléphones, sous l'éclairage de la salle, le soir aussi.</li>
</ul>

<h2>Savoir si le QR code est utilisé</h2>
<p>Chaque scan compte comme un clic. Dans votre compte Hoplien, vous voyez les scans jour par jour : le pic du samedi soir, le creux du lundi, l'effet d'une nouvelle carte. Avec un QR code par emplacement (table, terrasse, vitrine), vous savez lequel sert vraiment. Voir <a href="{R}guides/suivre-les-clics-d-un-lien/">comment suivre les clics</a>.</p>

<h2>Aller plus loin</h2>
<ul>
<li><b>Les avis</b> : un second QR code, avec l'addition, vers votre fiche Google (voir <a href="{R}guides/qr-code-avis-google/">le QR code avis Google</a>).</li>
<li><b>La vente à emporter</b> : un lien WhatsApp pour commander (voir <a href="{R}guides/raccourcir-un-lien-whatsapp/">le lien WhatsApp</a>).</li>
<li><b>Les menus spéciaux</b> : un lien par événement (hoplien.fr/menu-saint-valentin), affiché seulement pendant la période.</li>
</ul>

<h2>Les erreurs qui coûtent cher</h2>
<ul>
<li><b>Utiliser un générateur à essai gratuit</b> : le QR code cesse de fonctionner à la fin de l'essai, sauf abonnement. Vérifiez toujours avant d'imprimer.</li>
<li><b>Un fichier non partagé</b> : le client voit « Vous avez besoin d'une autorisation ».</li>
<li><b>Un menu illisible</b> : photo floue, texte minuscule, PDF de 15 pages.</li>
<li><b>Pas de carte papier</b> : vous perdez les clients qui n'ont pas de téléphone sous la main.</li>
</ul>
""",
faq=[
("Comment faire un QR code pour le menu d'un restaurant gratuitement ?", "Mettez le menu en ligne (PDF sur Google Drive ou page de votre site), raccourcissez l'adresse sur Hoplien avec un compte gratuit, puis cliquez sur QR code et téléchargez l'image."),
("Le QR code doit-il changer quand la carte change ?", "Non. Le QR code mène vers un lien court : remplacez le fichier du menu en gardant la même adresse, ou recréez le lien court avec le même nom vers le nouveau menu."),
("Quelle taille pour un QR code sur une table ?", "3 à 4 cm sur un chevalet, 4 à 5 cm en autocollant. Gardez une marge blanche autour et évitez les surfaces brillantes."),
("Faut-il garder une carte papier ?", "Oui, toujours. Certains clients n'ont pas de téléphone, plus de batterie, ou préfèrent le papier."),
("Mon QR code de menu va-t-il expirer ?", "Pas avec Hoplien : le lien court et son QR code restent actifs, sans abonnement."),
("Puis-je savoir combien de clients scannent le menu ?", "Oui, avec un compte Hoplien gratuit : chaque scan est compté comme un clic, jour par jour."),
],
liees=["qr-code-avis-google", "creer-un-qr-code-gratuit", "raccourcir-un-lien-whatsapp"],
)

R["raccourcisseur-de-lien-francais"] = dict(
titre="Raccourcisseur de lien français : lequel choisir ?",
desc="Pourquoi choisir un raccourcisseur de liens français ou européen, les options disponibles (Hoplien, Nemorius, URLR) et ce que change le RGPD pour vos visiteurs.",
chapo="La plupart des raccourcisseurs connus sont américains. Pour vos clients en France, un service français ou européen change plusieurs choses : la langue, la confiance, et surtout ce que deviennent les données de ceux qui cliquent.",
corps="""
<h2>Pourquoi un raccourcisseur français ?</h2>
<ul>
<li><b>Les données</b> : un raccourcisseur voit passer chaque clic. Avec un service européen, ces données restent soumises au RGPD.</li>
<li><b>La langue</b> : site, aide et échanges en français, sans traduction approximative.</li>
<li><b>La confiance</b> : un lien vers un service connu en France rassure vos contacts.</li>
<li><b>La facturation en euros</b>, pour les offres payantes.</li>
</ul>

<h2>Ce que voit passer un raccourcisseur</h2>
<p>À chaque clic, le serveur du raccourcisseur reçoit des informations techniques : l'adresse IP de la personne, son navigateur, parfois la page d'où elle vient. Certains services les gardent pour produire des statistiques détaillées (pays, ville, appareil). C'est utile pour une campagne marketing, mais ce sont des données sur des personnes qui n'ont rien demandé.</p>
<p>Si vous partagez des liens avec vos clients, vos adhérents ou vos élèves, la question mérite d'être posée : où vont ces informations, combien de temps sont-elles gardées, et qui y a accès ?</p>

<h2>Les principales options</h2>
<table class="tab">
<thead><tr><th>Service</th><th>Pour qui</th><th>À savoir</th></tr></thead>
<tbody>
<tr><td>Hoplien</td><td>Particuliers, commerçants, associations</td><td>Gratuit, sans compte, données en Europe, aperçu anti-arnaque</td></tr>
<tr><td>Nemorius (ex LC.CX)</td><td>Entreprises</td><td>Liens et QR codes à votre marque, offres professionnelles</td></tr>
<tr><td>URLR</td><td>Professionnels</td><td>Compte obligatoire, nombreuses fonctions sur l'offre payante</td></tr>
</tbody>
</table>
""" + NOTE_PRIX + """

<h2>Ce que fait Hoplien pour vos données</h2>
<ul>
<li><b>Aucune adresse IP des visiteurs enregistrée</b> : nous comptons seulement le nombre de clics par jour.</li>
<li><b>Base de données hébergée dans l'Union européenne.</b></li>
<li><b>Compte sans mot de passe</b> : une adresse e-mail et un code à 6 chiffres, rien d'autre.</li>
<li><b>Suppression du compte en un clic</b>, avec effacement immédiat de vos liens et de votre adresse.</li>
<li><b>Pas de publicité</b>, donc pas de régie pub qui suit vos visiteurs.</li>
</ul>
<p>Le détail est dans nos <a href="{R}mentions-legales/">mentions légales</a>.</p>

<h2>La sécurité, autre avantage</h2>
<p>Hoplien vérifie chaque lien avant de le créer (sites dangereux, traceurs d'adresse IP, liens déjà raccourcis refusés) et affiche à chaque clic un aperçu de la destination. Tout le monde peut <a href="{R}signaler/">signaler un lien</a> suspect. Pour comprendre l'enjeu, lisez <a href="{R}guides/verifier-un-lien-raccourci/">comment vérifier un lien raccourci</a>.</p>

<h2>Comment choisir</h2>
<table class="tab">
<thead><tr><th>Votre besoin</th><th>Le plus adapté</th></tr></thead>
<tbody>
<tr><td>Partager des liens au quotidien, gratuitement</td><td>Hoplien</td></tr>
<tr><td>Imprimer des QR codes pour un commerce</td><td>Hoplien</td></tr>
<tr><td>Ne collecter aucune donnée sur les visiteurs</td><td>Hoplien</td></tr>
<tr><td>Liens sur votre propre domaine, plusieurs utilisateurs</td><td>Une offre professionnelle (Nemorius, URLR)</td></tr>
<tr><td>Un contrat et un support dédié</td><td>Une offre professionnelle</td></tr>
</tbody>
</table>
<p>Si vous avez besoin de liens sur votre propre domaine, d'utilisateurs multiples et d'un contrat, une offre professionnelle comme celles de Nemorius ou URLR est adaptée. Pour partager des liens au quotidien, imprimer des QR codes et suivre des clics simples, Hoplien fait le travail gratuitement, sans inscription.</p>
<p>Pour comparer aussi avec les grands services américains, voir notre <a href="{R}guides/meilleur-raccourcisseur-de-lien-gratuit/">comparatif des raccourcisseurs gratuits</a> et notre <a href="{R}guides/alternative-francaise-a-bitly/">alternative française à Bitly</a>.</p>
""",
faq=[
("Existe-t-il un raccourcisseur de lien français gratuit ?", "Oui, Hoplien (hoplien.fr) est français, gratuit, sans compte pour raccourcir un lien, avec QR code et des données hébergées dans l'Union européenne."),
("Pourquoi choisir un raccourcisseur européen ?", "Parce que les données des clics restent soumises au RGPD, et que le service est en français. Hoplien n'enregistre d'ailleurs aucune adresse IP de visiteur."),
("Hoplien est-il conforme au RGPD ?", "Hoplien ne garde que le nombre de clics par jour, sans adresse IP ni identité des visiteurs, héberge ses données dans l'Union européenne et permet de supprimer son compte en un clic."),
("Quelle alternative française à Bitly ?", "Hoplien pour un usage courant et gratuit ; une offre professionnelle comme Nemorius ou URLR si vous avez besoin de liens sur votre propre domaine."),
("Hoplien propose-t-il une offre pour les entreprises ?", "Une offre professionnelle est en préparation. En attendant, toutes les fonctions actuelles sont gratuites."),
("Puis-je supprimer mon compte et mes liens ?", "Oui, en un clic depuis Mon compte : votre adresse e-mail et tous vos liens sont effacés immédiatement."),
],
liees=["meilleur-raccourcisseur-de-lien-gratuit", "alternative-francaise-a-bitly", "verifier-un-lien-raccourci"],
)

R["raccourcir-un-lien-google-forms-drive"] = dict(
titre="Raccourcir un lien Google Forms ou Google Drive",
desc="Comment raccourcir un lien Google Forms ou Google Drive : bon réglage du partage, lien court lisible, QR code pour une affiche, et les erreurs qui bloquent l'accès.",
chapo="Les liens Google Forms et Google Drive font souvent plus de 80 caractères, et un mauvais réglage de partage affiche « Vous avez besoin d'une autorisation ». Voici comment obtenir un lien court qui marche du premier coup.",
corps="""
<h2>Google Forms : récupérer le bon lien</h2>
<ol class="pas">
<li>Ouvrez votre formulaire et cliquez sur <b>Envoyer</b>, en haut à droite.</li>
<li>Choisissez l'icône du lien (le trombone).</li>
<li>Copiez le lien. Google propose une case « Raccourcir l'URL », qui donne un lien forms.gle illisible : vous pouvez aussi garder le lien long, puis le raccourcir avec un nom parlant.</li>
<li>Vérifiez les réglages : si le formulaire demande de se connecter à un compte Google, certaines personnes ne pourront pas répondre. Dans les paramètres, désactivez la limite d'une réponse par personne si elle n'est pas nécessaire.</li>
</ol>
<p class="attention">Ne copiez pas l'adresse de la barre du navigateur quand vous êtes en train de modifier le formulaire : ce lien mène à l'éditeur, pas au formulaire à remplir. Le bon lien se termine en général par /viewform.</p>

<h2>Google Drive : régler le partage avant tout</h2>
<p>Un lien Drive mal partagé affiche « Vous avez besoin d'une autorisation ». Avant de raccourcir :</p>
<ol class="pas">
<li><b>Clic droit sur le fichier ou le dossier</b>, puis Partager.</li>
<li>Dans <b>Accès général</b>, choisissez « Tous les utilisateurs disposant du lien ».</li>
<li>Choisissez le rôle : <b>Lecteur</b> dans la plupart des cas, jamais Éditeur pour un lien public.</li>
<li><b>Copiez le lien.</b></li>
<li>Testez-le dans une fenêtre de navigation privée, où vous n'êtes pas connecté : c'est ce que verront les autres.</li>
</ol>
<p class="attention"><b>Attention :</b> toute personne qui a le lien peut voir le contenu, y compris si le lien est transféré. Ne partagez pas ainsi des documents personnels (pièces d'identité, bulletins de salaire, dossiers médicaux).</p>

<h2>Le raccourcir avec Hoplien</h2>
<ol class="pas">
<li>Collez le lien sur <a href="{R}">Hoplien</a> et cliquez sur Raccourcir.</li>
<li>Avec un <a href="{R}compte/">compte gratuit</a>, donnez-lui un nom parlant : hoplien.fr/inscription-tournoi ou hoplien.fr/photos-kermesse (voir <a href="{R}guides/nom-personnalise-pour-un-lien/">comment bien nommer un lien</a>).</li>
<li>Téléchargez le <a href="{R}guides/creer-un-qr-code-gratuit/">QR code</a> pour l'affiche, le mot dans le cahier ou la présentation.</li>
</ol>

<h2>Idées d'usages</h2>
<table class="tab">
<thead><tr><th>Situation</th><th>Exemple de lien</th></tr></thead>
<tbody>
<tr><td>Inscription à un événement</td><td>hoplien.fr/inscription-loto</td></tr>
<tr><td>Sondage de parents d'élèves</td><td>hoplien.fr/sondage-cantine</td></tr>
<tr><td>Photos d'une fête</td><td>hoplien.fr/photos-mariage-lea</td></tr>
<tr><td>Candidature ou dossier</td><td>hoplien.fr/dossier-benevoles</td></tr>
<tr><td>Menu de restaurant en PDF</td><td>hoplien.fr/menu-chez-paul</td></tr>
<tr><td>Support d'une formation</td><td>hoplien.fr/support-atelier</td></tr>
</tbody>
</table>
<p>Pour un menu, notre guide du <a href="{R}guides/qr-code-menu-restaurant/">QR code de menu restaurant</a> explique comment changer la carte sans réimprimer.</p>

<h2>Partager le lien</h2>
<ul>
<li><b>Par SMS</b> : un lien court ne se coupe pas (voir <a href="{R}guides/raccourcir-un-lien-pour-un-sms/">le lien dans un SMS</a>).</li>
<li><b>Dans un groupe WhatsApp</b> de parents, de club ou d'association.</li>
<li><b>Sur une affiche</b>, avec le QR code et le lien écrit en dessous.</li>
<li><b>À l'oral</b>, en réunion ou en classe : un nom parlant se retient.</li>
</ul>
<p>Avec un compte, vous voyez combien de personnes ont ouvert le formulaire, à comparer avec le nombre de réponses reçues. Voir <a href="{R}guides/suivre-les-clics-d-un-lien/">comment suivre les clics</a>.</p>

<h2>Les erreurs qui bloquent l'accès</h2>
<ul>
<li><b>Le lien de l'éditeur</b> au lieu du lien de partage du formulaire.</li>
<li><b>Un fichier resté privé</b>, ou partagé seulement avec des adresses précises.</li>
<li><b>Un formulaire qui exige une connexion Google</b> alors que votre public n'a pas forcément de compte.</li>
<li><b>Un formulaire fermé</b> : pensez à le rouvrir si vous réutilisez le lien d'une année sur l'autre.</li>
<li><b>Un lien forms.gle raccourci une seconde fois</b> : collez le lien long d'origine, Hoplien refuse les liens déjà raccourcis.</li>
</ul>
<p>Vous organisez un échange de cadeaux ou un tirage au sort ? <a href="https://qui-offre-a-qui.fr/?src=hoplien">Qui offre à qui</a> le fait gratuitement, sans formulaire à créer.</p>
""",
faq=[
("Comment raccourcir un lien Google Forms ?", "Cliquez sur Envoyer, puis sur l'icône du lien et copiez-le. Collez-le sur Hoplien pour obtenir un lien court avec un nom parlant et son QR code."),
("Pourquoi mon lien Google Drive demande une autorisation ?", "Le fichier n'est pas partagé publiquement. Dans Partager, réglez l'accès général sur Tous les utilisateurs disposant du lien, avec le rôle Lecteur."),
("Le lien forms.gle de Google suffit-il ?", "Il est court mais illisible. Pour une affiche ou un message, un lien comme hoplien.fr/inscription-loto se retient mieux et compte les clics."),
("Puis-je faire un QR code pour un Google Forms ?", "Oui. Raccourcissez le lien du formulaire sur Hoplien et cliquez sur QR code : il est gratuit et n'expire pas."),
("Est-ce risqué de partager un fichier Drive par lien ?", "Toute personne qui a le lien peut voir le fichier. Ne partagez jamais ainsi de documents personnels, et choisissez le rôle Lecteur."),
("Comment savoir combien de personnes ont ouvert mon formulaire ?", "Créez le lien court avec un compte Hoplien gratuit : les clics s'affichent jour par jour, à comparer avec les réponses reçues."),
],
liees=["creer-un-qr-code-gratuit", "nom-personnalise-pour-un-lien", "qr-code-menu-restaurant"],
)
