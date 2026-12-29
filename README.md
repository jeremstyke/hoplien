<p align="center">
  <a href="https://hoplien.fr"><img src="assets/og.png" alt="Hoplien, le raccourcisseur de liens français" width="720"></a>
</p>

<h1 align="center">hop/lien</h1>

<p align="center">
  <b>Le raccourcisseur de liens français, gratuit, sans pub et vérifié contre les arnaques.</b><br>
  <a href="https://hoplien.fr">hoplien.fr</a> · <a href="https://hoplien.fr/guides/">Guides</a> · <a href="https://hoplien.fr/signaler/">Signaler un lien</a>
</p>

<p align="center">
  <img alt="Gratuit" src="https://img.shields.io/badge/prix-gratuit-11A77F">
  <img alt="Sans compte" src="https://img.shields.io/badge/compte-facultatif-2F4BFF">
  <img alt="Données en Europe" src="https://img.shields.io/badge/donn%C3%A9es-Union%20europ%C3%A9enne-12173A">
  <img alt="Fait en France" src="https://img.shields.io/badge/fait%20en-France-FFD23F">
</p>

---

## En bref

Collez un lien trop long, Hoplien le rend court, propre et facile à partager :

```
https://www.ma-boutique.fr/collections/noel-2026/produits/coffret-cadeau?utm_source=sms
                                   ↓
                         hoplien.fr/coffret-noel
```

Pas d'inscription pour raccourcir un lien, un QR code offert avec chaque lien, et une page d'aperçu de 5 secondes qui montre où mène le lien avant d'y aller. Sans aucune publicité.

## Fonctions

| | |
|---|---|
| **Lien court en 1 clic** | Sans compte, directement depuis l'accueil. |
| **QR code gratuit** | Téléchargeable en image, sans date d'expiration. |
| **Aperçu de sécurité** | 5 secondes pour voir le site de destination, avec un bouton pour y aller tout de suite. |
| **Anti-arnaque** | Sites dangereux, traceurs d'adresse IP et liens déjà raccourcis refusés à la création. Signalement ouvert à tous, blocage automatique après plusieurs signalements. |
| **Compte sans mot de passe** | Un e-mail, un code à 6 chiffres. Noms personnalisés (`hoplien.fr/soldes-noel`), tableau de bord avec les clics jour par jour, QR code par lien. |
| **Respect de la vie privée** | Aucune adresse IP des visiteurs enregistrée : seul le nombre de clics par jour est compté. Suppression du compte en un clic. |

## Comment ça marche

```
 Visiteur ──▶ hoplien.fr/abc12 ──▶ page d'aperçu (5 s) ──▶ site de destination
                     │
                     └── la destination est lue dans la base (fonction SQL publique en lecture seule)

 Créateur ──▶ hoplien.fr ──▶ fonction serveur « hop » ──▶ vérifications ──▶ lien enregistré
                                 (contrôles anti-abus, limites, liste noire, compte)
```

- **Site statique** servi par GitHub Pages sur le domaine `hoplien.fr`.
- **Redirection** : chaque lien court est servi par `404.html`, qui récupère la destination, affiche l'aperçu, compte le clic puis redirige.
- **Liens partagés sur les réseaux** : une page dédiée par lien peut reprendre le titre et l'image de la destination, pour un bel aperçu sur Facebook ou WhatsApp.
- **Back-end** : une fonction serveur (Deno) et une base PostgreSQL hébergée dans l'Union européenne.
- **E-mails** : codes de connexion envoyés par un service d'envoi transactionnel.

## Structure du dépôt

```
.
├── 404.html              Page de redirection (aperçu de 5 secondes)
├── index.html            Accueil généré
├── compte/               Espace personnel (connexion par code, tableau de bord)
├── guides/               Guides pratiques et comparatifs
├── assets/
│   ├── hop.css           Styles
│   ├── hop.js            Création de liens, compte, signalement, QR code
│   ├── qrcode.js         Génération des QR codes (qrcode-generator, MIT)
│   └── og/               Images de partage par page
├── _build/
│   ├── build.py          Génère toutes les pages, le sitemap, robots.txt et llms.txt
│   ├── guides.py         Contenu des guides (avec leur date de publication)
│   ├── guides_suite.py   Suite des guides
│   ├── og.py             Génère les images de partage
│   └── liens_jeremy.py   Pages d'aperçu des liens partagés sur les réseaux
└── .github/workflows/
    └── publier.yml       Publie chaque matin de semaine les guides dont la date est arrivée
```

## Construire le site

Python 3, sans dépendance pour les pages (Pillow seulement pour les images de partage).

```bash
python3 _build/og.py        # images de partage (si un guide ou une page change)
python3 _build/build.py     # pages, sitemap, robots.txt, llms.txt
```

Chaque guide porte une date : `build.py` ne publie que ceux dont la date est passée. Le workflow `publier.yml` relance la construction chaque matin du lundi au vendredi, ce qui met en ligne un nouveau guide par jour ouvré, sans intervention.

## Référencement et IA

- `sitemap.xml` et balises Open Graph sur chaque page, avec une image de partage dédiée.
- Données structurées : Article, FAQ, fil d'Ariane, application web.
- `robots.txt` ouvert aux moteurs de réponse et assistants IA, et un fichier `llms.txt` qui résume le service.

## Sécurité et abus

Un raccourcisseur peut servir à masquer des liens dangereux. Hoplien limite ce risque à chaque étape :

1. **À la création** : liste noire de domaines, refus des liens déjà raccourcis, limites par heure et par jour.
2. **Au clic** : l'aperçu montre toujours la vraie destination.
3. **Après coup** : n'importe qui peut [signaler un lien](https://hoplien.fr/signaler/). Plusieurs signalements le bloquent automatiquement en attendant une vérification.

Vous avez trouvé une faille ou un lien frauduleux ? Écrivez à **contact@hoplien.fr**.

## Feuille de route

- [x] Liens courts, QR codes, aperçu de sécurité
- [x] Compte sans mot de passe, noms personnalisés, clics jour par jour
- [x] Tableau de bord, recherche et tri des liens
- [x] Suppression du compte en libre-service
- [ ] Offre Pro : domaine à votre marque, modification de la destination, statistiques avancées
- [ ] Connexion avec Google

## Contact

Hoplien est édité par un développeur indépendant français, également éditeur de [CVLibre](https://cvlibre.com) et [Qui offre à qui](https://qui-offre-a-qui.fr).

**contact@hoplien.fr** · [Mentions légales](https://hoplien.fr/mentions-legales/)

<sub>Le code de ce dépôt est publié pour le service hoplien.fr. Tous droits réservés, sauf la bibliothèque qrcode-generator (licence MIT).</sub>

## Fermé le 7 décembre 2026
Décision de Jeremy : Hoplien est fermé. L'accueil, les guides, l'IA, l'appli, Pro et la newsletter redirigent vers https://pdfdemarches.fr/?src=hoplien. Les liens courts existants (404.html, pages de liens_jeremy.py) continuent de fonctionner, et /compte/ reste ouvert pour que chacun puisse gérer ou supprimer son compte (RGPD). Plus aucune publication.

## Fermé le 29 déc 2026 (décision de Jeremy)
Hoplien est fermé : plus de création de liens ni de comptes. hoplien.fr ne sert plus qu'à faire marcher les liens courts déjà publiés :
- les liens de Jeremy (dossiers à la racine) renvoient tout de suite vers leur page, avec l'aperçu de la page de destination ;
- les autres codes passent par 404.html (fonction SQL hop_go) ;
- toute autre adresse renvoie vers https://jdjweb.app/.
Les sources de l'ancien site restent dans site/ pour mémoire. Garder le domaine hoplien.fr tant que des liens publiés circulent.
