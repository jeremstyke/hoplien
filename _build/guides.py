# Guides Hoplien. "date" = date de mise en ligne : un guide n'est publié qu'à partir de ce jour
# (règle de Jeremy : une page nouvelle par site et par jour au maximum, du lundi au vendredi).
# {R} = chemin relatif vers la racine du site. Chaque <h2> du corps alimente le sommaire.

GUIDES = [
{
 "slug": "raccourcir-un-lien-amazon",
 "date": "2026-11-27", "maj": "2026-11-27",
 "titre": "Raccourcir un lien Amazon : la méthode simple (et les pièges à éviter)",
 "court": "Raccourcir un lien Amazon",
 "desc": "Un lien Amazon fait souvent plus de 300 caractères. Voici comment le nettoyer et le raccourcir en quelques secondes, et ce qu'il faut savoir si vous êtes partenaire Amazon.",
 "chapo": "Vous voulez envoyer un produit Amazon à un proche, le mettre dans une story ou l'imprimer sur une affiche ? Le lien copié depuis votre navigateur traîne souvent des centaines de caractères inutiles. Bonne nouvelle : il se réduit à presque rien.",
 "corps": """
<h2>Pourquoi les liens Amazon sont si longs</h2>
<p>Quand vous arrivez sur une fiche produit depuis une recherche, Amazon ajoute à l'adresse tout ce qui lui sert à mesurer votre parcours : les mots tapés dans la barre de recherche, la position du produit dans les résultats, un identifiant de session, parfois la page d'origine. Résultat, un lien comme celui-ci :</p>
<p class="code">https://www.amazon.fr/Bouilloire-Electrique-Inox-1-7L/dp/B0CXYZ1234/ref=sr_1_5?crid=2KX8&amp;keywords=bouilloire+inox&amp;qid=1732712345&amp;sprefix=bouill%2Caps%2C98&amp;sr=8-5</p>
<p>Il fonctionne, mais il est illisible, il se coupe en deux dans un SMS et il révèle ce que vous avez cherché. Pire : dans certaines messageries, il s'affiche sur trois lignes et donne une impression de lien douteux.</p>

<h2>Étape 1 : garder seulement le code produit</h2>
<p>Tout ce qui compte dans un lien Amazon, c'est le code produit, appelé ASIN : 10 caractères qui suivent <b>/dp/</b> ou <b>/gp/product/</b>. Dans l'exemple ci-dessus, c'est <b>B0CXYZ1234</b>.</p>
<ol class="pas">
<li><b>Repérez /dp/ dans l'adresse.</b> Le bloc de 10 lettres et chiffres juste après est le code produit.</li>
<li><b>Écrivez l'adresse courte :</b> amazon.fr/dp/ suivi du code. Par exemple <b>amazon.fr/dp/B0CXYZ1234</b>.</li>
<li><b>Testez-la</b> dans votre navigateur : elle ouvre exactement la même fiche produit.</li>
</ol>
<div class="astuce"><p><b>Astuce sur téléphone.</b> Dans l'application Amazon, le bouton Partager donne déjà un lien plus court du type amzn.eu/d/xxxx. Il est pratique, mais il ne dit rien du produit et peut ressembler à un lien suspect pour quelqu'un qui ne le connaît pas.</p></div>

<h2>Étape 2 : le raccourcir avec Hoplien</h2>
<p>Inutile de nettoyer le lien à la main si vous êtes pressé : collez-le tel quel dans la case de <a href="{R}">la page d'accueil de Hoplien</a> et cliquez sur Raccourcir. Vous obtenez un lien du type <b>hoplien.fr/ab3k9</b>, prêt à copier.</p>
<ul>
<li><b>Avec un compte gratuit</b>, vous pouvez choisir un nom parlant : hoplien.fr/bouilloire-cuisine. Plus facile à dicter et à retenir.</li>
<li><b>Un QR code</b> est créé en un clic, pour une affiche ou une liste de cadeaux imprimée.</li>
<li><b>Pas de piège pour la personne qui clique</b> : elle voit pendant 10 secondes qu'elle va sur amazon.fr, avec un bouton pour y aller tout de suite.</li>
</ul>

<h2>Vous êtes partenaire Amazon ? Lisez ceci</h2>
<p>Si vous gagnez des commissions avec le programme Partenaires d'Amazon, vos liens contiennent un identifiant (le paramètre <b>tag=</b>). Ces liens obéissent à des règles strictes : Amazon demande qu'un lien affilié reste clairement identifiable comme un lien Amazon et réserve le raccourcissement à son propre outil.</p>
<div class="attention"><p><b>N'utilisez pas Hoplien, ni aucun raccourcisseur externe, pour vos liens affiliés.</b> Utilisez le raccourcisseur officiel amzn.to, proposé dans la barre SiteStripe quand vous êtes connecté à votre compte Partenaires. Un compte Partenaires peut être fermé pour un lien mal présenté, avec les commissions en attente.</p></div>
<p>Hoplien convient parfaitement pour les liens Amazon ordinaires, sans identifiant de partenaire : une idée cadeau envoyée à la famille, un produit conseillé à un collègue, une liste partagée dans un groupe.</p>

<h2>Les bons usages d'un lien Amazon court</h2>
<table class="tab"><thead><tr><th>Situation</th><th>Le plus pratique</th></tr></thead><tbody>
<tr><td>Envoyer un produit par SMS ou WhatsApp</td><td>Lien Hoplien avec un nom parlant</td></tr>
<tr><td>Liste de cadeaux imprimée</td><td>QR code Hoplien, un par produit</td></tr>
<tr><td>Story ou bio de réseau social</td><td>Lien Hoplien, pour suivre les clics</td></tr>
<tr><td>Lien affilié sur votre blog</td><td>amzn.to, l'outil officiel d'Amazon</td></tr>
</tbody></table>
<p>Vous organisez un échange de cadeaux en famille ? Le site <a href="https://qui-offre-a-qui.fr/?src=hoplien">Qui offre à qui</a> fait le tirage au sort et chacun peut y mettre sa liste d'envies.</p>
""",
 "faq": [
  ("Un lien Amazon raccourci est-il sûr ?", "Avec Hoplien, oui : la personne qui clique voit pendant 10 secondes qu'elle va sur amazon.fr avant d'y arriver. Méfiez-vous en revanche des liens courts reçus d'inconnus qui promettent une offre trop belle."),
  ("Le lien court expire-t-il ?", "Non. Le lien reste actif tant que le produit existe sur Amazon. Si le produit est retiré, la personne arrive sur une page Amazon indiquant qu'il n'est plus disponible."),
  ("Puis-je savoir combien de personnes ont cliqué ?", "Oui, avec un compte Hoplien gratuit : le nombre de clics s'affiche jour par jour pour chaque lien."),
 ],
 "liees": ["creer-un-qr-code-gratuit", "nom-personnalise-pour-un-lien", "suivre-les-clics-d-un-lien"],
},
{
 "slug": "creer-un-qr-code-gratuit",
 "date": "2026-11-27", "maj": "2026-11-27",
 "titre": "Créer un QR code gratuit qui ne s'arrête jamais (affiche, menu, carte de visite)",
 "court": "Créer un QR code gratuit",
 "desc": "Comment créer un QR code vraiment gratuit, sans abonnement caché ni QR code qui expire au bout de 14 jours, et comment bien l'imprimer sur une affiche, un menu ou une carte.",
 "chapo": "Beaucoup de générateurs proposent des QR codes « gratuits » qui cessent de fonctionner au bout de quelques jours, sauf à payer un abonnement. Votre affiche est imprimée, votre menu plastifié, et le code mène soudain vers une page de paiement. Voici comment l'éviter.",
 "corps": """
<h2>Le piège des QR codes « gratuits »</h2>
<p>Il existe deux sortes de QR codes. Le <b>QR code statique</b> contient directement l'adresse de destination : il ne dépend d'aucun service et fonctionne pour toujours, mais on ne peut plus rien changer une fois imprimé. Le <b>QR code dynamique</b> contient un lien court qui redirige vers votre page : on peut suivre les scans, mais il dépend du service qui gère ce lien.</p>
<p>Le piège est là : de nombreux sites offrent un QR code dynamique pendant une période d'essai, puis le désactivent si vous ne payez pas. Les scans mènent alors vers leur page commerciale, pas vers la vôtre.</p>
<div class="attention"><p><b>Avant de créer un QR code, cherchez les mots « essai », « période d'essai » ou « 14 jours »</b> sur le site du générateur. S'ils apparaissent, votre code risque de s'arrêter.</p></div>

<h2>Créer votre QR code avec Hoplien</h2>
<p>Avec Hoplien, le QR code mène à votre lien court, et le lien court ne s'arrête pas. Pas d'essai, pas d'abonnement, pas de compte obligatoire.</p>
<ol class="pas">
<li><b>Collez votre lien</b> dans la case de <a href="{R}">la page d'accueil</a> et cliquez sur Raccourcir.</li>
<li><b>Cliquez sur QR code</b> : il s'affiche aussitôt sous votre lien court.</li>
<li><b>Cliquez sur Télécharger</b> : vous obtenez une image PNG nette, prête à imprimer ou à glisser dans votre document.</li>
<li><b>Scannez-le avec votre téléphone</b> avant d'imprimer, pour vérifier qu'il mène au bon endroit.</li>
</ol>

<h2>Bien l'imprimer : les bonnes tailles</h2>
<p>Un QR code trop petit ou collé au bord d'un visuel sera difficile à scanner. Comptez au minimum :</p>
<table class="tab"><thead><tr><th>Support</th><th>Taille conseillée</th><th>Distance de scan</th></tr></thead><tbody>
<tr><td>Carte de visite</td><td>2 cm de côté</td><td>Tenue en main</td></tr>
<tr><td>Flyer, menu de table</td><td>2,5 à 3 cm</td><td>20 à 30 cm</td></tr>
<tr><td>Affiche A4 en vitrine</td><td>5 à 6 cm</td><td>Environ 50 cm</td></tr>
<tr><td>Affiche A3, kakémono</td><td>10 cm et plus</td><td>1 mètre et plus</td></tr>
</tbody></table>
<p>La règle simple : la taille du QR code doit faire au moins un dixième de la distance à laquelle on le scanne.</p>
<ul>
<li><b>Gardez une marge blanche</b> d'au moins 4 petits carrés tout autour du code.</li>
<li><b>Gardez un fort contraste</b> : code foncé sur fond clair. Les codes clairs sur fond sombre ne sont pas lus par tous les téléphones.</li>
<li><b>Ajoutez une phrase</b> sous le code : « Scannez pour voir le menu » ou « Scannez pour réserver ». Les gens scannent plus volontiers quand ils savent ce qu'ils vont trouver.</li>
</ul>

<h2>Savoir si votre QR code est scanné</h2>
<p>Chaque scan compte comme un clic sur votre lien court. Avec un <a href="{R}compte/">compte Hoplien gratuit</a>, vous voyez le nombre de scans jour par jour. Pratique pour savoir si l'affiche de la boulangerie marche mieux que celle de la mairie, ou si votre carte de visite est vraiment utilisée.</p>
<div class="astuce"><p><b>Astuce.</b> Créez un lien court différent pour chaque support, même s'ils mènent à la même page. Vous saurez précisément d'où viennent les visites.</p></div>

<h2>Idées d'usages</h2>
<ul>
<li><b>Restaurant</b> : menu, avis Google, réservation.</li>
<li><b>Commerçant</b> : page Facebook, horaires, carte de fidélité en ligne.</li>
<li><b>Association</b> : formulaire d'inscription, cagnotte, programme de la fête.</li>
<li><b>Particulier</b> : liste de naissance ou de mariage, photos d'un événement, lien de visio.</li>
<li><b>Candidat</b> : un QR code vers votre portfolio en bas de votre CV, que vous pouvez créer gratuitement sur <a href="https://pdfdemarches.fr/creer-un-cv/?src=hoplien">PDF Démarches</a>.</li>
</ul>
""",
 "faq": [
  ("Le QR code Hoplien expire-t-il ?", "Non. Il mène à votre lien court, qui reste actif sans limite de durée, sauf s'il pointe vers un site dangereux ou s'il est signalé comme une arnaque."),
  ("Faut-il un compte pour créer un QR code ?", "Non. Le compte gratuit sert seulement à choisir le nom de votre lien et à suivre le nombre de scans."),
  ("Puis-je mettre un logo au milieu du QR code ?", "Pas encore sur Hoplien. Le QR code est volontairement simple et très contrasté, pour être lu par tous les téléphones, même anciens."),
  ("Quel format pour l'imprimeur ?", "L'image PNG téléchargée est assez nette pour une impression jusqu'au format A4. Pour une très grande affiche, agrandissez-la sans lissage dans votre logiciel de mise en page."),
 ],
 "produits": [('Papier autocollant imprimable', 'Pour imprimer vos QR codes en étiquettes à coller sur un produit, un colis ou une vitrine.', 'papier autocollant a4 imprimable'), ('Étiqueteuse Bluetooth', 'Imprime des QR codes nets en quelques secondes depuis le téléphone, sans ordinateur.', 'étiqueteuse bluetooth qr code'), ('Présentoir A5 en plexiglas', 'Pour poser une affichette avec QR code sur un comptoir ou un stand.', 'présentoir a5 plexiglas'), ('Plastifieuse A4', "Protège les affiches et menus avec QR code des taches et de l'humidité.", 'plastifieuse a4')],
 "liees": ["nom-personnalise-pour-un-lien", "suivre-les-clics-d-un-lien", "raccourcir-un-lien-amazon"],
},
{
 "slug": "alternative-francaise-a-bitly",
 "date": "2026-11-27", "maj": "2026-11-28",
 "titre": "Une alternative française et gratuite à Bitly : comparatif honnête",
 "court": "Alternative française à Bitly",
 "desc": "L'offre gratuite de Bitly est devenue très limitée. Comparatif clair entre Bitly et Hoplien, raccourcisseur français gratuit, pour choisir selon votre usage.",
 "chapo": "Bitly est le raccourcisseur le plus connu au monde. Mais son offre gratuite s'est réduite au fil des années, tout se passe en anglais et les fonctions utiles sont payantes. Si vous cherchez une solution simple, en français, voici une comparaison sans détour.",
 "corps": """
<h2>Ce que Bitly fait bien</h2>
<p>Soyons justes : Bitly est un outil solide. Il est fiable, connu, et son offre payante va loin : statistiques détaillées par pays et par appareil, noms de domaine à votre marque, travail en équipe, intégrations avec des outils marketing. Pour une grande entreprise qui gère des milliers de liens, c'est une référence.</p>

<h2>Ce qui coince pour un usage courant</h2>
<ul>
<li><b>Une offre gratuite très limitée</b> : 5 liens et 2 QR codes par mois, puis il faut passer à un abonnement. La première offre payante est facturée à l'année.</li>
<li><b>Une page de pub avant la redirection</b> : selon l'aide de Bitly, les personnes qui cliquent sur un lien gratuit voient d'abord une page avec une publicité.</li>
<li><b>Un compte obligatoire</b>, même pour raccourcir un seul lien.</li>
<li><b>Un site et une aide en anglais</b>.</li>
<li><b>Des QR codes liés à l'abonnement</b> : à vérifier avant de les imprimer.</li>
</ul>
<p>Pour envoyer un lien à vos clients, mettre un QR code sur un menu ou partager une page dans un groupe, c'est beaucoup de contraintes.</p>

<h2>Bitly et Hoplien côte à côte</h2>
<table class="tab"><thead><tr><th></th><th>Bitly (gratuit)</th><th>Hoplien</th></tr></thead><tbody>
<tr><td>Raccourcir sans compte</td><td>Non</td><td>Oui</td></tr>
<tr><td>Nombre de liens</td><td>5 par mois</td><td>Usage normal sans limite</td></tr>
<tr><td>QR code</td><td>2 par mois</td><td>Gratuit, sans expiration</td></tr>
<tr><td>Nom personnalisé</td><td>3 par mois</td><td>Gratuit avec un compte</td></tr>
<tr><td>Page avant la redirection</td><td>Avec publicité</td><td>Aperçu de 10 secondes, sans pub</td></tr>
<tr><td>Clics jour par jour</td><td>Oui</td><td>Oui, avec un compte</td></tr>
<tr><td>Langue</td><td>Anglais</td><td>Français</td></tr>
<tr><td>Domaine à votre marque</td><td>Payant</td><td>Pas encore disponible</td></tr>
</tbody></table>
<p class="petit-txt">Offre gratuite de Bitly relevée fin novembre 2026. Elle change régulièrement : vérifiez les conditions du moment sur leur site.</p>

<h2>Ce qui change avec Hoplien</h2>
<p>Hoplien fait une seule chose : rendre vos liens courts, propres et dignes de confiance.</p>
<ul>
<li><b>Pas besoin de compte</b> pour raccourcir un lien : vous collez, c'est fait.</li>
<li><b>Aucune pub</b> : juste un aperçu de 10 secondes qui montre où mène le lien, avec un bouton pour y aller tout de suite. C'est ce qui rassure les gens qui hésitent à cliquer sur un lien court.</li>
<li><b>Des liens vérifiés</b> : les sites dangereux, les traceurs d'adresse IP et les liens déjà raccourcis sont refusés, et chacun peut <a href="{R}signaler/">signaler un lien</a>.</li>
<li><b>Des données en Europe</b>, et aucune adresse IP des visiteurs enregistrée.</li>
</ul>

<h2>Ce que Hoplien ne fait pas encore</h2>
<p>Pas de domaine à votre marque, pas de travail en équipe, pas de statistiques par pays. Si vous en avez besoin, une offre professionnelle comme celle de Bitly reste plus adaptée. Pour les usages du quotidien (réseaux sociaux, messages, affiches, CV, liens envoyés aux clients), le lien court classique avec ses clics jour par jour suffit largement.</p>

<h2>Passer de Bitly à Hoplien</h2>
<ol class="pas">
<li><b>Gardez vos anciens liens Bitly</b> là où ils sont déjà imprimés : ils continuent de fonctionner chez Bitly.</li>
<li><b>Créez un <a href="{R}compte/">compte Hoplien gratuit</a></b> pour retrouver tous vos nouveaux liens au même endroit.</li>
<li><b>Recréez les liens que vous partagez souvent</b> avec un nom parlant, par exemple hoplien.fr/menu-midi.</li>
</ol>
""",
 "faq": [
  ("Hoplien est-il vraiment gratuit ?", "Oui. Raccourcir un lien, créer un QR code, choisir un nom personnalisé et suivre les clics sont gratuits. Il n'y a pas d'essai limité dans le temps."),
  ("Mes liens Bitly continueront-ils de marcher ?", "Oui, tant que Bitly les garde actifs. Hoplien ne touche pas à vos anciens liens."),
  ("Qui est derrière Hoplien ?", "Un développeur indépendant français, qui édite aussi le créateur de CV gratuit CVLibre. Contact : contact@hoplien.fr."),
 ],
 "liees": ["nom-personnalise-pour-un-lien", "verifier-un-lien-raccourci", "creer-un-qr-code-gratuit"],
},
{
 "slug": "verifier-un-lien-raccourci",
 "date": "2026-11-28", "maj": "2026-11-28",
 "titre": "Comment savoir où mène un lien raccourci avant de cliquer",
 "court": "Vérifier un lien raccourci",
 "desc": "Un lien court reçu par SMS ou sur les réseaux peut cacher une arnaque. 5 méthodes simples pour voir où il mène avant de cliquer, et les signes qui doivent vous alerter.",
 "chapo": "« Votre colis est bloqué, cliquez ici. » Les arnaques par SMS et par message utilisent souvent des liens raccourcis, justement parce qu'ils cachent la vraie destination. Voici comment savoir où mène un lien avant de cliquer.",
 "corps": """
<h2>Pourquoi les escrocs aiment les liens courts</h2>
<p>Un lien raccourci remplace une adresse par une suite de lettres sans signification. C'est pratique pour partager, mais c'est aussi idéal pour masquer un faux site de banque, de livraison ou d'impôts. La personne ne voit pas l'adresse réelle avant d'y être.</p>
<p>Un lien court n'est pas dangereux en soi : il est utilisé tous les jours par des commerçants, des associations et des administrations. Mais il mérite un réflexe de vérification quand il arrive d'un expéditeur inconnu.</p>

<h2>5 façons de voir la destination sans cliquer</h2>
<ol class="pas">
<li><b>Appui long sur téléphone.</b> Sur iPhone comme sur Android, laissez le doigt appuyé sur le lien sans le lâcher : un aperçu ou l'adresse complète s'affiche. Relâchez en dehors pour ne pas l'ouvrir.</li>
<li><b>Survol à la souris sur ordinateur.</b> Passez la souris sur le lien sans cliquer : l'adresse réelle apparaît en bas à gauche du navigateur.</li>
<li><b>L'aperçu du raccourcisseur.</b> Certains services montrent la destination avant de rediriger. C'est le cas de Hoplien : chaque lien hoplien.fr affiche pendant 10 secondes le site de destination et son adresse complète, avec un bouton pour rester sur la page.</li>
<li><b>Un vérificateur de liens.</b> Des outils gratuits en ligne déplient un lien court et indiquent l'adresse finale, sans que vous visitiez le site.</li>
<li><b>Demander à l'expéditeur.</b> Si le message vient d'un proche au ton inhabituel, appelez-le. Les comptes piratés envoient souvent des liens à tous leurs contacts.</li>
</ol>

<h2>Les signes qui doivent vous alerter</h2>
<table class="tab"><thead><tr><th>Signe</th><th>Pourquoi c'est suspect</th></tr></thead><tbody>
<tr><td>Un message urgent : colis bloqué, compte suspendu, amende</td><td>L'urgence empêche de réfléchir</td></tr>
<tr><td>Une adresse qui imite un nom connu : ameli-remboursement.info</td><td>Les vrais sites utilisent leur domaine officiel</td></tr>
<tr><td>Un lien court qui en cache un autre</td><td>Deux redirections, c'est souvent pour brouiller les pistes</td></tr>
<tr><td>Une demande de carte bancaire pour « quelques centimes de frais »</td><td>C'est le scénario type des faux sites de livraison</td></tr>
<tr><td>Un expéditeur inconnu qui vous tutoie</td><td>Les administrations et les banques ne le font pas</td></tr>
</tbody></table>
<div class="attention"><p><b>Règle d'or :</b> pour un colis, des impôts ou un remboursement, n'utilisez jamais le lien d'un SMS. Tapez vous-même l'adresse du site officiel ou ouvrez son application.</p></div>

<h2>Ce que fait Hoplien contre les arnaques</h2>
<p>Un raccourcisseur peut servir d'écran aux escrocs. Hoplien a été conçu pour l'éviter :</p>
<ul>
<li><b>Contrôle à la création</b> : les sites connus pour être dangereux, les traceurs d'adresse IP et les liens déjà raccourcis ailleurs sont refusés.</li>
<li><b>Aperçu obligatoire</b> : 10 secondes pour voir la destination réelle, sans pub.</li>
<li><b>Signalement ouvert à tous</b> : un lien signalé par plusieurs personnes est bloqué automatiquement, en attendant notre vérification. <a href="{R}signaler/">Signaler un lien</a>.</li>
</ul>

<h2>Vous avez cliqué sur un lien douteux ?</h2>
<ul>
<li><b>Vous n'avez rien saisi</b> : fermez la page. Le risque est faible sur un téléphone à jour.</li>
<li><b>Vous avez donné un mot de passe</b> : changez-le tout de suite, partout où vous l'utilisez.</li>
<li><b>Vous avez donné votre carte bancaire</b> : appelez votre banque ou faites opposition sans attendre.</li>
<li><b>Signalez le SMS frauduleux</b> en le transférant gratuitement au 33700, et les sites d'arnaque sur la plateforme officielle Pharos ou sur cybermalveillance.gouv.fr.</li>
</ul>
<div class="astuce"><p><b>Pour limiter les arnaques à la source</b>, utilisez une adresse e-mail temporaire quand un site vous demande votre e-mail sans raison valable. Vous pouvez en créer une en un clic sur <a href="https://adresse-temporaire.fr/?src=hoplien">Adresse-Temporaire.fr</a>.</p></div>
""",
 "faq": [
  ("Un lien hoplien.fr peut-il être dangereux ?", "Nous refusons les sites connus pour être dangereux et nous bloquons les liens signalés. Comme aucun contrôle n'est parfait, la page de 10 secondes vous montre toujours la destination réelle avant d'y aller : vous gardez la main."),
  ("Comment signaler un lien Hoplien frauduleux ?", "Sur la page Signaler un lien, collez le lien et indiquez le motif. Un lien signalé par plusieurs personnes est bloqué automatiquement."),
  ("Ouvrir un lien suffit-il à pirater un téléphone ?", "C'est rare sur un téléphone à jour. Le danger vient surtout de ce que l'on saisit ensuite : mot de passe, code reçu par SMS ou numéro de carte."),
 ],
 "liees": ["alternative-francaise-a-bitly", "raccourcir-un-lien-pour-un-sms", "suivre-les-clics-d-un-lien"],
},
{
 "slug": "raccourcir-un-lien-youtube",
 "date": "2026-11-28", "maj": "2026-11-28",
 "titre": "Raccourcir un lien YouTube (et le faire démarrer au bon moment)",
 "court": "Raccourcir un lien YouTube",
 "desc": "Comment obtenir un lien YouTube court, le faire démarrer à une minute précise et le partager proprement par message, sur une affiche ou dans une présentation.",
 "chapo": "Vous voulez partager une vidéo YouTube, ou juste le passage qui compte ? Entre le lien youtu.be, le minutage et le lien court personnalisé, voici les méthodes qui marchent à chaque fois.",
 "corps": """
<h2>Le lien court officiel youtu.be</h2>
<p>YouTube a son propre format court : <b>youtu.be/</b> suivi des 11 caractères qui identifient la vidéo. Pour l'obtenir :</p>
<ol class="pas">
<li><b>Ouvrez la vidéo</b> sur YouTube, dans l'application ou le navigateur.</li>
<li><b>Touchez Partager</b>, sous la vidéo.</li>
<li><b>Choisissez Copier le lien.</b> Vous obtenez une adresse du type youtu.be/dQw4w9WgXcQ, souvent suivie de <b>?si=</b> et d'une série de caractères.</li>
</ol>
<div class="astuce"><p><b>Le paramètre ?si=</b> sert à YouTube pour savoir qui a partagé la vidéo. Vous pouvez le supprimer : le lien fonctionne aussi bien sans, et il est plus court.</p></div>

<h2>Faire démarrer la vidéo à un moment précis</h2>
<p>Inutile d'écrire « avance jusqu'à 3 minutes 12 » : le lien peut le faire pour vous.</p>
<ul>
<li><b>Sur ordinateur</b> : mettez la vidéo en pause au bon moment, clic droit sur la vidéo, puis Copier l'URL de la vidéo à partir de cette séquence.</li>
<li><b>À la main</b> : ajoutez <b>?t=</b> suivi du nombre de secondes à la fin du lien youtu.be. Pour 3 minutes 12, cela donne <b>youtu.be/dQw4w9WgXcQ?t=192</b>.</li>
<li><b>Si le lien contient déjà un ?</b>, utilisez <b>&amp;t=192</b> à la place.</li>
</ul>

<h2>Pourquoi passer par Hoplien en plus</h2>
<p>Le lien youtu.be est court, mais il reste une suite de caractères impossible à dicter ou à retenir. Un lien Hoplien apporte trois choses :</p>
<table class="tab"><thead><tr><th>Besoin</th><th>youtu.be</th><th>Hoplien</th></tr></thead><tbody>
<tr><td>Nom lisible : hoplien.fr/tuto-velo</td><td>Non</td><td>Oui, avec un compte gratuit</td></tr>
<tr><td>Nombre de clics jour par jour</td><td>Seulement pour le propriétaire de la chaîne</td><td>Oui, pour n'importe quelle vidéo</td></tr>
<tr><td>QR code à imprimer</td><td>Non</td><td>Oui, en un clic</td></tr>
<tr><td>Changer de vidéo plus tard</td><td>Non</td><td>Recréez le lien avec le même nom</td></tr>
</tbody></table>
<ol class="pas">
<li><b>Copiez le lien de la vidéo</b>, avec le minutage si besoin.</li>
<li><b>Collez-le sur <a href="{R}">la page d'accueil de Hoplien</a></b>, choisissez un nom si vous êtes connecté, puis cliquez sur Raccourcir.</li>
<li><b>Partagez le lien ou téléchargez son QR code.</b></li>
</ol>

<h2>Idées d'usages</h2>
<ul>
<li><b>Professeurs et formateurs</b> : un QR code au tableau ou sur une fiche vers la vidéo du cours, au bon passage.</li>
<li><b>Commerçants</b> : la démonstration d'un produit sur l'étiquette en magasin.</li>
<li><b>Musiciens et associations</b> : le clip ou la vidéo du spectacle sur l'affiche.</li>
<li><b>Présentations</b> : un lien court lisible sur une diapositive, que le public peut taper sans erreur.</li>
<li><b>Famille</b> : la vidéo du mariage ou de l'anniversaire envoyée à tout le monde avec un nom facile.</li>
</ul>
""",
 "faq": [
  ("Le lien court ouvre-t-il l'application YouTube ?", "Oui. Après l'aperçu de 10 secondes, le téléphone ouvre la vidéo dans l'application YouTube si elle est installée, sinon dans le navigateur."),
  ("Le minutage ?t= fonctionne-t-il avec un lien raccourci ?", "Oui. Raccourcissez le lien qui contient déjà le minutage : la vidéo démarrera au bon moment."),
  ("Puis-je raccourcir un lien vers une playlist ou une chaîne ?", "Oui, tous les liens YouTube peuvent être raccourcis : vidéo, Short, playlist ou chaîne."),
 ],
 "liees": ["creer-un-qr-code-gratuit", "nom-personnalise-pour-un-lien", "lien-en-bio-instagram-tiktok"],
},
{
 "slug": "lien-en-bio-instagram-tiktok",
 "date": "2026-11-28", "maj": "2026-11-28",
 "titre": "Lien en bio Instagram et TikTok : le raccourcir et savoir qui clique",
 "court": "Lien en bio Instagram et TikTok",
 "desc": "Comment mettre un lien propre dans votre bio Instagram ou TikTok, le changer sans perdre vos abonnés en route et savoir combien de personnes cliquent vraiment.",
 "chapo": "Sur Instagram et TikTok, les liens écrits dans les légendes ne sont pas cliquables. Tout passe par la bio, et « lien en bio » est devenu une formule magique. Encore faut-il que ce lien soit propre, et que vous sachiez s'il sert.",
 "corps": """
<h2>Pourquoi un lien court dans votre bio</h2>
<ul>
<li><b>Il est lisible</b> : hoplien.fr/atelier-noel inspire plus confiance qu'une adresse de 120 caractères coupée par l'application.</li>
<li><b>Il se dit à l'oral</b> : en vidéo, vous pouvez prononcer votre lien, les gens le retiennent.</li>
<li><b>Il se mesure</b> : Instagram et TikTok donnent peu d'informations sur les clics de la bio, surtout pour les comptes personnels. Avec un compte Hoplien gratuit, vous voyez les clics jour par jour.</li>
<li><b>Il change de destination</b> facilement : nouvelle collection, nouvel événement, vous recréez simplement un lien.</li>
</ul>

<h2>Ajouter le lien sur Instagram</h2>
<ol class="pas">
<li><b>Créez votre lien court</b> sur <a href="{R}">Hoplien</a>, avec un nom parlant si vous êtes connecté.</li>
<li><b>Sur Instagram, ouvrez votre profil</b> puis touchez Modifier le profil.</li>
<li><b>Touchez Liens</b>, puis Ajouter un lien externe.</li>
<li><b>Collez votre lien Hoplien</b>, donnez-lui un titre, et enregistrez.</li>
</ol>
<div class="astuce"><p><b>Astuce.</b> Instagram accepte plusieurs liens en bio, mais n'en affiche qu'un en clair. Mettez en premier celui qui compte le plus.</p></div>

<h2>Ajouter le lien sur TikTok</h2>
<ol class="pas">
<li><b>Ouvrez votre profil</b> puis Modifier le profil.</li>
<li><b>Cherchez le champ Site web.</b> S'il n'apparaît pas, c'est que TikTok ne l'a pas encore ouvert à votre compte : selon le type de compte et le nombre d'abonnés, le lien en bio n'est pas toujours disponible. Un compte professionnel y a souvent accès plus tôt.</li>
<li><b>Collez votre lien Hoplien</b> et enregistrez.</li>
</ol>

<h2>Un lien par réseau pour savoir ce qui marche</h2>
<p>Créez un lien différent pour chaque endroit, même s'ils mènent tous à la même page :</p>
<table class="tab"><thead><tr><th>Endroit</th><th>Exemple de lien</th></tr></thead><tbody>
<tr><td>Bio Instagram</td><td>hoplien.fr/boutique-insta</td></tr>
<tr><td>Bio TikTok</td><td>hoplien.fr/boutique-tiktok</td></tr>
<tr><td>Story du jour</td><td>hoplien.fr/promo-samedi</td></tr>
<tr><td>Description YouTube</td><td>hoplien.fr/boutique-yt</td></tr>
</tbody></table>
<p>Au bout d'une semaine, votre <a href="{R}compte/">compte Hoplien</a> vous dit quel réseau vous amène vraiment du monde. C'est souvent une surprise.</p>

<h2>Les erreurs à éviter</h2>
<ul>
<li><b>Écrire le lien dans la légende</b> : il ne sera pas cliquable. Écrivez « lien en bio » et mettez-le dans la bio.</li>
<li><b>Changer de lien sans prévenir</b> : si vous avez annoncé hoplien.fr/concours dans une vidéo, gardez-le actif jusqu'à la fin du concours.</li>
<li><b>Empiler les redirections</b> : ne raccourcissez pas un lien déjà raccourci ailleurs. Hoplien le refuse d'ailleurs, car c'est une technique courante des arnaques.</li>
</ul>
""",
 "faq": [
  ("Combien de liens puis-je créer ?", "Autant que nécessaire pour un usage normal, gratuitement. Une limite par heure existe seulement pour bloquer les robots."),
  ("Instagram bloque-t-il les liens raccourcis ?", "Instagram peut bloquer des raccourcisseurs utilisés pour du spam. Hoplien refuse les sites dangereux et les liens déjà raccourcis, ce qui limite ce risque. Si un lien posait problème, écrivez-nous."),
  ("Puis-je voir d'où viennent les clics ?", "Hoplien compte les clics jour par jour, sans enregistrer l'identité ni l'adresse IP des visiteurs. Pour savoir d'où ils viennent, créez un lien par réseau."),
 ],
 "liees": ["suivre-les-clics-d-un-lien", "nom-personnalise-pour-un-lien", "raccourcir-un-lien-youtube"],
},
{
 "slug": "raccourcir-un-lien-pour-un-sms",
 "date": "2026-11-28", "maj": "2026-11-28",
 "titre": "Raccourcir un lien pour un SMS : gagner de la place et inspirer confiance",
 "court": "Raccourcir un lien pour un SMS",
 "desc": "Dans un SMS, chaque caractère compte et les liens douteux font fuir. Comment raccourcir un lien pour un SMS, éviter qu'il soit pris pour une arnaque et suivre les clics.",
 "chapo": "Rappel de rendez-vous, offre à vos clients, lien vers un formulaire : le SMS reste le message le plus lu. Mais un long lien le coupe en deux, et un lien bizarre le fait passer pour une arnaque. Voici comment bien faire.",
 "corps": """
<h2>Pourquoi la longueur compte dans un SMS</h2>
<p>Un SMS classique contient au maximum <b>160 caractères</b>. Dès qu'il contient un emoji ou certains caractères spéciaux, la limite tombe à <b>70 caractères</b>. Au-delà, le message est découpé en plusieurs SMS, ce qui coûte plus cher pour un envoi groupé et s'affiche parfois mal.</p>
<p>Un lien de site marchand fait facilement 100 caractères : il ne reste presque rien pour votre message. Un lien Hoplien en fait une vingtaine.</p>
<table class="tab"><thead><tr><th>Lien</th><th>Caractères</th></tr></thead><tbody>
<tr><td>https://www.ma-boutique.fr/collections/noel-2026/produits/coffret-cadeau?utm_source=sms</td><td>87</td></tr>
<tr><td>hoplien.fr/coffret-noel</td><td>23</td></tr>
<tr><td>hoplien.fr/ab3k9</td><td>16</td></tr>
</tbody></table>

<h2>Éviter que votre SMS passe pour une arnaque</h2>
<p>Les faux SMS de colis et d'amendes ont rendu tout le monde méfiant envers les liens. Quelques règles changent tout :</p>
<ul>
<li><b>Présentez-vous en premier</b> : « Boulangerie Martin : » au début du message.</li>
<li><b>Choisissez un nom de lien parlant</b> : hoplien.fr/rdv-martin rassure plus qu'une suite de lettres au hasard.</li>
<li><b>Pas d'urgence artificielle</b> : « dernière chance », « votre compte sera bloqué » sont les formules des escrocs.</li>
<li><b>Ne demandez jamais de données bancaires</b> par un lien envoyé par SMS.</li>
</ul>
<div class="astuce"><p><b>Ce qui rassure vos clients :</b> en cliquant sur un lien Hoplien, ils voient pendant 10 secondes le nom de votre site avant d'y arriver. Ils savent où ils vont.</p></div>

<h2>Créer le lien en 3 étapes</h2>
<ol class="pas">
<li><b>Connectez-vous à votre <a href="{R}compte/">compte Hoplien gratuit</a></b> pour pouvoir choisir le nom du lien.</li>
<li><b>Collez l'adresse de votre page</b> sur <a href="{R}">la page d'accueil</a>, écrivez un nom court dans la case Nom personnalisé, puis Raccourcir.</li>
<li><b>Copiez le lien</b> et collez-le à la fin de votre SMS. Envoyez-vous d'abord un test.</li>
</ol>

<h2>Modèles de SMS prêts à l'emploi</h2>
<div class="modeles">
<p><b>Rappel de rendez-vous</b><br>Cabinet Durand : rappel de votre RDV demain à 10h. Pour l'annuler ou le déplacer : hoplien.fr/rdv-durand</p>
<p><b>Offre client</b><br>Fleurs Lila : -15 % sur les compositions de Noël jusqu'à dimanche. Voir la sélection : hoplien.fr/noel-lila</p>
<p><b>Association</b><br>Club de foot de Villefranche : inscriptions ouvertes pour la saison. Formulaire : hoplien.fr/inscription-foot</p>
</div>
<p class="petit-txt">Pour un SMS commercial, pensez à ajouter la mention STOP pour permettre de se désinscrire, comme l'exige la réglementation.</p>

<h2>Savoir si vos SMS sont lus</h2>
<p>Les SMS n'indiquent pas qui les a ouverts. Le nombre de clics sur votre lien, lui, est un très bon indicateur. Dans votre compte, vous voyez les clics jour par jour : le pic juste après l'envoi vous dit si le message a fonctionné.</p>
""",
 "faq": [
  ("Un lien court fait-il passer mon SMS en spam ?", "Les opérateurs filtrent surtout les messages en masse au contenu suspect. Un lien Hoplien avec un nom clair, dans un message qui se présente, a toutes les chances de passer."),
  ("Le lien fonctionne-t-il sur tous les téléphones ?", "Oui. Le lien s'ouvre dans le navigateur du téléphone, sur iPhone comme sur Android."),
  ("Puis-je mettre un lien Hoplien dans un SMS automatique ?", "Oui. Créez le lien une fois et réutilisez-le dans tous vos messages : il ne change pas."),
 ],
 "liees": ["verifier-un-lien-raccourci", "nom-personnalise-pour-un-lien", "suivre-les-clics-d-un-lien"],
},
{
 "slug": "suivre-les-clics-d-un-lien",
 "date": "2026-11-28", "maj": "2026-11-28",
 "titre": "Suivre les clics d'un lien : savoir combien de personnes ont cliqué",
 "court": "Suivre les clics d'un lien",
 "desc": "Comment savoir combien de personnes ont cliqué sur un lien que vous avez partagé : sur un réseau social, dans un SMS, sur une affiche ou un CV. Gratuit et sans outil compliqué.",
 "chapo": "Vous avez partagé un lien sur Facebook, imprimé une affiche, envoyé un CV. Est-ce que quelqu'un a cliqué ? Sans outil, impossible de le savoir. Avec un lien court, la réponse s'affiche jour par jour.",
 "corps": """
<h2>Comment un lien court compte les clics</h2>
<p>Un lien court passe par un serveur avant d'envoyer la personne vers votre page. À ce moment-là, le service peut compter un clic. C'est ce qui permet de suivre n'importe quel lien, même vers un site qui ne vous appartient pas : une annonce Leboncoin, une vidéo, un document partagé, une page Amazon.</p>
<p>Sur Hoplien, nous comptons seulement <b>le nombre de clics par jour</b>. Nous n'enregistrons ni l'adresse IP ni l'identité des personnes qui cliquent. Vous savez si votre lien marche, sans espionner personne.</p>

<h2>Suivre un lien en 3 étapes</h2>
<ol class="pas">
<li><b>Créez un <a href="{R}compte/">compte Hoplien gratuit</a></b> avec votre adresse e-mail : vous recevez un code à 6 chiffres, sans mot de passe.</li>
<li><b>Raccourcissez votre lien</b> en étant connecté. Les liens créés avant sur le même appareil s'ajoutent tout seuls à votre compte.</li>
<li><b>Ouvrez Mon compte</b> : chaque lien affiche son total de clics et un petit graphique des 14 derniers jours.</li>
</ol>

<h2>Lire vos chiffres</h2>
<table class="tab"><thead><tr><th>Ce que vous voyez</th><th>Ce que ça veut dire</th></tr></thead><tbody>
<tr><td>Un pic le jour du partage, puis plus rien</td><td>Normal pour un post sur les réseaux : sa vie est courte</td></tr>
<tr><td>Quelques clics chaque jour, réguliers</td><td>Lien bien placé : bio, affiche, signature d'e-mail</td></tr>
<tr><td>Zéro clic après une semaine</td><td>Lien mal placé ou message pas assez clair</td></tr>
<tr><td>Des clics le week-end seulement</td><td>Affiche vue par des passants, commerce de loisirs</td></tr>
</tbody></table>

<h2>Comparer plusieurs canaux</h2>
<p>La vraie force du suivi, c'est la comparaison. Pour une même page, créez un lien par canal :</p>
<ul>
<li>hoplien.fr/salon-flyer pour les flyers distribués,</li>
<li>hoplien.fr/salon-facebook pour le post Facebook,</li>
<li>hoplien.fr/salon-mail pour la newsletter.</li>
</ul>
<p>Une semaine plus tard, vous savez où mettre votre énergie la prochaine fois.</p>
<div class="astuce"><p><b>Vous utilisez déjà Google Analytics ?</b> Ajoutez des paramètres UTM à votre lien (utm_source=flyer, par exemple) avant de le raccourcir. Hoplien les garde intacts, et vous avez les deux mesures.</p></div>

<h2>Le cas du CV : savoir si votre candidature est lue</h2>
<p>Un recruteur qui s'intéresse à votre profil clique sur votre portfolio, votre LinkedIn ou votre projet en ligne. Mettez sur votre CV un lien court différent par candidature, par exemple hoplien.fr/portfolio-durand-acme : un clic, c'est le signe que votre CV a été ouvert et lu.</p>
<p>Pour faire un CV propre qui met ce lien en valeur, utilisez <a href="https://pdfdemarches.fr/creer-un-cv/?src=hoplien">PDF Démarches</a>, le créateur de CV gratuit, sans inscription et sans filigrane.</p>

<h2>Ce que Hoplien ne mesure pas (et pourquoi)</h2>
<p>Pas de pays, pas de modèle de téléphone, pas de profil des visiteurs. C'est un choix : ces données demandent d'enregistrer des informations sur des personnes qui n'ont rien demandé. Le nombre de clics par jour répond déjà à la question la plus utile : est-ce que ça marche ?</p>
""",
 "faq": [
  ("Le suivi des clics est-il gratuit ?", "Oui, avec un compte gratuit. Il n'y a pas de limite de durée ni de nombre de liens pour un usage normal."),
  ("Mes propres clics sont-ils comptés ?", "Oui, chaque ouverture du lien compte. Pour tester votre lien sans fausser les chiffres, faites-le une seule fois."),
  ("Les robots des réseaux sociaux sont-ils comptés ?", "Les aperçus générés par les messageries et réseaux sociaux peuvent ajouter quelques clics le jour du partage. Sur la durée, l'effet est négligeable."),
 ],
 "liees": ["nom-personnalise-pour-un-lien", "lien-en-bio-instagram-tiktok", "creer-un-qr-code-gratuit"],
},
{
 "slug": "nom-personnalise-pour-un-lien",
 "date": "2026-11-28", "maj": "2026-11-28",
 "titre": "Créer un lien personnalisé gratuit : hoplien.fr/votre-nom",
 "court": "Créer un lien personnalisé",
 "desc": "Comment créer gratuitement un lien court personnalisé (hoplien.fr/soldes-noel), bien choisir son nom et l'utiliser sur un flyer, une vidéo ou une carte de visite.",
 "chapo": "Un lien comme hoplien.fr/ab3k9 est court, mais personne ne le retient. Un lien comme hoplien.fr/soldes-noel se lit, se dit et se tape sans erreur. Voici comment créer le vôtre, gratuitement.",
 "corps": """
<h2>Pourquoi un nom personnalisé change tout</h2>
<ul>
<li><b>Il se retient</b> : on peut le dire à la radio, dans une vidéo ou au téléphone.</li>
<li><b>Il inspire confiance</b> : on comprend où il mène avant de cliquer.</li>
<li><b>Il se tape sans erreur</b> : pas de confusion entre l et 1, ou O et 0.</li>
<li><b>Il fait professionnel</b> sur une carte de visite, un flyer ou une signature d'e-mail.</li>
</ul>

<h2>Créer votre lien personnalisé</h2>
<ol class="pas">
<li><b>Ouvrez <a href="{R}compte/">Mon compte</a></b> et entrez votre e-mail. Vous recevez un code à 6 chiffres : pas de mot de passe à retenir.</li>
<li><b>Revenez sur <a href="{R}">la page d'accueil</a></b> : la case Nom personnalisé est maintenant active sous le lien à raccourcir.</li>
<li><b>Collez votre lien</b>, écrivez le nom souhaité, par exemple <b>soldes-noel</b>, puis cliquez sur Raccourcir.</li>
<li><b>Si le nom est déjà pris</b>, essayez une variante : soldes-noel-lyon, soldes-noel-2026.</li>
</ol>

<h2>Bien choisir son nom</h2>
<table class="tab"><thead><tr><th>Plutôt</th><th>Plutôt pas</th><th>Pourquoi</th></tr></thead><tbody>
<tr><td>menu-midi</td><td>MenuDuMidiNouveau2026</td><td>Court, en minuscules, avec des tirets</td></tr>
<tr><td>atelier-poterie</td><td>atelier_poterie</td><td>Le tiret se dicte, le tiret bas se perd</td></tr>
<tr><td>cv-marie-dupont</td><td>cv</td><td>Un nom trop générique est déjà pris</td></tr>
<tr><td>inscription-judo</td><td>lien1</td><td>On doit deviner où il mène</td></tr>
</tbody></table>
<p>Les règles techniques : de 3 à 40 caractères, lettres sans accents, chiffres et tirets. Les accents et les espaces sont transformés automatiquement : « Soldes de Noël » devient soldes-de-noel.</p>
<div class="astuce"><p><b>Astuce.</b> Pensez à la façon dont vous le direz à voix haute : « hop lien point fr, slash, menu tiret midi ». Si c'est laborieux, raccourcissez.</p></div>

<h2>Où utiliser un lien personnalisé</h2>
<ul>
<li><b>Carte de visite et signature d'e-mail</b> : hoplien.fr/rdv-durand vers votre agenda en ligne.</li>
<li><b>Vidéos et podcasts</b> : un lien que l'on peut dicter à l'oral.</li>
<li><b>Flyers et affiches</b>, avec son QR code juste à côté.</li>
<li><b>CV</b> : hoplien.fr/portfolio-marie vers vos réalisations. Pour la mise en page du CV lui-même, <a href="https://pdfdemarches.fr/creer-un-cv/?src=hoplien">PDF Démarches</a> est gratuit et sans inscription.</li>
<li><b>Événements familiaux</b> : hoplien.fr/photos-mariage-lea pour partager l'album.</li>
</ul>

<h2>Retrouver et gérer vos liens</h2>
<p>Dans votre compte, tous vos liens apparaissent avec leur nombre de clics et un graphique des 14 derniers jours. Vous pouvez supprimer un lien à tout moment : il cesse alors de fonctionner et son nom redevient libre.</p>
""",
 "faq": [
  ("Le lien personnalisé est-il payant ?", "Non. Il faut seulement un compte Hoplien, gratuit et sans mot de passe."),
  ("Puis-je changer la destination d'un lien personnalisé ?", "Pas directement pour l'instant. Supprimez le lien dans votre compte, puis recréez-le avec le même nom et la nouvelle destination."),
  ("Pourquoi certains noms sont-ils refusés ?", "Quelques noms sont réservés au fonctionnement du site (compte, guides, contact...). D'autres sont déjà utilisés. Essayez une variante plus précise."),
 ],
 "liees": ["suivre-les-clics-d-un-lien", "creer-un-qr-code-gratuit", "raccourcir-un-lien-pour-un-sms"],
},
]

from guides_suite import SUITE as _SUITE
GUIDES += _SUITE
from guides_mots import MOTS as _MOTS
GUIDES += _MOTS
from guides_bio import BIO as _BIO
GUIDES += _BIO

# Refonte SEO (novembre 2026) : contenus réécrits, mêmes adresses
from refonte import REFONTE as _REF
for _g in GUIDES:
    if _g["slug"] in _REF:
        _g.update(_REF[_g["slug"]])
