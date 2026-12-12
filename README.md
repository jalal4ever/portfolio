# Portfolio — Jalal EL HARDA

Site vitrine du parcours d'infrastructure et de systèmes d'information.
Publié sur **https://portfolio.elharda.com** via **Netlify** (build automatique depuis la branche `main`).

## Stack

| Element | Choix |
|---|---|
| Generateur | **Hugo 0.172.1** (version figee dans `netlify.toml`) |
| Theme | **PaperMod** (sous-module Git, commit `1181196`) |
| Hebergement | Netlify (CDN, TLS, en-tetes de securite) |
| Contenu | Markdown (dossier `content/`) |
| Recherche | Fuse.js, servi localement (aucun CDN) |

Aucune dependance npm, aucun traceur, aucun script externe : le site ne contacte que son propre domaine.

## Pre-requis

Hugo **0.172.1** ou superieur (version minimale requise par PaperMod master : 0.158.0).

```bash
hugo --gc --minify        # genere le site dans public/
hugo server               # apercu local sur http://localhost:1313
```

## Deploiement

Netlify lit `netlify.toml` : commande `hugo --gc --minify`, dossier publie `public/`.
La version de Hugo est imposee par `HUGO_VERSION` : **ne pas la modifier sans
rejouer le test de build, la regeneration de la CSP et la comparaison des empreintes
avec la reference** (ci-dessous). Les versions 0.171.1 a 0.172.1 corrigent
CVE-2026-50135 et CVE-2026-89258 ; 0.171.2 durcit en plus les montages de modules
symlinkes.

## Structure

```
config.yaml              configuration du site (langue FR, menu, parametres)
content/                 contenu Markdown
  experience/            pages "Experiences"
  projects/              fiches projets
  blog/                  articles (section temporairement hors menu)
layouts/
  _partials/             surcharges du theme (header, footer, post_meta)
  list.html              surcharge de la liste (affichage des descriptions)
  sitemap.xml            sitemap filtre : les pages de tags sont exclues
assets/css/extended/     personnalisations CSS (point d'extension officiel du theme)
static/                  images, favicons, robots.txt
scripts/generate-csp.py  regeneration des hachages de la CSP
scripts/check-csp.py      controle de coherence de la CSP (execute a chaque build)
scripts/check-technologies.py  controle des technologies (execute a chaque build)
scripts/check-placeholders.py  garde-fou de contenu : aucun marqueur publie (production)
scripts/check-responsive.py  controle responsive systematique (outil local, hors build)
netlify.toml             build, redirections
netlify-headers/         en-tetes de securite par contexte de deploiement
```

## Personnalisations

Le theme n'est **pas** copie dans le depot. Les adaptations du site passent par
les points d'extension prevus par PaperMod :

* `layouts/_partials/header.html` : en-tete collant, libelle FR du bouton de theme.
* `layouts/_partials/footer.html` : retrait du bloc « Powered by » (credit deplace dans `params.footer.text`).
* `layouts/_partials/post_meta.html` : affichage du champ `dateString` (les pages n'ont pas de date Hugo).
* `layouts/list.html` : parametre `hideDescriptionInList`, affichage de `description` plutot que du resume auto.
* `layouts/list.html` : section `experiences`, `projets` et `tags` en listes de cartes.
* `assets/css/extended/custom.css` : charte graphique complete (voir ci-dessous).
* `assets/css/extended/00-fonts.css` : declarations `@font-face` des polices auto-hebergees.
* `layouts/index.html` : page d'accueil sur mesure (identite, console de poste, journal, index des projets, contact).
* `layouts/single.html` : gabarit de fiche (experience ou projet) — titre, chapo, date, couverture, contenu, technologies.

### Bouton « CV (PDF) »

Le lien vers le CV public est pilote par un seul parametre : `params.cv_url`
(dans `config.yaml`), aujourd'hui `/cv/CV_Jalal_EL_HARDA.pdf`. **Tant qu'il
est vide, aucun bouton CV n'est affiche** (console de poste et bloc contact de
l'accueil) ; renseigner une URL le reactive partout, sans modifier aucun
gabarit. Le fichier est versionne dans `static/cv/` (il est servi tel quel,
avec les en-tetes `/cv/*` de `netlify.toml`) ; la taille affichee sur le
bouton est calculee au build (`readFile`), sans aucun script.
* `layouts/baseof.html` : ajout d'un lien d'evitement (`skip link`) vers le contenu principal.
* `layouts/_partials/extend_head.html` : prechargement des deux polices critiques.

### Charte graphique (phase 1)

Identite : **« poste de supervision »** — papier technique clair, filets d'un pixel,
un accent vert-de-gris unique, et une console monospace qui porte la signature du
site. Le reste reste calme.

* Polices : **IBM Plex Sans** (titres et texte), **IBM Plex Mono** (console,
  journal, etiquettes). Sous-ensembles latin et
  latin-ext servis depuis `static/fonts/` : **aucune requete vers un tiers**,
  la CSP reste inchangee (`font-src 'self'`).
* Palette : `--paper`, `--surface`, `--ink`, `--muted`, `--rule`, `--signal`
  (variante sombre dans `:root[data-theme="dark"]`).
* Les polices sont declarees avant `custom.css` (`00-` prefixe) afin que
  `font-display: swap` s'applique des le premier rendu.
* Le portrait est genere par Hugo Pipes (240x240, WebP + PNG de repli) :
  `741 Ko` -> `7 Ko`.

### Charte graphique (phase 2)

La charte « poste de supervision » est conservee (filets d'un pixel, accent
vert-de-gris, console monospace, memes polices). La phase 2 ne change pas
l'identite : elle reoritente la hierarchie visuelle pour que le visiteur
comprenne en 10 secondes qui je suis, ce que je fais, et comment me contacter.

* **Contact en bouton primaire** : l'e-mail devient un bouton dans le hero
  (`.btn`), aux cotes de LinkedIn et du CV (PDF). Le contact n'existe plus
  qu'une seule fois en haut de page.
* **Journal d'exploitation en frise** : date en colonne fixe, poste cliquable
  vers sa fiche, contexte, pastille « en cours » et technologies en puces.
* **Projets en cartes** avec couverture, date, titre et description.
* **Encadre de contact** en fin de page (filet accent a gauche).
* **Navigation** : police body (plus lisible que le mono), element actif
  souligne, menu sur une seule ligne defilante a 390 px.
* **Lien d'evitement** (`skip link`) : la premiere tabulation donne accès
  direct au contenu (`layouts/baseof.html`).
* **Cibles tactiles** : regle `@media (pointer: coarse)` — boutons, puces,
  liens de menu et liens de pied de page font au moins 44 px.
* **Focus clavier** : contour de 3 px a l'offset de 3 px, sur fond sombre
  comme sur fond clair.
* **Style d'impression** : en-tete, pied de page, console et boutons sont
  masques, la mise en page passe sur fond blanc.
* Aucune animation ajoutee ; le curseur de la console reste la seule animation
  et respecte `prefers-reduced-motion`.

## Technologies affichees

Regle en vigueur : une technologie peut figurer sur une page d'experience ou de
projet **si elle a reellement ete utilisee dans ce poste ou ce projet**, tel que
decrit dans le contenu existant du site. La liste d'interdits s'applique en
permanence, partout sur le site. **Aucun nouveau nom de technologie, de produit ou
de chiffre ne peut etre introduit.**

Le controle `scripts/check-technologies.py` est execute a chaque build Netlify,
avec le controle de CSP :

* il echoue si un nom interdit apparait, dans le contenu ou dans le HTML genere ;
* il echoue si un nom de technologie absent du contenu d'origine
  (`scripts/technologies-origine.txt`) et de la liste des autorisations
  (`scripts/technologies-autorisees.txt`) apparait ;
* il **ne signale pas les tags d'origine** : seuls les tags absents du contenu
  d'origine sont signales.

Lancer le controle en local :

```bash
python3 scripts/check-technologies.py content layouts config.yaml public
```

Fichiers de reference, a la racine du depot (hors themes) :

| Fichier | Role |
|---|---|
| `scripts/technologies-origine.txt` | vocabulaire present dans le contenu publie avant la phase 1 |
| `scripts/technologies-autorisees.txt` | noms explicitement autorises (brief et faits ajoutes) |
| `scripts/technologies-interdites.txt` | noms jamais affichables |

## Garde-fou de contenu : marqueurs `[À COMPLÉTER]`

Les pages du site portent des **marqueurs editorial** la ou une information
manquante doit encore etre fournie par l'auteur : `[À COMPLÉTER : ...]` pour
une information manquante, `[INTITULÉ RETENU : ...]` pour un intitule de poste
qui doit etre confirme. Ces marqueurs sont des **outils de travail** : ils ne
doivent jamais etre visibles du public.

Le controle `scripts/check-placeholders.py` est execute a chaque build Netlify :

* il **echoue le build de production** (`CONTEXT=production`) si un marqueur
  apparait dans le site genere — pages HTML (y compris le balisage `<title>`
  et `og:title`), flux RSS, sitemap ou index de recherche ;
* il **ne bloque pas les apercus de deploiement** (`CONTEXT=deploy-preview`,
  `deploy-branch`), qui servent a la relecture visuelle de pages en cours ;
* en cas d'echec, il indique le fichier et l'emplacement du marqueur
  (`<title>`, `og:title`, JSON-LD ou corps de page).

Lancer le controle en local :

```bash
hugo --gc --minify -d public
CONTEXT=production python3 scripts/check-placeholders.py public   # doit reporter OK
CONTEXT=deploy-preview python3 scripts/check-placeholders.py public   # non bloquant
```

Pour republier une page mise en brouillon (`draft: true`), corriger son
contenu puis repasser `draft: false` : la page redevient automatiquement
visible dans le sitemap, l'index de recherche et les listes.

## Controle responsive systematique

`scripts/check-responsive.py` est un **outil de developpement** : il n'est pas
execute par le build Netlify et ne modifie rien. Il sert a verifier, page par
page, que la mise en page tient sur toutes les largeurs et dans les deux themes.

Pour chaque page publiee, il controle :

* les largeurs **320, 360, 390, 414, 768, 1024, 1280, 1440 et 1920 px**, plus le
  mode paysage mobile **844 x 390**, en theme clair et en theme sombre ;
* un **zoom a 200 % a 1280 px** (equivalent a 640 px de largeur utile) ;
* l'absence de **debordement horizontal** ;
* l'absence de **texte coupe ou masque** ;
* l'absence de **chevauchement** entre elements visibles ;
* des **cibles tactiles d'au moins 44 px** en pointeur grossier ;
* un **corps de texte d'au moins 16 px** ;
* des **images non deformees** (ratio affiche = ratio reel) ;
* un **menu mobile** qui s'ouvre et se ferme sans chevauchement ;
* la **continuite du rail** de la frise : le filet doit relier chaque point au
  suivant, sans interruption ;
* l'absence de **filet dans les points** de la frise : le filet s'arrete a
  4 px du bord de chaque point (tolerance de 0,1 px pour les arrondis) ;
* l'etat de la **console d'accueil** : commande affichee, quatre lignes,
  separateurs a virgule, absence de lien, absence de texte identique au
  reste de la page, alignement des libelles sur la premiere ligne de leur
  valeur et retrait suspendu des valeurs longues.

Il produit un rapport Markdown (une section par page), un rapport JSON et une
**planche de captures par page** (toutes les largeurs cote a cote).

```bash
# toutes les pages, toutes les largeurs, avec les planches de captures
python3 scripts/check-responsive.py public --out rapport-responsive

# passage rapide sur une famille de pages (largeurs reduites)
python3 scripts/check-responsive.py public --prefix /experience/ --quick --no-shots
```

Le code de sortie vaut 0 si aucune anomalie n'a ete detectee, 1 sinon. Apres
chaque passe de design, le rapport est joint a la relecture.

## Securite

### Ou sont definis les en-tetes

**Dans `netlify-headers/`, un fichier par contexte de deploiement.**
Il n'y a pas de reglage equivalent dans l'interface Netlify : Netlify lit
`netlify.toml` a chaque deploiement et applique le fichier `_headers` present
dans le dossier publie.

Pourquoi pas `netlify.toml` : les en-tetes qui y sont declares sont
**globaux** — ils s'appliquent a tous les deploiements, y compris la
production. Or les apercus de deploiement doivent porter
`X-Robots-Tag: noindex` alors que la production doit rester indexable.
Netlify ne permet pas de limiter un en-tete a un contexte depuis
`netlify.toml` (documentation Netlify, « Custom headers for different branch
or deploy contexts ») : la seule maniere documentee est de copier un fichier
`_headers` dans le dossier publie au moment du build. La commande de build
(`build.command` dans `netlify.toml`) fait la copie :

* `CONTEXT=production` (deploiement de la branche de production) :
  `netlify-headers/_headers-production` ;
* sinon (apercu de pull request, deploiement de branche) :
  `netlify-headers/_headers-apercu`.

Le fichier `public/_headers` est un fichier de configuration : il est consomme
par Netlify et ne fait pas partie du site publie.

Concretement, **rien n'a faire dans l'interface Netlify pour les en-tetes** :
* ne pas ajouter de regle dans *Site configuration > HTTP headers* : elle
  s'ajouterait a celles du fichier et pourrait diverger sans qu'on le voie ;
* le section *Build & deploy > Environment variables* reste reservee aux
  variables d'eventuel deploiement, jamais a un secret du code.

Les en-tetes poses par ces deux fichiers :

| En-tete | Valeur |
|---|---|
| `Content-Security-Policy` | mode hachage, **jamais** `unsafe-inline` pour les scripts |
| `X-Content-Type-Options` | `nosniff` |
| `X-Frame-Options` | `DENY` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | camera, microphone, geolocalisation, topics, paiement, USB desactives |
| `Strict-Transport-Security` | `max-age=31536000` (sous-domaine `portfolio.elharda.com` seul) |
| `Cross-Origin-Opener-Policy` | `same-origin` |
| `Cross-Origin-Resource-Policy` | `same-origin` |
| `X-Permitted-Cross-Domain-Policies` | `none` |
| `Cache-Control` (sur `/assets/*`) | `public, max-age=31536000, immutable` |

Les apercus de deploiement (`deploy-preview-*`) recoivent en plus
`X-Robots-Tag: noindex` : il est declare dans `netlify-headers/_headers-apercu`,
qui n'est copie que pour les apercus. **La production recoit
`netlify-headers/_headers-production`, qui ne contient pas cet en-tete** :
elle reste indexable. L'en-tete prime sur la balise `<meta name="robots">` du
HTML.

HSTS est pose sans `includeSubDomains` ni `preload` : ces deux options
s'appliqueraient a tout `elharda.com` (messagerie comprise) et Sortent du
perimetre de ce site.

### Controle automatique de la CSP

La CSP autorise les scripts inline **par hachage SHA-256**. Si un script inline
change sans que la CSP soit mise a jour, le navigateur le bloque : le site peut
donc casser. Pour que cela ne puisse pas arriver silencieusement,
**`scripts/check-csp.py` est execute a chaque build par Netlify** (voir la
commande `build.command` dans `netlify.toml`) :

* il recalcule le hachage de chaque script inline et de chaque bloc `<style>`
  du build ;
* il compare avec les hachages declares dans la CSP ;
* **le build echoue** (et donc le deploiement) si un script inline n'est pas
  autorise, si un hachage de la CSP ne correspond plus a rien, ou si l'attribut
  `style` injecte par Netlify n'est plus couvert ;
* en cas d'echec, le script affiche le hachage a coller.

Lancer le controle en local :

```bash
hugo --gc --minify -d public
python3 scripts/check-csp.py public netlify-headers
```

Le controle verifie **les deux contextes** (production et apercu) : la CSP de
chaque fichier `netlify-headers/_headers-*` est comparee au build. Les deux
doivent reporter `OK`.

Apres **toute** modification de gabarit produisant du script inline, regenerer
la CSP et commiter les fichiers `netlify-headers/_headers-*` qui en contiennent
la valeur :

```bash
hugo --gc --minify -d public
python3 scripts/generate-csp.py public netlify-headers  # met a jour les deux fichiers
python3 scripts/check-csp.py public netlify-headers    # doit reporter OK pour les deux contextes
```

Le generateur preserve l'ordre des directives, les directives propres a chaque
contexte (`frame-src` dans l'apercu, `frame-ancestors`) et le hachage de
l'attribut `style="position:fixed"` injecte par Netlify (autorise via
`'unsafe-hashes'`).

* Aucun secret dans le depot. Les variables d'environnement Netlify (si besoin) se
  declarent dans l'interface Netlify, jamais dans le code.
* `main` n'est pas fusionnee automatiquement : chaque phase passe par une branche
  et une pull request.

## Origine du projet et credits

Ce depot est issus du projet `arkalim/portfolio` (<https://github.com/arkalim/portfolio>),
cree par Abdur Rahman Kalim, dont l'historique Git a ete repris a la creation du depot.
Le credit d'origine est conserve ici et l'historique n'a pas ete reecrit.

Le theme utilise est **PaperMod**, sous licence MIT :
Copyright (c) 2020-2024 Aditya Telange — <https://github.com/adityatelange/hugo-PaperMod>.
La licence complete est disponible dans `themes/PaperMod/LICENSE`.

Le contenu editorial (textes, experiences, projets) reste la propriete de son auteur.

## Contact

* E-mail : jalal@elharda.com
* LinkedIn : <https://www.linkedin.com/in/jalalelharda>
