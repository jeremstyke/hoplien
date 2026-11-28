# Lot C : nom personnalisé, comparatif, TinyURL, Cuttly
from guides_suite import NOTE_PRIX
R = {}

R["nom-personnalise-pour-un-lien"] = dict(
titre="Lien court personnalisé : choisir un bon nom de lien",
desc="Comment créer un lien court personnalisé (hoplien.fr/votre-nom) gratuitement, et choisir un nom clair, mémorisable et qui inspire confiance. Règles et exemples.",
chapo="hoplien.fr/menu-noel se lit, se dicte et se retient. hoplien.fr/x7k2q, non. Voici comment créer un lien court avec le nom de votre choix, et comment bien le choisir.",
corps="""
<h2>Pourquoi personnaliser un lien court</h2>
<ul>
<li><b>Il inspire confiance</b> : on sait ce qu'on va trouver avant de cliquer. Un lien fait de lettres au hasard ressemble aux liens d'arnaque.</li>
<li><b>Il se retient</b> : sur une affiche, dans une vidéo, à la radio ou au téléphone, un nom parlant se mémorise.</li>
<li><b>Il se dicte</b> : « hoplien point fr slash menu tiret noël » passe à l'oral, une suite de lettres non.</li>
<li><b>Il s'organise</b> : dans votre tableau de bord, vous retrouvez vos liens par leur nom.</li>
</ul>

<h2>Créer un lien personnalisé, gratuitement</h2>
<ol class="pas">
<li><b>Connectez-vous</b> à votre <a href="{R}compte/">compte Hoplien gratuit</a> : une adresse e-mail, un code à 6 chiffres, pas de mot de passe.</li>
<li>Sur la <a href="{R}">page d'accueil</a>, collez votre lien long.</li>
<li>Dans la case <b>Nom personnalisé</b>, tapez le nom voulu, par exemple soldes-noel.</li>
<li>Cliquez sur <b>Raccourcir</b> : votre lien hoplien.fr/soldes-noel est prêt, avec son <a href="{R}guides/creer-un-qr-code-gratuit/">QR code</a>.</li>
</ol>
<p>Les règles techniques : de 3 à 40 caractères, lettres, chiffres et tirets. Pas d'espace, pas d'accent, pas de majuscule. Si le nom est déjà pris, essayez une variante (ajoutez votre ville ou l'année).</p>
<p class="astuce"><b>Depuis votre IA :</b> avec le <a href="{R}ia/">connecteur Hoplien</a>, demandez à Claude ou ChatGPT « fais un lien court nommé soldes-noel vers ma page promo ».</p>

<h2>Les règles d'un bon nom de lien</h2>
<ol class="pas">
<li><b>Court</b> : 2 ou 3 mots suffisent. menu-midi plutôt que menu-du-midi-du-restaurant.</li>
<li><b>Descriptif</b> : il dit ce qu'il y a derrière. inscription-tournoi, pas lien1.</li>
<li><b>Sans ambiguïté à l'oral</b> : évitez les mots qui s'écrivent de plusieurs façons, et les chiffres confondables avec des lettres (0 et o, 1 et l).</li>
<li><b>Avec des tirets</b> pour séparer les mots : carte-noel se lit mieux que cartenoel.</li>
<li><b>Sans date qui vieillit vite</b>, sauf pour un événement ponctuel : promo-noel-2026 est parfait pour une campagne, mauvais pour un lien permanent.</li>
</ol>

<h2>Exemples par usage</h2>
<table class="tab">
<thead><tr><th>Usage</th><th>Bon nom</th><th>À éviter</th></tr></thead>
<tbody>
<tr><td>Carte d'un restaurant</td><td>hoplien.fr/carte-chez-marco</td><td>hoplien.fr/lien-resto-pdf-v3</td></tr>
<tr><td>Avis clients</td><td>hoplien.fr/avis-boulangerie-martin</td><td>hoplien.fr/g-review</td></tr>
<tr><td>Inscription à un événement</td><td>hoplien.fr/tournoi-petanque</td><td>hoplien.fr/form123</td></tr>
<tr><td>Portfolio sur un CV</td><td>hoplien.fr/portfolio-julie-durand</td><td>hoplien.fr/jd</td></tr>
<tr><td>Vidéo YouTube</td><td>hoplien.fr/tuto-montage-velo</td><td>hoplien.fr/video</td></tr>
<tr><td>Promo du moment</td><td>hoplien.fr/soldes-hiver</td><td>hoplien.fr/promo</td></tr>
</tbody>
</table>

<h2>Un nom par canal pour mesurer</h2>
<p>Un même contenu peut avoir plusieurs liens, un par endroit où vous le partagez : soldes-insta, soldes-flyer, soldes-sms. Ils mènent tous à la même page, mais votre compte vous dit lequel amène du monde. Le guide pour <a href="{R}guides/suivre-les-clics-d-un-lien/">suivre les clics d'un lien</a> explique comment comparer.</p>

<h2>Où un nom personnalisé fait la différence</h2>
<ul>
<li><b>Sur le papier</b> : affiche, flyer, carte de visite, menu. Le lien écrit sous le QR code sert à ceux qui ne scannent pas.</li>
<li><b>À l'oral</b> : vidéo, podcast, appel, salon.</li>
<li><b>Dans un SMS</b> : un lien parlant fait moins peur qu'un lien au hasard (voir <a href="{R}guides/raccourcir-un-lien-pour-un-sms/">le lien dans un SMS</a>).</li>
<li><b>En bio</b> sur les réseaux (voir <a href="{R}guides/lien-en-bio-instagram-tiktok/">le lien en bio Instagram et TikTok</a>).</li>
</ul>

<h2>Les noms refusés</h2>
<p>Certains noms sont réservés, comme ceux des pages du site (compte, guides, signaler...). Et Hoplien vérifie toujours la destination : un nom joli ne fait pas passer un site dangereux. Évitez aussi de choisir un nom qui imite une banque, une administration ou une marque que vous ne représentez pas : c'est trompeur pour vos contacts, et un lien signalé est bloqué.</p>
""",
faq=[
("Comment créer un lien court personnalisé gratuitement ?", "Connectez-vous à votre compte Hoplien gratuit, collez votre lien, remplissez la case Nom personnalisé puis cliquez sur Raccourcir. Votre lien devient hoplien.fr/le-nom-choisi."),
("Faut-il un compte pour choisir le nom du lien ?", "Oui, un compte gratuit et sans mot de passe : une adresse e-mail et un code à 6 chiffres. Sans compte, le lien reçoit un nom court automatique."),
("Quels caractères sont autorisés ?", "De 3 à 40 caractères : lettres sans accent, chiffres et tirets. Pas d'espace ni de caractère spécial."),
("Que faire si le nom est déjà pris ?", "Essayez une variante : ajoutez votre ville, le nom de votre commerce ou l'année, par exemple menu-noel-lyon."),
("Peut-on changer le nom d'un lien après coup ?", "Non, le nom d'un lien ne change pas, pour ne pas casser les liens déjà partagés. Créez simplement un nouveau lien avec le nom voulu."),
("Combien de liens personnalisés puis-je créer ?", "Il n'y a pas de quota mensuel pour un usage normal, contrairement à beaucoup de raccourcisseurs gratuits qui limitent les noms personnalisés à quelques-uns par mois."),
],
liees=["suivre-les-clics-d-un-lien", "creer-un-qr-code-gratuit", "lien-en-bio-instagram-tiktok"],
)

R["meilleur-raccourcisseur-de-lien-gratuit"] = dict(
titre="Meilleur raccourcisseur de lien gratuit en 2026",
desc="Comparatif 2026 des raccourcisseurs de liens gratuits : Bitly, TinyURL, Cuttly, Rebrandly, Short.io, Dub et Hoplien. Limites, pubs, QR codes, et lequel choisir.",
chapo="Tous les raccourcisseurs se disent gratuits. Mais entre la limite de 5 liens par mois, la page de pub avant la redirection et le QR code qui expire, les différences sont énormes. Voici le comparatif, offre par offre.",
corps="""
<h2>Ce qu'il faut regarder avant de choisir</h2>
<ul>
<li><b>Le nombre de liens</b> : par mois, ou au total sur la vie du compte.</li>
<li><b>Le compte obligatoire</b> : certains services demandent une inscription même pour un seul lien.</li>
<li><b>Ce que voit la personne qui clique</b> : redirection directe, page de pub ou page d'aperçu.</li>
<li><b>Les QR codes</b> : nombre limité, filigrane, ou QR code qui dépend d'un abonnement.</li>
<li><b>Les noms personnalisés</b> : souvent limités à quelques-uns par mois sur les offres gratuites.</li>
<li><b>Les statistiques</b> : nombre de clics, et combien de temps l'historique est gardé.</li>
<li><b>La langue et l'hébergement des données</b>, si vous travaillez avec des clients en France.</li>
</ul>

<h2>Le tableau comparatif des offres gratuites</h2>
<table class="tab">
<thead><tr><th>Service</th><th>Liens gratuits</th><th>À savoir</th></tr></thead>
<tbody>
<tr><td>Bitly</td><td>5 par mois</td><td>2 QR codes par mois, page de pub avant la redirection sur l'offre gratuite</td></tr>
<tr><td>TinyURL</td><td>30 par mois avec un compte</td><td>Raccourcissement simple possible sans compte, liens gratuits qui n'expirent pas</td></tr>
<tr><td>Cuttly</td><td>30 par mois</td><td>3 noms personnalisés par mois, 30 jours de statistiques</td></tr>
<tr><td>Rebrandly</td><td>10 par mois</td><td>Pensé pour les liens à votre marque, QR codes gratuits avec filigrane</td></tr>
<tr><td>Short.io</td><td>1 000 au total</td><td>Votre propre domaine possible gratuitement, très complet mais technique</td></tr>
<tr><td>Dub</td><td>25 par mois</td><td>Outil moderne en anglais, statistiques limitées sur l'offre gratuite</td></tr>
<tr><td>Hoplien</td><td>Usage normal sans limite</td><td>Sans compte, QR code offert, aperçu de 5 secondes sans pub, en français</td></tr>
</tbody>
</table>
""" + NOTE_PRIX + """

<h2>Quel raccourcisseur pour quel usage ?</h2>
<table class="tab">
<thead><tr><th>Votre besoin</th><th>Le plus adapté</th></tr></thead>
<tbody>
<tr><td>Raccourcir un lien vite, sans compte</td><td>Hoplien ou TinyURL</td></tr>
<tr><td>Un QR code pour une affiche ou un menu</td><td>Hoplien (QR code gratuit sans limite)</td></tr>
<tr><td>Rassurer les gens qui cliquent</td><td>Hoplien, qui montre la destination avant d'y aller</td></tr>
<tr><td>Beaucoup de noms personnalisés</td><td>Hoplien, sans quota mensuel</td></tr>
<tr><td>Des liens sur votre propre nom de domaine</td><td>Short.io ou Rebrandly</td></tr>
<tr><td>Une grande équipe marketing avec des milliers de liens</td><td>Les offres payantes de Bitly, Rebrandly ou Short.io</td></tr>
</tbody>
</table>

<h2>Le piège de la page de pub</h2>
<p>Certains services gratuits se financent en affichant une publicité avant d'envoyer vers votre lien. Pour vous, c'est gratuit ; pour la personne qui clique, c'est une page inconnue, parfois douteuse, qui donne envie de fermer l'onglet. Avant de choisir, testez toujours un de vos liens en navigation privée pour voir exactement ce que voient vos contacts.</p>
<p>Chez Hoplien, la page de 5 secondes ne contient aucune publicité : elle affiche le nom du site de destination et son adresse complète, avec un bouton pour y aller tout de suite. C'est une sécurité, pas une pub. Pour comprendre pourquoi c'est utile, lisez <a href="{R}guides/verifier-un-lien-raccourci/">comment vérifier un lien raccourci</a>.</p>

<h2>Le piège du QR code qui expire</h2>
<p>Beaucoup de générateurs de QR codes « gratuits » créent un QR code qui passe par leur serveur, puis le désactivent à la fin d'un essai. Si vous l'avez imprimé sur des flyers ou des menus, vos clients tombent sur une page qui demande de payer. Vérifiez toujours la durée de vie du QR code avant d'imprimer. Notre guide pour <a href="{R}guides/creer-un-qr-code-gratuit/">créer un QR code gratuit</a> détaille la méthode.</p>

<h2>Nos avis service par service</h2>
<ul>
<li><b>Bitly</b> : le plus connu et le plus complet en payant, mais son offre gratuite est devenue très limitée. Voir notre <a href="{R}guides/alternative-francaise-a-bitly/">comparatif Bitly et Hoplien</a>.</li>
<li><b>TinyURL</b> : simple et ancien, sans page de pub, mais en anglais et limité à 30 liens par mois avec un compte. Voir <a href="{R}guides/alternative-a-tinyurl/">l'alternative à TinyURL</a>.</li>
<li><b>Cuttly</b> : riche en fonctions et traduit en français, mais 30 liens par mois. Voir <a href="{R}guides/alternative-a-cuttly/">l'alternative à Cuttly</a>.</li>
<li><b>Rebrandly et Short.io</b> : faits pour les liens sur votre propre domaine. Excellents si c'est votre besoin, surdimensionnés sinon.</li>
<li><b>Dub</b> : moderne et apprécié des développeurs, en anglais.</li>
<li><b>Hoplien</b> : pensé pour un usage quotidien en France, gratuit sans quota mensuel, avec des liens vérifiés contre les arnaques. Pas encore de domaine à votre marque ni de statistiques par pays.</li>
</ul>

<h2>Notre avis</h2>
<p>Si vous avez besoin de domaines à votre marque, de statistiques par pays ou de gestion d'équipe, une offre payante spécialisée vaut son prix. Pour tout le reste (partager un lien, imprimer un QR code, suivre les clics d'une affiche ou d'un post), un service gratuit sans limite mensuelle suffit. C'est exactement pour cet usage que Hoplien a été conçu. Pour un choix centré sur les services européens, voir aussi <a href="{R}guides/raccourcisseur-de-lien-francais/">les raccourcisseurs de liens français</a>.</p>
""",
faq=[
("Quel est le meilleur raccourcisseur de lien gratuit ?", "Pour un usage courant en France, Hoplien : sans compte, sans quota mensuel, QR code gratuit et aperçu sans pub. Pour des liens sur votre propre domaine, Short.io ou Rebrandly sont plus adaptés."),
("Existe-t-il un raccourcisseur de lien vraiment gratuit et illimité ?", "La plupart des services limitent leur offre gratuite à 5 à 30 liens par mois. Hoplien n'a pas de quota mensuel pour un usage normal, avec seulement des limites anti-abus."),
("Quel raccourcisseur n'affiche pas de pub ?", "TinyURL et Hoplien n'affichent pas de page de pub devant les liens gratuits. D'après son aide, Bitly affiche une page avec publicité sur les liens de l'offre gratuite."),
("Les liens courts gratuits expirent-ils ?", "Cela dépend du service. Chez Hoplien comme chez TinyURL, les liens gratuits ne sont pas limités dans le temps. Vérifiez toujours les conditions avant d'imprimer un lien ou un QR code."),
("Peut-on avoir un lien court avec son propre nom de domaine gratuitement ?", "Short.io et Cuttly le permettent sur leur offre gratuite, avec une configuration technique de votre domaine. Hoplien ne propose pas encore cette fonction."),
("Quel raccourcisseur choisir pour un QR code ?", "Un service dont le QR code n'expire pas et n'a pas de filigrane. Hoplien crée un QR code gratuit, sans limite de nombre ni de durée, à partir de chaque lien."),
],
liees=["alternative-francaise-a-bitly", "alternative-a-tinyurl", "raccourcisseur-de-lien-francais"],
)

R["alternative-a-tinyurl"] = dict(
titre="Alternative à TinyURL gratuite et en français",
desc="TinyURL limité à 30 liens par mois et en anglais ? Comparatif avec Hoplien, alternative française gratuite : aperçu anti-arnaque, QR code, clics et noms personnalisés.",
chapo="TinyURL est l'un des plus anciens raccourcisseurs, simple et sans pub. Mais son offre gratuite a des limites, son site est en anglais et ses liens ne disent pas où ils mènent. Voici une alternative française, et comment choisir.",
corps="""
<h2>Ce que TinyURL fait bien</h2>
<ul>
<li><b>La simplicité</b> : on colle un lien, on obtient un lien court, même sans compte.</li>
<li><b>La durée</b> : les liens gratuits sont annoncés comme permanents.</li>
<li><b>Pas de page de pub</b> devant les liens gratuits.</li>
<li><b>La notoriété</b> : le nom tinyurl.com est connu depuis des années.</li>
</ul>

<h2>Ses limites</h2>
<ul>
<li><b>30 liens par mois</b> avec un compte gratuit, celui qui permet de retrouver ses liens.</li>
<li><b>Un site et une aide en anglais.</b></li>
<li><b>Des fonctions utiles payantes</b> : statistiques détaillées, domaine à votre marque.</li>
<li><b>Pas d'aperçu de la destination</b> : la personne qui clique ne sait pas où elle va avant d'arriver.</li>
</ul>

<h2>TinyURL et Hoplien côte à côte</h2>
<table class="tab">
<thead><tr><th></th><th>TinyURL (gratuit)</th><th>Hoplien</th></tr></thead>
<tbody>
<tr><td>Sans compte</td><td>Oui</td><td>Oui</td></tr>
<tr><td>Liens avec un compte</td><td>30 par mois</td><td>Usage normal sans limite</td></tr>
<tr><td>Nom personnalisé</td><td>Oui</td><td>Oui, avec un compte</td></tr>
<tr><td>QR code</td><td>Oui</td><td>Oui, téléchargeable, sans expiration</td></tr>
<tr><td>Clics jour par jour</td><td>Basiques</td><td>Oui, graphique sur 30 jours</td></tr>
<tr><td>Aperçu de la destination</td><td>Non</td><td>Oui, 5 secondes sans pub</td></tr>
<tr><td>Vérification anti-arnaque</td><td>Oui</td><td>Oui, avec signalement public</td></tr>
<tr><td>Langue</td><td>Anglais</td><td>Français</td></tr>
<tr><td>Domaine à votre marque</td><td>Payant</td><td>Pas encore disponible</td></tr>
</tbody>
</table>
""" + NOTE_PRIX + """

<h2>Pourquoi l'aperçu compte</h2>
<p>Un lien tinyurl.com ne dit rien de sa destination. C'est pratique pour les escrocs, et c'est pourquoi beaucoup de gens se méfient des liens courts. Hoplien affiche le nom du site et l'adresse complète pendant 5 secondes, avec un bouton pour y aller tout de suite : vos contacts savent où ils vont, et cliquent plus volontiers.</p>
<p>Ajoutez un <a href="{R}guides/nom-personnalise-pour-un-lien/">nom personnalisé</a> (hoplien.fr/menu-noel) et le lien rassure avant même le clic. Pour aller plus loin, lisez <a href="{R}guides/verifier-un-lien-raccourci/">comment vérifier un lien raccourci</a>.</p>

<h2>Ce que vous gagnez en plus avec Hoplien</h2>
<ul>
<li><b>Pas de quota mensuel</b> : créez autant de liens que nécessaire pour un usage normal.</li>
<li><b>Un compte sans mot de passe</b> : une adresse e-mail et un code à 6 chiffres.</li>
<li><b>Des QR codes</b> prêts à imprimer, qui n'expirent pas (voir <a href="{R}guides/creer-un-qr-code-gratuit/">créer un QR code gratuit</a>).</li>
<li><b>Un connecteur IA</b> : raccourcissez depuis Claude, ChatGPT ou Le Chat (voir <a href="{R}ia/">Hoplien dans votre IA</a>).</li>
<li><b>Une appli</b> installable sur téléphone et ordinateur (voir <a href="{R}appli/">l'appli Hoplien</a>).</li>
<li><b>Des données en Europe</b>, et aucune adresse IP des visiteurs enregistrée.</li>
</ul>

<h2>Ce que TinyURL fait mieux</h2>
<p>Soyons honnêtes : TinyURL redirige directement, sans étape intermédiaire. Si vous voulez absolument une redirection instantanée et que l'aperçu ne vous intéresse pas, TinyURL reste une bonne option. Et ses offres payantes proposent un domaine à votre marque, ce que Hoplien ne fait pas encore.</p>

<h2>Changer sans rien casser</h2>
<ol class="pas">
<li><b>Laissez vos liens TinyURL existants</b> là où ils sont imprimés ou publiés : ils continuent de fonctionner.</li>
<li><b>Créez vos nouveaux liens sur Hoplien</b>, avec un compte gratuit pour les retrouver.</li>
<li><b>Ne raccourcissez pas un lien TinyURL avec Hoplien</b> : collez directement l'adresse d'origine. Hoplien refuse les liens déjà raccourcis, une technique souvent utilisée par les arnaques.</li>
</ol>
<p>Vous hésitez encore ? Notre <a href="{R}guides/meilleur-raccourcisseur-de-lien-gratuit/">comparatif des raccourcisseurs gratuits</a> passe en revue toutes les options.</p>
""",
faq=[
("Quelle alternative à TinyURL en français ?", "Hoplien est un raccourcisseur français, gratuit et sans compte, avec QR code, clics jour par jour et un aperçu sans pub qui montre la destination avant la redirection."),
("TinyURL est-il gratuit ?", "Oui, le raccourcissement simple est gratuit. Le compte gratuit, qui permet de retrouver ses liens, est limité à 30 liens par mois d'après l'offre relevée fin novembre 2026."),
("Les liens TinyURL expirent-ils ?", "TinyURL annonce ses liens gratuits comme permanents. Les liens Hoplien n'expirent pas non plus."),
("Puis-je raccourcir un lien TinyURL avec Hoplien ?", "Non, Hoplien refuse les liens déjà raccourcis pour garantir que l'aperçu montre la vraie destination. Collez l'adresse d'origine."),
("Hoplien est-il plus lent que TinyURL ?", "Par défaut, Hoplien affiche un aperçu de 5 secondes avec un bouton pour passer tout de suite. C'est un choix de sécurité, pour que vos contacts voient où ils vont."),
("Hoplien propose-t-il un nom personnalisé comme TinyURL ?", "Oui, avec un compte gratuit et sans quota mensuel : hoplien.fr/le-nom-de-votre-choix."),
],
liees=["meilleur-raccourcisseur-de-lien-gratuit", "alternative-francaise-a-bitly", "verifier-un-lien-raccourci"],
)

R["alternative-a-cuttly"] = dict(
titre="Alternative à Cuttly (cutt.ly) gratuite et sans quota",
desc="Cuttly gratuit limité à 30 liens et 3 noms personnalisés par mois ? Comparatif honnête avec Hoplien, raccourcisseur français sans quota mensuel, et lequel choisir.",
chapo="Cuttly est riche en fonctions et traduit en français, mais son offre gratuite se compte en dizaines de liens par mois. Voici ce qu'il fait bien, ses limites, et quand une alternative sans quota est plus adaptée.",
corps="""
<h2>Ce que Cuttly fait bien</h2>
<ul>
<li><b>Beaucoup de fonctions</b> : statistiques, page « lien en bio », sondages, QR codes.</li>
<li><b>Un domaine à votre marque</b> possible dès l'offre gratuite.</li>
<li><b>Des statistiques détaillées</b> : pays, appareils, sources.</li>
<li><b>Une interface traduite</b> en plusieurs langues, dont le français.</li>
</ul>

<h2>Les limites de l'offre gratuite</h2>
<ul>
<li><b>30 liens par mois</b>, pas un de plus.</li>
<li><b>3 noms personnalisés par mois</b> seulement.</li>
<li><b>30 jours d'historique</b> pour les statistiques.</li>
<li><b>Un compte obligatoire</b>.</li>
</ul>
<p>Pour un créateur de contenu ou un commerçant qui crée un lien par post, par produit ou par affiche, 30 liens partent vite, et 3 noms personnalisés encore plus.</p>

<h2>Cuttly et Hoplien côte à côte</h2>
<table class="tab">
<thead><tr><th></th><th>Cuttly (gratuit)</th><th>Hoplien</th></tr></thead>
<tbody>
<tr><td>Liens</td><td>30 par mois</td><td>Usage normal sans limite</td></tr>
<tr><td>Noms personnalisés</td><td>3 par mois</td><td>Sans limite mensuelle, avec un compte</td></tr>
<tr><td>Sans compte</td><td>Non</td><td>Oui</td></tr>
<tr><td>Statistiques</td><td>30 jours, détaillées</td><td>Clics par jour, simples</td></tr>
<tr><td>Domaine à votre marque</td><td>1 domaine</td><td>Pas encore</td></tr>
<tr><td>Page « lien en bio »</td><td>Oui</td><td>Non</td></tr>
<tr><td>Aperçu de la destination</td><td>Non</td><td>Oui, 5 secondes sans pub</td></tr>
<tr><td>QR code</td><td>Oui</td><td>Oui, sans limite ni expiration</td></tr>
</tbody>
</table>
""" + NOTE_PRIX + """

<h2>Lequel choisir ?</h2>
<p><b>Choisissez Cuttly</b> si vous voulez votre propre domaine, des statistiques détaillées (pays, appareils) et une page « lien en bio », et que 30 liens par mois vous suffisent.</p>
<p><b>Choisissez Hoplien</b> si vous créez des liens souvent, voulez des noms personnalisés sans compter, des QR codes sans limite, et des liens qui rassurent ceux qui cliquent.</p>
<table class="tab">
<thead><tr><th>Votre profil</th><th>Le plus adapté</th></tr></thead>
<tbody>
<tr><td>Créateur avec beaucoup de posts</td><td>Hoplien (pas de quota)</td></tr>
<tr><td>Commerce avec affiches et QR codes</td><td>Hoplien</td></tr>
<tr><td>Marque qui veut son propre domaine</td><td>Cuttly</td></tr>
<tr><td>Besoin d'analyses par pays et appareil</td><td>Cuttly</td></tr>
</tbody>
</table>

<h2>Pourquoi Hoplien compte moins de choses</h2>
<p>Hoplien ne compte que le nombre de clics par jour : c'est volontaire, pour ne collecter aucune donnée sur vos visiteurs. Pas d'adresse IP enregistrée, pas de pays, pas de modèle de téléphone. Pour savoir si un lien marche et comparer vos canaux, c'est suffisant, comme l'explique le guide pour <a href="{R}guides/suivre-les-clics-d-un-lien/">suivre les clics d'un lien</a>.</p>

<h2>Remplacer la page « lien en bio »</h2>
<p>Pas de page de liens chez Hoplien, mais une méthode souvent plus efficace : un lien direct en bio, changé à chaque campagne, et un lien différent par réseau pour savoir lequel marche. Tout est détaillé dans notre guide du <a href="{R}guides/lien-en-bio-instagram-tiktok/">lien en bio Instagram et TikTok</a>.</p>

<h2>Changer sans rien casser</h2>
<ol class="pas">
<li>Gardez vos liens cutt.ly déjà publiés : ils restent actifs chez Cuttly.</li>
<li>Créez vos nouveaux liens sur Hoplien avec un <a href="{R}compte/">compte gratuit</a>.</li>
<li>Collez l'adresse d'origine, jamais le lien cutt.ly : Hoplien refuse les liens déjà raccourcis.</li>
<li>Donnez des <a href="{R}guides/nom-personnalise-pour-un-lien/">noms parlants</a> à vos liens les plus utilisés.</li>
</ol>
<p>Pour voir les autres options, consultez le <a href="{R}guides/meilleur-raccourcisseur-de-lien-gratuit/">comparatif des raccourcisseurs gratuits</a>.</p>
""",
faq=[
("Quelle alternative gratuite à Cuttly ?", "Hoplien, raccourcisseur français sans quota mensuel pour un usage normal, avec noms personnalisés sans limite, QR codes gratuits et un aperçu sans pub avant la redirection."),
("Combien de liens gratuits sur Cuttly ?", "30 liens et 3 noms personnalisés par mois d'après l'offre relevée fin novembre 2026. Vérifiez les conditions du moment sur leur site."),
("Hoplien a-t-il des statistiques comme Cuttly ?", "Hoplien affiche le nombre de clics par jour pour chaque lien. Il ne collecte volontairement ni pays ni appareil."),
("Hoplien propose-t-il un domaine personnalisé ?", "Pas encore. Si vous avez besoin de liens sur votre propre domaine, Cuttly le permet dès son offre gratuite."),
("Puis-je raccourcir un lien cutt.ly avec Hoplien ?", "Non, collez l'adresse d'origine. Hoplien refuse les liens déjà raccourcis pour que l'aperçu montre la vraie destination."),
("Hoplien a-t-il une page de liens en bio ?", "Non. Nous conseillons plutôt un lien direct en bio, changé à chaque campagne, avec un lien différent par réseau pour mesurer."),
],
liees=["meilleur-raccourcisseur-de-lien-gratuit", "lien-en-bio-instagram-tiktok", "nom-personnalise-pour-un-lien"],
)
