# Lot A : Amazon, QR code gratuit, alternative à Bitly, vérifier un lien raccourci
R = {}

R["raccourcir-un-lien-amazon"] = dict(
titre="Raccourcir un lien Amazon : la méthode simple et propre",
desc="Comment raccourcir un lien Amazon trop long : garder le code produit, créer un lien court lisible, un QR code, et les règles à connaître si vous êtes partenaire.",
chapo="Un lien Amazon copié depuis une recherche peut dépasser 300 caractères. Voici comment le réduire à quelques mots, sans rien casser, pour l'envoyer par SMS, le mettre sur une liste de cadeaux ou l'imprimer.",
corps="""
<h2>Pourquoi les liens Amazon sont si longs</h2>
<p>Quand vous arrivez sur une fiche produit depuis une recherche, Amazon ajoute à l'adresse tout ce qui lui sert à mesurer votre parcours : les mots tapés dans la barre de recherche, la position du produit dans les résultats, un identifiant de session, parfois la page d'où vous venez. Un lien banal ressemble alors à ceci :</p>
<p class="code">https://www.amazon.fr/Bouilloire-Electrique-Inox-1-7L/dp/B0CXYZ1234/ref=sr_1_5?crid=2KX8&amp;keywords=bouilloire+inox&amp;qid=1732712345&amp;sprefix=bouill%2Caps%2C98&amp;sr=8-5</p>
<p>Il fonctionne, mais il pose trois problèmes :</p>
<ul>
<li><b>Il est illisible</b> : impossible de savoir d'un coup d'œil de quel produit il s'agit.</li>
<li><b>Il se casse</b> : dans un SMS ou certains e-mails, il est coupé sur plusieurs lignes et la fin se perd.</li>
<li><b>Il en dit trop</b> : les mots-clés de votre recherche voyagent avec le lien. Vous envoyez une bouilloire, la personne voit que vous avez cherché « bouilloire pas chère ».</li>
</ul>
<p>Bonne nouvelle : 90 % de ce lien ne sert à rien pour ouvrir la fiche produit.</p>

<h2>Méthode 1 : garder seulement le code produit</h2>
<p>Tout ce qui compte dans un lien Amazon, c'est le code produit, appelé <b>ASIN</b> : 10 lettres et chiffres placés juste après <b>/dp/</b> ou <b>/gp/product/</b>. Dans l'exemple ci-dessus, c'est B0CXYZ1234.</p>
<ol class="pas">
<li>Repérez <b>/dp/</b> dans l'adresse.</li>
<li>Copiez les 10 caractères qui suivent : c'est le code produit.</li>
<li>Écrivez l'adresse courte : <b>amazon.fr/dp/</b> suivi du code, par exemple amazon.fr/dp/B0CXYZ1234.</li>
<li>Collez-la dans votre navigateur pour vérifier : elle ouvre exactement la même fiche.</li>
</ol>
<p>Cette adresse fait une trentaine de caractères, elle est propre et elle ne dit rien de votre recherche. Elle reste toutefois peu parlante : un code comme B0CXYZ1234 n'évoque rien à personne.</p>
<p class="astuce"><b>Le code produit est aussi sur la fiche.</b> Descendez jusqu'à la section « Informations sur le produit » ou « Détails » : la ligne ASIN donne le même code. Pratique quand l'adresse a été réécrite par une application.</p>

<h2>Méthode 2 : le bouton Partager de l'application</h2>
<p>Dans l'application Amazon, le bouton <b>Partager</b> d'une fiche produit donne un lien déjà court, du type amzn.eu/d/xxxx. C'est la méthode la plus rapide sur téléphone.</p>
<p>Ses limites : le lien ne dit rien du produit, et pour quelqu'un qui ne connaît pas ce format, une suite de lettres au hasard ressemble à un lien douteux. Ce n'est pas idéal pour un message à un client ou une liste partagée avec des personnes âgées.</p>

<h2>Méthode 3 : un lien court qui dit ce qu'il contient</h2>
<p>Pour un lien vraiment lisible, passez par un raccourcisseur. Inutile de nettoyer l'adresse à la main : <a href="{R}">collez le lien Amazon tel quel sur Hoplien</a> et cliquez sur Raccourcir.</p>
<ol class="pas">
<li>Copiez le lien de la fiche produit, depuis votre navigateur ou le bouton Partager.</li>
<li>Collez-le dans la case de la page d'accueil de Hoplien et cliquez sur <b>Raccourcir</b>.</li>
<li>Vous obtenez un lien du type hoplien.fr/ab3k9, prêt à copier.</li>
<li>Avec un <a href="{R}compte/">compte gratuit</a>, choisissez plutôt un nom parlant : hoplien.fr/bouilloire-cuisine. Le guide <a href="{R}guides/nom-personnalise-pour-un-lien/">pour choisir un bon nom de lien</a> donne des exemples.</li>
</ol>
<p>La personne qui clique voit pendant 5 secondes qu'elle part vers amazon.fr, avec un bouton pour y aller tout de suite. Aucune pub, aucune surprise : c'est ce qui rassure les gens méfiants envers les liens courts.</p>

<h2>Comparer les trois méthodes</h2>
<table class="tab">
<thead><tr><th>Méthode</th><th>Longueur</th><th>Lisible</th><th>Clics comptés</th></tr></thead>
<tbody>
<tr><td>amazon.fr/dp/code</td><td>Environ 30 caractères</td><td>Non (code produit)</td><td>Non</td></tr>
<tr><td>amzn.eu/d/...</td><td>Environ 25 caractères</td><td>Non</td><td>Non</td></tr>
<tr><td>hoplien.fr/nom-choisi</td><td>20 à 35 caractères</td><td>Oui</td><td>Oui, avec un compte</td></tr>
</tbody>
</table>

<h2>Les bons usages d'un lien Amazon court</h2>
<ul>
<li><b>Liste de cadeaux ou liste de naissance</b> : un lien par article, avec un nom clair (hoplien.fr/poussette-lea). Si vous préparez une liste complète, <a href="https://malistebebe.fr/">Ma liste bébé</a> donne des idées article par article.</li>
<li><b>Tirage au sort de cadeaux</b> : envoyez l'idée de cadeau en un lien court dans le message. Pour organiser le tirage lui-même, <a href="https://qui-offre-a-qui.fr/?src=hoplien">Qui offre à qui</a> s'en occupe gratuitement.</li>
<li><b>SMS et messages</b> : un lien court ne se coupe pas. Voir aussi <a href="{R}guides/raccourcir-un-lien-pour-un-sms/">comment raccourcir un lien pour un SMS</a>.</li>
<li><b>Papier</b> : un <a href="{R}guides/creer-un-qr-code-gratuit/">QR code</a> créé en un clic à partir du lien court, pour une liste imprimée ou un faire-part.</li>
<li><b>Savoir si le lien est ouvert</b> : avec un compte, vous voyez les clics jour par jour. Le guide <a href="{R}guides/suivre-les-clics-d-un-lien/">pour suivre les clics d'un lien</a> explique comment les lire.</li>
</ul>

<h2>Vous êtes partenaire Amazon ? Lisez ceci</h2>
<p>Si vous gagnez des commissions avec le programme Partenaires d'Amazon, vos liens contiennent votre identifiant (le paramètre <b>tag=</b>). Ces liens obéissent à des règles strictes : Amazon demande qu'un lien affilié reste clairement identifiable comme un lien Amazon et fournit son propre outil de raccourcissement dans la barre Partenaires.</p>
<p class="attention"><b>N'utilisez pas Hoplien, ni aucun raccourcisseur externe, pour vos liens affiliés Amazon.</b> Servez-vous du lien court fourni par la barre Partenaires (amzn.to) et indiquez toujours qu'il s'agit d'un lien affilié. Un compte partenaire suspendu, c'est toutes vos commissions perdues.</p>
<p>Pour vos liens Amazon ordinaires, sans identifiant de partenaire, Hoplien convient parfaitement.</p>

<h2>Les erreurs à éviter</h2>
<ul>
<li><b>Copier le lien d'une page de résultats</b> au lieu de la fiche produit : la personne tombe sur une liste, pas sur l'article.</li>
<li><b>Garder un lien de panier</b> ou de compte : il ne marche que pour vous.</li>
<li><b>Raccourcir un lien déjà raccourci</b> (amzn.eu, amzn.to) : collez l'adresse complète de la fiche. Hoplien refuse les liens déjà raccourcis, une technique courante des arnaques.</li>
<li><b>Oublier de tester</b> : ouvrez toujours votre lien court en navigation privée avant de l'envoyer.</li>
</ul>
""",
faq=[
("Comment raccourcir un lien Amazon gratuitement ?", "Collez le lien de la fiche produit sur hoplien.fr et cliquez sur Raccourcir : vous obtenez un lien court du type hoplien.fr/ab3k9, sans compte. Vous pouvez aussi garder seulement amazon.fr/dp/ suivi du code produit à 10 caractères."),
("Qu'est-ce que l'ASIN d'un produit Amazon ?", "C'est le code de 10 lettres et chiffres qui identifie un produit sur Amazon. Il se trouve dans l'adresse juste après /dp/, et dans la section Informations sur le produit de la fiche."),
("Le lien court change-t-il le prix du produit ?", "Non. Le lien court mène exactement à la même fiche produit, au même prix. Il ne fait que remplacer une adresse longue par une adresse courte."),
("Puis-je raccourcir mes liens affiliés Amazon avec Hoplien ?", "Non. Le programme Partenaires d'Amazon encadre strictement ses liens affiliés. Utilisez le raccourcisseur fourni par la barre Partenaires et signalez le lien comme affilié."),
("Le lien amzn.eu de l'application suffit-il ?", "Il est court et fonctionne, mais il ne dit rien du produit. Pour un message à des proches ou à des clients, un lien avec un nom parlant inspire plus confiance."),
("Comment savoir si quelqu'un a ouvert mon lien Amazon ?", "Créez le lien en étant connecté à votre compte Hoplien gratuit : le nombre de clics s'affiche jour par jour dans Mon compte, sans enregistrer l'identité des personnes."),
],
liees=["nom-personnalise-pour-un-lien", "raccourcir-un-lien-pour-un-sms", "creer-un-qr-code-gratuit"],
)

R["creer-un-qr-code-gratuit"] = dict(
titre="Créer un QR code gratuit, sans limite et sans expiration",
desc="Créer un QR code gratuit qui n'expire pas : la méthode en 3 étapes, la bonne taille d'impression, les pièges des générateurs et comment compter les scans.",
chapo="Beaucoup de générateurs de QR codes « gratuits » cessent de fonctionner au bout de quelques semaines, sauf abonnement. Voici comment créer un QR code vraiment gratuit, qui dure, et l'imprimer correctement.",
corps="""
<h2>Comment fonctionne un QR code</h2>
<p>Un QR code est simplement une adresse web dessinée en petits carrés. Le téléphone qui le scanne lit l'adresse et propose de l'ouvrir. Il existe deux grandes familles :</p>
<ul>
<li><b>Le QR code statique</b> contient directement l'adresse de votre page. Il ne passe par personne, mais si l'adresse est longue, le dessin devient dense et difficile à scanner. Et si la page change d'adresse, il faut réimprimer.</li>
<li><b>Le QR code dynamique</b> contient une adresse courte qui redirige vers votre page. Le dessin est plus simple, donc plus facile à lire, et le service peut compter les scans. Mais il dépend du service qui fait la redirection.</li>
</ul>
<p>C'est là que se cache le piège : la plupart des sites de QR codes « gratuits » créent un QR code dynamique, puis coupent la redirection à la fin d'un essai gratuit. Votre affiche ou votre menu imprimé mène alors vers une page qui demande de payer.</p>

<h2>Créer un QR code gratuit avec Hoplien, en 3 étapes</h2>
<ol class="pas">
<li><b>Collez votre lien</b> dans la case de la <a href="{R}">page d'accueil de Hoplien</a> et cliquez sur Raccourcir.</li>
<li><b>Cliquez sur QR code</b> sous le lien court obtenu : le QR code s'affiche.</li>
<li><b>Téléchargez-le</b> en image PNG, prête à glisser dans un document, une affiche ou une carte de visite.</li>
</ol>
<p>Le QR code contient l'adresse courte hoplien.fr/... : il est simple, donc facile à scanner même petit. Il n'expire pas, n'est jamais transformé en page de paiement, et il est gratuit sans limite de nombre.</p>
<p class="astuce"><b>Avec un compte gratuit</b>, vous retrouvez tous vos liens et leurs QR codes dans <a href="{R}compte/">Mon compte</a>, avec le nombre de scans jour par jour. Pratique pour savoir si une affiche est vue.</p>

<h2>Quelle taille pour imprimer un QR code ?</h2>
<p>La règle la plus utilisée : le côté du QR code doit faire au moins <b>un dixième de la distance de scan</b>. Quelqu'un qui scanne à 50 cm a besoin d'un QR code de 5 cm.</p>
<table class="tab">
<thead><tr><th>Support</th><th>Distance de scan</th><th>Taille conseillée</th></tr></thead>
<tbody>
<tr><td>Carte de visite, étiquette</td><td>20 à 30 cm</td><td>2 à 2,5 cm</td></tr>
<tr><td>Flyer, menu de table</td><td>30 à 40 cm</td><td>3 à 4 cm</td></tr>
<tr><td>Affiche A4 sur un mur</td><td>50 cm à 1 m</td><td>5 à 10 cm</td></tr>
<tr><td>Affiche A3, vitrine</td><td>1 à 2 m</td><td>10 à 20 cm</td></tr>
<tr><td>Panneau, bâche</td><td>3 m et plus</td><td>30 cm et plus</td></tr>
</tbody>
</table>
<p>Gardez aussi une <b>marge blanche</b> d'au moins 4 petits carrés tout autour : sans elle, beaucoup de téléphones n'arrivent pas à détecter le code.</p>

<h2>Les règles d'un QR code qui se scanne du premier coup</h2>
<ul>
<li><b>Du contraste</b> : foncé sur fond clair. Un QR code clair sur fond foncé, ou gris sur gris, échoue souvent.</li>
<li><b>Pas de déformation</b> : ne l'étirez pas, gardez-le carré.</li>
<li><b>Une surface plane</b> : évitez les plis, les angles de boîte et les reflets d'une plastification brillante.</li>
<li><b>Une phrase d'appel</b> : « Scannez pour voir le menu » fait plus scanner qu'un carré seul.</li>
<li><b>Le lien écrit en dessous</b> : hoplien.fr/menu-midi, pour ceux qui ne scannent pas. Avec un <a href="{R}guides/nom-personnalise-pour-un-lien/">nom personnalisé</a>, il se tape facilement.</li>
<li><b>Un test avant d'imprimer en série</b> : scannez avec deux téléphones différents, à la bonne distance.</li>
</ul>

<h2>Idées d'utilisation</h2>
<ul>
<li><b>Restaurant</b> : la carte sur les tables. Notre guide du <a href="{R}guides/qr-code-menu-restaurant/">QR code pour menu de restaurant</a> détaille la méthode.</li>
<li><b>Commerce</b> : récolter des avis clients avec un <a href="{R}guides/qr-code-avis-google/">QR code vers votre fiche Google</a>.</li>
<li><b>Événement</b> : programme, inscription, formulaire (voir <a href="{R}guides/raccourcir-un-lien-google-forms-drive/">raccourcir un lien Google Forms</a>).</li>
<li><b>Contact</b> : une conversation WhatsApp ouverte en un scan (voir <a href="{R}guides/raccourcir-un-lien-whatsapp/">le lien WhatsApp</a>).</li>
<li><b>CV</b> : un QR code vers votre portfolio ou votre profil, en bas de page.</li>
</ul>

<h2>Sécurité : rassurer ceux qui scannent</h2>
<p>Les faux QR codes collés par-dessus les vrais (sur des parcmètres, par exemple) ont rendu les gens prudents. Quand on scanne un QR code Hoplien, une page de 5 secondes montre le nom du site de destination et son adresse complète avant d'y aller, sans publicité. Et chaque lien est vérifié contre les sites dangereux. Pour aller plus loin, lisez <a href="{R}guides/verifier-un-lien-raccourci/">comment vérifier un lien raccourci</a>.</p>
""",
faq=[
("Un QR code Hoplien expire-t-il ?", "Non. Le QR code mène vers un lien court qui reste actif, sans abonnement ni date limite. Il ne sera désactivé que s'il mène vers un site dangereux ou frauduleux."),
("Combien de QR codes puis-je créer gratuitement ?", "Autant que nécessaire pour un usage normal : il n'y a pas de quota mensuel. Chaque lien raccourci peut donner son QR code."),
("Puis-je savoir combien de personnes ont scanné mon QR code ?", "Oui, si vous créez le lien en étant connecté à votre compte Hoplien gratuit. Chaque scan compte comme un clic, visible jour par jour dans Mon compte."),
("Quelle taille minimum pour un QR code imprimé ?", "Environ 2 cm de côté pour une carte de visite. Plus généralement, comptez un dixième de la distance à laquelle on le scanne, avec une marge blanche autour."),
("Puis-je changer la destination d'un QR code déjà imprimé ?", "Pas pour l'instant avec l'offre gratuite : le lien court mène toujours à la même page. Choisissez une adresse stable avant d'imprimer, par exemple la page d'accueil de votre menu plutôt qu'un fichier daté."),
("Faut-il une application pour scanner ?", "Non. L'appareil photo des téléphones récents, sur iPhone comme sur Android, lit les QR codes directement."),
],
liees=["qr-code-menu-restaurant", "qr-code-avis-google", "suivre-les-clics-d-un-lien"],
)

R["alternative-francaise-a-bitly"] = dict(
titre="Alternative à Bitly gratuite et française : comparatif",
desc="Bitly gratuit limité à 5 liens par mois avec une page de pub ? Comparatif honnête avec Hoplien, alternative française gratuite et sans compte, et comment changer.",
chapo="Bitly est le raccourcisseur le plus connu, mais son offre gratuite s'est beaucoup réduite. Voici ce qu'il fait bien, ce qui coince pour un usage courant, et ce qu'apporte une alternative française et gratuite.",
corps="""
<h2>Ce que Bitly fait bien</h2>
<p>Soyons justes : Bitly est un outil solide. Il est fiable, connu dans le monde entier, et son offre payante va loin :</p>
<ul>
<li>des statistiques détaillées par pays, par appareil et par source ;</li>
<li>des liens sur votre propre nom de domaine ;</li>
<li>le travail en équipe, avec des droits par utilisateur ;</li>
<li>des intégrations avec de nombreux outils marketing.</li>
</ul>
<p>Pour une grande entreprise qui gère des milliers de liens et des campagnes internationales, c'est une référence.</p>

<h2>Ce qui coince pour un usage courant</h2>
<ul>
<li><b>Une offre gratuite très limitée</b> : 5 liens et 2 QR codes par mois, puis il faut passer à un abonnement. La première offre payante est facturée à l'année.</li>
<li><b>Une page de pub avant la redirection</b> : selon l'aide de Bitly, les personnes qui cliquent sur un lien gratuit voient d'abord une page avec une publicité.</li>
<li><b>Un compte obligatoire</b>, même pour raccourcir un seul lien.</li>
<li><b>Un site et une aide en anglais.</b></li>
<li><b>Des QR codes liés à l'abonnement</b> : à vérifier avant de les imprimer.</li>
</ul>
<p>Pour envoyer un lien à vos clients, mettre un QR code sur un menu ou partager une page dans un groupe, cela fait beaucoup de contraintes.</p>

<h2>Bitly et Hoplien côte à côte</h2>
<table class="tab">
<thead><tr><th></th><th>Bitly (gratuit)</th><th>Hoplien</th></tr></thead>
<tbody>
<tr><td>Raccourcir sans compte</td><td>Non</td><td>Oui</td></tr>
<tr><td>Nombre de liens</td><td>5 par mois</td><td>Usage normal sans limite</td></tr>
<tr><td>QR code</td><td>2 par mois</td><td>Gratuit, sans expiration</td></tr>
<tr><td>Nom personnalisé</td><td>3 par mois</td><td>Gratuit avec un compte</td></tr>
<tr><td>Page avant la redirection</td><td>Avec publicité</td><td>Aperçu de 5 secondes, sans pub</td></tr>
<tr><td>Clics jour par jour</td><td>Oui</td><td>Oui, avec un compte</td></tr>
<tr><td>Vérification anti-arnaque</td><td>Oui</td><td>Oui, avec signalement public</td></tr>
<tr><td>Langue</td><td>Anglais</td><td>Français</td></tr>
<tr><td>Domaine à votre marque</td><td>Payant</td><td>Pas encore disponible</td></tr>
</tbody>
</table>
<p class="petit-txt">Offre gratuite de Bitly relevée fin novembre 2026. Elle change régulièrement : vérifiez les conditions du moment sur leur site.</p>

<h2>Ce que change Hoplien</h2>
<p>Hoplien fait une seule chose : rendre vos liens courts, propres et dignes de confiance.</p>
<ul>
<li><b>Pas besoin de compte</b> pour raccourcir un lien : vous collez, c'est fait.</li>
<li><b>Aucune pub</b> : juste un aperçu de 5 secondes qui montre où mène le lien, avec un bouton pour y aller tout de suite. C'est ce qui rassure les gens qui hésitent à cliquer sur un lien court.</li>
<li><b>Des liens vérifiés</b> : les sites dangereux, les traceurs d'adresse IP et les liens déjà raccourcis sont refusés, et chacun peut <a href="{R}signaler/">signaler un lien</a>.</li>
<li><b>Des QR codes gratuits</b> qui n'expirent pas (voir <a href="{R}guides/creer-un-qr-code-gratuit/">créer un QR code gratuit</a>).</li>
<li><b>Un compte sans mot de passe</b> : un e-mail, un code à 6 chiffres, et vous retrouvez vos liens avec leurs clics.</li>
<li><b>Des données en Europe</b>, et aucune adresse IP des visiteurs enregistrée.</li>
<li><b>Hoplien dans votre IA</b> : raccourcissez un lien depuis Claude, ChatGPT ou Le Chat grâce au <a href="{R}ia/">connecteur Hoplien</a>.</li>
</ul>

<h2>Ce que Hoplien ne fait pas encore</h2>
<p>Pas de domaine à votre marque, pas de travail en équipe, pas de statistiques par pays ou par appareil. Si vous en avez besoin, une offre professionnelle comme celle de Bitly reste plus adaptée.</p>
<p>Pour les usages du quotidien (réseaux sociaux, messages, affiches, CV, liens envoyés aux clients), le lien court classique avec ses clics jour par jour suffit largement.</p>

<h2>Quel outil pour quel profil ?</h2>
<table class="tab">
<thead><tr><th>Votre profil</th><th>Le plus adapté</th></tr></thead>
<tbody>
<tr><td>Particulier, quelques liens par semaine</td><td>Hoplien</td></tr>
<tr><td>Commerçant, restaurant, association</td><td>Hoplien (QR codes sans limite)</td></tr>
<tr><td>Créateur de contenu, lien en bio</td><td>Hoplien, avec un lien par réseau</td></tr>
<tr><td>Équipe marketing, domaine à la marque</td><td>Bitly payant ou équivalent</td></tr>
<tr><td>Grande entreprise, milliers de liens</td><td>Bitly payant ou équivalent</td></tr>
</tbody>
</table>
<p>Pour voir les autres options, consultez notre <a href="{R}guides/meilleur-raccourcisseur-de-lien-gratuit/">comparatif des raccourcisseurs gratuits</a>.</p>

<h2>Passer de Bitly à Hoplien sans rien casser</h2>
<ol class="pas">
<li><b>Gardez vos anciens liens Bitly</b> là où ils sont déjà imprimés ou publiés : ils continuent de fonctionner chez Bitly.</li>
<li><b>Créez un compte Hoplien gratuit</b> pour retrouver tous vos nouveaux liens au même endroit.</li>
<li><b>Recréez les liens que vous partagez souvent</b> avec un nom parlant, par exemple hoplien.fr/menu-midi. Le guide <a href="{R}guides/nom-personnalise-pour-un-lien/">pour choisir un nom de lien</a> aide à bien les nommer.</li>
<li><b>Collez toujours l'adresse d'origine</b>, pas le lien bit.ly : Hoplien refuse les liens déjà raccourcis.</li>
</ol>
""",
faq=[
("Quelle est la meilleure alternative gratuite à Bitly ?", "Pour un usage courant en France, Hoplien : raccourcissement sans compte, QR codes gratuits sans expiration, aucune pub devant les liens, et un site en français. Pour des besoins d'équipe ou de domaine personnalisé, une offre payante reste plus adaptée."),
("Combien de liens gratuits propose Bitly ?", "D'après son offre relevée fin novembre 2026, 5 liens et 2 QR codes par mois sur le plan gratuit. Ces conditions changent souvent, vérifiez-les sur le site de Bitly."),
("Mes liens Bitly continuent-ils de marcher si je change ?", "Oui, ils restent gérés par Bitly. Vous pouvez créer vos nouveaux liens sur Hoplien sans toucher aux anciens."),
("Hoplien affiche-t-il de la publicité ?", "Non. La page de 5 secondes affiche seulement le site de destination et son adresse complète, avec un bouton pour y aller tout de suite."),
("Puis-je raccourcir un lien bit.ly avec Hoplien ?", "Non. Hoplien refuse les liens déjà raccourcis, car enchaîner les raccourcisseurs sert souvent à cacher une arnaque. Collez directement l'adresse d'origine."),
("Hoplien propose-t-il des statistiques comme Bitly ?", "Hoplien affiche le nombre de clics par jour pour chaque lien, avec un compte gratuit. Il ne collecte volontairement ni pays ni appareil, pour ne garder aucune donnée sur vos visiteurs."),
],
liees=["meilleur-raccourcisseur-de-lien-gratuit", "alternative-a-tinyurl", "raccourcisseur-de-lien-francais"],
)

R["verifier-un-lien-raccourci"] = dict(
titre="Vérifier un lien raccourci avant de cliquer",
desc="Comment savoir où mène un lien raccourci avant de cliquer : les signes d'arnaque, les outils pour voir la destination et les bons réflexes contre le phishing.",
chapo="Un lien court cache sa destination. C'est pratique, et c'est exactement ce qu'aiment les escrocs. Voici comment savoir où mène un lien avant de cliquer, et repérer une arnaque en quelques secondes.",
corps="""
<h2>Pourquoi les liens courts servent aux arnaques</h2>
<p>Un lien raccourci remplace une adresse longue par quelques caractères. Le problème : on ne voit plus le site de destination. Un faux site de colis, de banque ou d'impôts peut se cacher derrière un lien court parfaitement banal.</p>
<p>Les tentatives de hameçonnage (phishing) par SMS et par e-mail utilisent beaucoup ce procédé : un message urgent, un lien court, une page qui imite un site connu et vous demande vos identifiants ou votre carte bancaire.</p>

<h2>Les signes qui doivent vous alerter</h2>
<ul>
<li><b>L'urgence</b> : « Votre colis sera renvoyé sous 24 h », « Votre compte va être bloqué ».</li>
<li><b>Un petit montant à payer</b> : frais de livraison, amende, renouvellement de carte Vitale.</li>
<li><b>Un expéditeur inconnu</b> ou un numéro qui ne correspond pas à l'organisme.</li>
<li><b>Des fautes</b> ou des tournures étranges.</li>
<li><b>Un lien court dans un message officiel</b> : les administrations et les banques n'envoient en principe pas leurs démarches par lien raccourci.</li>
<li><b>Plusieurs raccourcisseurs enchaînés</b> : un lien court qui mène vers un autre lien court sert presque toujours à brouiller les pistes.</li>
</ul>
<p class="attention"><b>Règle d'or :</b> si un message vous demande de payer ou de vous connecter, n'utilisez pas le lien. Ouvrez vous-même le site ou l'application de l'organisme, en tapant son adresse.</p>

<h2>Voir la destination sans cliquer</h2>
<ol class="pas">
<li><b>Sur ordinateur</b> : survolez le lien avec la souris, sans cliquer. L'adresse s'affiche en bas du navigateur ou dans une bulle. Pour un lien court, vous ne verrez que le raccourcisseur, passez à l'étape suivante.</li>
<li><b>Sur téléphone</b> : faites un appui long sur le lien. Un aperçu s'ouvre souvent avec l'adresse, sans charger vraiment la page. Ne touchez pas l'aperçu.</li>
<li><b>Utilisez un outil d'expansion de lien</b> : des sites gratuits affichent la destination finale d'un lien court sans l'ouvrir. Copiez le lien (appui long, Copier) et collez-le dans l'outil.</li>
<li><b>Ajoutez un caractère au lien</b> : certains raccourcisseurs affichent un aperçu si on ajoute un signe à la fin de l'adresse. Chez Hoplien, l'aperçu est affiché automatiquement à chaque clic.</li>
</ol>

<h2>Lire une adresse web correctement</h2>
<p>Une fois la destination connue, il faut savoir la lire. Le nom du site est la partie juste avant le premier <b>/</b> seul, en lisant de droite à gauche à partir de l'extension (.fr, .com...).</p>
<table class="tab">
<thead><tr><th>Adresse</th><th>Vrai site</th><th>Verdict</th></tr></thead>
<tbody>
<tr><td>impots.gouv.fr/accueil</td><td>impots.gouv.fr</td><td>Officiel</td></tr>
<tr><td>impots.gouv.fr.remboursement-info.com</td><td>remboursement-info.com</td><td>Arnaque</td></tr>
<tr><td>laposte-suivi-colis.net</td><td>laposte-suivi-colis.net</td><td>Arnaque probable</td></tr>
<tr><td>ameli.fr/assure</td><td>ameli.fr</td><td>Officiel</td></tr>
</tbody>
</table>
<p>Le nom d'une marque au début de l'adresse ne prouve rien : seul compte le domaine qui précède l'extension.</p>

<h2>Comment Hoplien protège ceux qui cliquent</h2>
<ul>
<li><b>Un aperçu à chaque clic</b> : pendant 5 secondes, la page affiche le nom du site de destination et son adresse complète, avant de rediriger. Un bouton permet d'y aller tout de suite. Aucune publicité.</li>
<li><b>Une vérification à la création</b> : les sites signalés comme dangereux, les traceurs d'adresse IP et les liens déjà raccourcis sont refusés.</li>
<li><b>Un blocage après coup</b> : un lien qui devient dangereux est bloqué, et le visiteur voit un avertissement au lieu d'arriver sur le site.</li>
<li><b>Un signalement ouvert à tous</b> : un lien hoplien.fr suspect ? <a href="{R}signaler/">Signalez-le</a>. Un lien signalé plusieurs fois est bloqué en attendant notre vérification.</li>
</ul>

<h2>Vous avez cliqué sur un lien douteux : que faire ?</h2>
<ol class="pas">
<li><b>Fermez la page</b> sans rien remplir.</li>
<li><b>Si vous avez saisi un mot de passe</b>, changez-le tout de suite, ainsi que sur les autres sites où vous l'utilisez.</li>
<li><b>Si vous avez donné votre carte bancaire</b>, appelez votre banque pour la faire opposer.</li>
<li><b>Signalez le message</b> : transférez les SMS frauduleux au 33700, et les sites d'arnaque sur la plateforme officielle de signalement des contenus illicites.</li>
<li><b>Si un fichier a été téléchargé</b>, ne l'ouvrez pas et supprimez-le.</li>
</ol>

<h2>Partager vos propres liens sans faire peur</h2>
<p>Vous envoyez des liens à des clients, des adhérents ou de la famille ? Un lien qui rassure se clique plus :</p>
<ul>
<li>un <a href="{R}guides/nom-personnalise-pour-un-lien/">nom personnalisé</a> qui dit ce qu'il contient (hoplien.fr/menu-noel plutôt que hoplien.fr/x7k2) ;</li>
<li>une phrase qui explique où mène le lien, dans le message ;</li>
<li>un raccourcisseur qui montre la destination avant d'y aller, comme Hoplien.</li>
</ul>
<p>Pour les SMS en particulier, lisez <a href="{R}guides/raccourcir-un-lien-pour-un-sms/">comment raccourcir un lien pour un SMS</a> sans ressembler à une arnaque.</p>
""",
faq=[
("Comment savoir où mène un lien raccourci ?", "Copiez-le sans l'ouvrir et collez-le dans un outil d'expansion de lien, qui affiche la destination finale. Sur Hoplien, chaque clic passe par une page de 5 secondes qui montre le site de destination avant d'y aller."),
("Un lien raccourci est-il dangereux ?", "Pas en soi : c'est un outil pratique. Le risque vient du fait qu'il cache la destination. Méfiez-vous surtout des liens courts reçus dans des messages urgents qui demandent de payer ou de se connecter."),
("Que faire si j'ai cliqué sur un lien d'arnaque ?", "Fermez la page sans rien saisir. Si vous avez donné un mot de passe, changez-le ; si vous avez donné votre carte, faites-la opposer par votre banque. Signalez le SMS au 33700."),
("Comment signaler un lien Hoplien frauduleux ?", "Utilisez la page Signaler un lien sur hoplien.fr. Un lien signalé plusieurs fois est bloqué automatiquement en attendant notre vérification."),
("Pourquoi Hoplien refuse-t-il les liens déjà raccourcis ?", "Enchaîner plusieurs raccourcisseurs sert surtout à cacher une destination douteuse. En les refusant, Hoplien garantit que l'aperçu montre la vraie destination."),
("Les banques envoient-elles des liens courts par SMS ?", "En principe non pour les opérations sensibles. En cas de doute, n'utilisez pas le lien et passez par l'application ou le site officiel de votre banque."),
],
liees=["raccourcir-un-lien-pour-un-sms", "alternative-francaise-a-bitly", "nom-personnalise-pour-un-lien"],
)
