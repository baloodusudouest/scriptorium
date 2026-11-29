# Journal des versions — Scriptorium

## 0.8.4 — 29 novembre 2026 (lot d'écritures raté sans reste)

- **Numéros de page à moitié réécrits après un lot raté** (audit du 29/11/2026, prouvé sur une base temporaire) : `Base.plusieurs` (`app/base.py`) faisait `executemany` puis `commit` sans retour arrière. Si une ligne du lot échouait (disque plein, contrainte), les lignes d'avant restaient dans une transaction ouverte, et la prochaine écriture les validait. Les deux appels renumérotent les pages d'un livre (`app/travail.py` : fin de l'inventaire et lecture par Mistral). Désormais le lot est annulé en entier, puis l'erreur remonte. Même correctif que Transhumance 0.10.2.
- Tests : `tests/test_base_lots.py` (lot raté sans aucune ligne restante, connexion sortie de la transaction ; lot réussi ; lot raté puis lot réussi). 125 tests (hors tests d'écran).
- Jamais essayé sur la vraie installation.

## 0.8.3 — 23 novembre 2026 (listes déroulantes lisibles en sombre)

- **Listes déroulantes illisibles sur PC** (constaté par Julien dans Dîme, 23/11/2026) : la liste ouverte d'un `<select>` gardait un fond blanc tout en reprenant le texte crème de l'appli. `frontend/src/app.css` reprend le bloc du socle 0.12.2 (« Listes déroulantes (socle 0.12.2) ») : choix aux couleurs des menus, titres de groupe en gras, choix désactivés en gris.
- Jamais essayé sur la vraie installation.

## 0.8.2 — 22 novembre 2026 (barre d'onglets collée en bas)
- **iPhone : barre d'onglets collée au bord bas**, sur toute la largeur, au lieu de la pilule flottante (demande de Julien, 22/11/2026, pour toutes les applis maison ; socle 0.12.1). Le rail des PC ne change pas.
- **Jamais essayé sur la vraie installation.**

## 0.8.1 — 20 novembre 2026 (socle 0.11.1)
- Copies communes du socle 0.11.1 : sur une fiche « Connexion », le titre devient « Pour le relier » quand le réglage se fait dans Réglages de l'appli (et non dans la stack).
- **Jamais essayé sur la vraie installation.**

## 0.8.0 — 20 novembre 2026 (fiches « Connexion » communes, contrat 3)
- **Écran Connexion commun** (`frontend/src/lib/services/Services.svelte` et `FicheService.svelte`, copies du socle 0.11.0, empreintes contrôlées par les tests) : trois services, donc trois fiches dépliées, chacune avec son état en mots, **Ce qui est lu**, **Ce qui est écrit**, « Pour le relier, dans la stack » et **Vérifier**. L'ancien `pages/Services.svelte` (tuiles) est retiré.
- **Nouvelles routes** (module commun `maison.py`, contrat 3) : `GET /api/maison/services` et `POST /api/maison/services/{id}/verifier`, ouvertes à la session ou à la clé de l'Anneau (`ANNEAU_CLE`, nouvelle variable ; vide : l'Anneau ne lit pas les fiches ; `MAISON_JETON` ne les ouvre pas). Le GET ne lance aucun essai ; au plus un essai par service toutes les 30 s.
- **Services** et ce que fait « Vérifier » (une lecture courte, jamais d'écriture, jamais d'appel payant) :
  - `mistral` (Mistral OCR, `SCRIPTORIUM_MISTRAL_CLE`) : lit la liste des modèles (`GET /v1/models`), gratuite ; aucune page n'est envoyée, rien n'est facturé. La fiche reprend le modèle, l'estimation par page, le plafond par livre et les pages facturées ; date de la dernière lecture tirée du journal.
  - `pc-calcul` (PC de calcul, `SCRIPTORIUM_JETON_CALCUL`) : lit seulement la date du dernier passage du PC, notée par la porte `/calcul` ; Scriptorium n'appelle jamais le PC, Vérifier ne peut donc pas le réveiller. « Répond » s'il est passé il y a moins de 10 minutes. **Guide complet**, au format de « IA du PC » de Gazette : réglages lus (sens de la liaison, jeton réglé ou non, adresse à mettre dans le `.env` du PC, dernier passage, moteur, pages en attente, rythme), « Allumer normalement », « En cas de problème » (messages des journaux du conteneur et commandes `docker compose -f calcul.yml …` à taper dans PowerShell), « Installation (une seule fois) » repris de `pc/LISEZMOI.md`.
  - `grimmory` (Grimmory, `SCRIPTORIUM_BOOKDROP`) : le dossier d'import existe et est inscriptible (`os.access`), **sans plus y écrire de fichier d'essai** ; un dépôt réussi vaut essai ; date du dernier dépôt tirée du journal.
- Aucun geste qui écrit sur les fiches : « Faire lire » et « Déposer dans Grimmory » restent sur la fiche de chaque livre.
- **Dossier de données** : ce n'est pas un service ; il quitte Connexion pour Réglages (nouvelle section, route `GET /api/dossier`, session).
- **Anciennes routes gardées une version** : `GET /api/services` et `POST /api/services/mistral/verifier` (ce dernier note aussi son résultat sur la fiche) : **à retirer à la version suivante (0.9.0)**.
- `maison.py` du socle 0.11.0 (contrat 3). `ANNEAU_CLE` ajoutée à `docker-compose.yml` et `.env.example`.
- Tests : `tests/test_fiches_connexion.py` (forme du contrat 3, accès session ou `ANNEAU_CLE`, pas relié sans essai, copies non retouchées, Mistral sans appel payant, PC jamais appelé et guide complet, Grimmory vérifié sans écrire, dossier dans Réglages) ; test d'écran adapté. 137 tests.
- **Jamais essayé sur la vraie installation.**

## 0.7.0 — 18 novembre 2026 (santé des tâches de fond)
- **Tâches suivies** (module commun `maison.TACHES`, lues dans `/health` et par la veille de l'Anneau) : `purge-corbeille` (régulière, 3 600 s ; elle passe dans le fil de travail, elle dit donc aussi si ce fil est mort), `decoupe`, `lecture-mistral` et `pdf-a5` (à la demande : une découpe ou une lecture peut durer longtemps ; « erreur » si la dernière s'est arrêtée sur une erreur imprévue, ou si le dernier PDF A5 a raté), `copie-des-bases` (régulière, 86 400 s). Le comportement ne change pas : les erreurs restent notées au journal et sur la fiche du livre.
- **Copie des bases** : chaque nuit à 02:20 (heure de Paris, quel que soit le fuseau du conteneur), copie cohérente de `scriptorium.db` (API de sauvegarde de SQLite, contrôle d'intégrité) dans `<données>/copies/scriptorium-derniere.db`, écrasée chaque nuit (Hyper Backup tient l'historique) ; résultat dans `<données>/copies/copie.json`.
- **`/health`** : ajoute `version_socle`, `taches` et `copie_base` ; rien d'existant ne change. Les messages d'erreur des tâches n'apparaissent qu'avec le jeton commun (`Authorization: Bearer MAISON_JETON`) ou une session valide.
- `maison.py` du socle 0.9.1. Un seul worker uvicorn (le registre des tâches vit en mémoire).

## 0.6.7 — 18 novembre 2026 (constats moyens de l'audit)
- **M38** : supprimer un livre le met dans une corbeille pour 30 jours au lieu de tout effacer : il disparaît de la liste, sa lecture et son PDF demandés s'arrêtent, mais le PDF source, les pages et le texte relu restent sur le NAS. Une petite section « Corbeille » de l'écran Livres permet de le restaurer (`POST /api/livres/{id}/restaurer`, liste par `GET /api/corbeille`) ; la tâche de fond l'efface pour de bon après 30 jours (ligne « effacement » au journal).
- **M40** : l'EPUB, le PDF des pages et une page tournée sont écrits dans un fichier provisoire puis renommés d'un coup (`os.replace`) : un arrêt en route ne laisse plus un fichier tronqué sous le nom final. Le PDF A5 le faisait déjà.
- **M41** : l'image du PC de calcul (`pc/Dockerfile`) tourne sous un compte sans droits (`calcul`, uid 1000) ; torch et torchvision sont bornés à leur ligne actuelle (torch 2.x, torchvision 0.x), Marker reste à 2.2.0. Un volume `modeles` créé avant appartient à root : voir `pc/LISEZMOI.md`.
- `maison.py` du socle 0.8.2 (audit M3) : réglages secrets reconnus par mots, adresse avec identifiant écartée, champ `ecartes` dans la sauvegarde (noms seulement).

## 0.6.6 — 18 novembre 2026 (plafond par livre)
- **Plafond de dépense par livre** (décision du 18/11/2026, Q12 de l'audit) : réglage « Plafond de dépense par livre », 2 € par défaut (0 : pas de plafond ; 1 $ ≈ 0,90 €). Lancer une lecture ou relire une page qui ferait dépasser le plafond répond par le montant et demande « Dépasser pour ce livre » ; la lecture de fond s'arrête aussi d'elle-même avant la page de trop. Le plafond levé est noté au journal et vaut pour ce livre seulement.

## 0.6.5 — 18 novembre 2026 (cookies Secure)
- **Cookies `Secure` en https** (audit du 17/11/2026, même correctif dans toutes les applis maison) : ouverte en https (directement, derrière Tailscale Serve qui le dit par `X-Forwarded-Proto`, ou d'après l'origine de la page), l'appli pose ses cookies de session avec l'attribut `Secure` : ils ne partent jamais en clair. En http (adresse locale), rien ne change.
- `entrypoint.sh` refuse de lancer l'appli en root quand `/data` appartient à root (dossier créé par Docker) et dit le remède ; dépannage seulement : `MAISON_ROOT_ACCEPTE=oui`.

## 0.6.4 — 18 novembre 2026 (révocation du cookie commun)
- **« Se déconnecter » dans l'Anneau ferme vraiment la connexion commune** (audit du 17/11/2026, même correctif dans toutes les applis maison) : le cookie commun `maison_session` porte maintenant la génération tenue par l'Anneau (« génération.expiration.signature ») ; « Se déconnecter » l'augmente, et chaque appli la lit dans l'annuaire de l'Anneau (`/externe/services`, au plus une minute de retard) : un cookie commun d'avant la déconnexion ne vaut plus nulle part. Si l'Anneau ne répond pas, le cookie reste accepté comme avant (rien ne se bloque). **Toutes les applis doivent être à jour ensemble** ; une seule reconnexion est demandée après la mise à jour.
- Module commun `maison.py` (socle 0.8.0) : `generation_commune()`, `definir_generation_commune()` ; l'annuaire lit aussi `generation_commune` (une ancienne réponse de l'Anneau, liste seule, reste lue).

## 0.6.3 — 17 novembre 2026 — corrections de l'audit, suite

- Le texte d'une page n'est plus perdu : avant une correction enregistrée ou « Relire cette page », l'ancien texte part dans `lu/historique/` (10 versions par page). Une relecture par Mistral ne détruit plus une page corrigée à la main.

## 0.6.2 — 17 novembre 2026 (connexion plus sûre)
- **Connexion plus sûre** (audit du 17/11/2026, même correctif dans toutes les applis maison) :
  - un cookie portant un caractère non ASCII donnait une erreur 500 sur toute l'API ; il est maintenant simplement refusé ;
  - les clés qui signent les cookies (celui de l'appli et le cookie commun `maison_session` posé par l'Anneau) sont tirées du mot de passe par PBKDF2 : un cookie capté sur le réseau local ne permet plus de chercher le mot de passe à grande vitesse. **Toutes les applis doivent être à jour ensemble** ; une seule reconnexion est demandée après la mise à jour ;
  - des essais de mot de passe lancés en parallèle ne contournent plus le délai : au-delà de 30 essais en 5 minutes, tout est refusé sans comparer.
- Module commun `maison.py` (socle 0.7.0) : l'annuaire de l'Anneau est relu 30 s après un échec (avant : 10 min sans adresses après un redémarrage de la stack) ; un réglage `nan` ou infini est refusé ; un `reglages.json` abîmé est mis de côté (`.corrompu`) au lieu d'être écrasé.

## 0.6.1 — 17 novembre 2026 — corrections de l'audit

- **Bug coûteux** : une réponse inattendue de Mistral (page HTML d'un proxy, image mal encodée) ou une erreur d'écriture (disque plein) faisait relancer la lecture payante de la même page toutes les 3 secondes, sans fin. La réponse illisible est maintenant une erreur de Mistral ordinaire ; toute autre panne arrête la lecture du livre et s'affiche sur sa fiche (« Lecture arrêtée à la page … »). Relancer la lecture reprend à cette page.
- Intégration continue : l'image n'est plus publiée si les tests échouent (`docker.yml` appelle `tests.yml` avant de construire).
- Tests : 100 (dont la panne inattendue et la réponse illisible).

## 0.6.0 — 16 novembre 2026 — réglages dans l'appli, sauvegarde et restauration ; anciens noms retirés

- **Réglages d'usage dans l'appli** : la recherche en ligne de la fiche (BnF, Open Library), le prix estimé par page lue et la définition des pages découpées quittent la stack. Ils se changent dans Réglages, tuile « Usage » (`GET` et `PUT /api/reglages`, session ; une valeur du mauvais type ou hors bornes est refusée avec un message clair). Ils sont gardés dans `reglages.json` du dossier de données (`maison.Reglages`).
- **Reprise au premier démarrage** : une seule fois, chaque réglage reprend son ancienne variable si elle est posée (`SCRIPTORIUM_RECHERCHE_WEB`, `SCRIPTORIUM_PRIX_PAGE`, `SCRIPTORIUM_DPI`), avec une ligne au journal. Ensuite ces variables ne sont plus lues : l'écran Réglages fait foi.
- **Sauvegarde par l'Anneau** : nouvelle porte `GET /externe/sauvegarde`, ouverte au seul jeton commun (`MAISON_JETON` ; vide : porte fermée). Elle rend les réglages d'usage et la version, jamais un secret, une variable ou un chemin.
- **Restaurer les réglages** : nouvelle tuile dans Réglages. On choisit la date d'une sauvegarde de l'Anneau, on voit les différences (actuel → sauvegardé), on confirme. Seuls les réglages changent, même en lecture seule ; ligne au journal. Anneau injoignable ou rien à restaurer : un message clair.
- **Anciens noms retirés** : `SCRIPTORIUM_PASSWORD` n'est plus lu ; sans `MAISON_PASSWORD` (12 caractères au moins), Scriptorium ne démarre pas. `MAISON_JETON` entre dans le conteneur (pour la sauvegarde). Restent propres à l'appli : `SCRIPTORIUM_LECTURE_SEULE`, `SCRIPTORIUM_MISTRAL_CLE`, `SCRIPTORIUM_JETON_CALCUL` (le PC de calcul garde son jeton).
- Module commun `app/maison.py` au contrat 2 (copie du socle, non retouchée).
- `docker-compose.yml`, `.env.example` : plus d'ancien nom ni de variable de réglage.
- Tests : 111 (mot de passe commun seul, reprise puis variable ignorée, changement et refus des réglages, porte de sauvegarde, restauration avec un faux Anneau, Anneau injoignable, écran Réglages et Restaurer sur PC et iPhone).

## 0.5.0 — 16/11/2026 — variables communes de la maison

- **Module commun** `app/maison.py` (contrat 1, copié tel quel depuis le socle, empreinte vérifiée par les tests).
- **Mot de passe** : `MAISON_PASSWORD`, le mot de passe commun des applis. L'ancien `SCRIPTORIUM_PASSWORD` reste lu tant que `MAISON_PASSWORD` n'est pas dans la stack : rien ne change au redéploiement. Toujours 12 caractères au moins.
- **Lecture seule** : `MAISON_LECTURE_SEULE=oui` met toute la maison en lecture seule ; `SCRIPTORIUM_LECTURE_SEULE` (« oui » ou « non »), si elle est posée, l'emporte pour Scriptorium seul. Réglages et le bandeau disent d'où elle vient (« toute la maison » ou « cette appli ») ; `/api/session` et `/api/services` donnent `origine_lecture_seule`.
- **Pas de jeton commun** : Scriptorium n'échange avec aucune autre appli maison. La porte du PC de calcul garde son propre jeton (`SCRIPTORIUM_JETON_CALCUL`) : `MAISON_JETON` ne l'ouvre pas. Clé Mistral et recherche web inchangées.
- `docker-compose.yml` et `.env.example` : `MAISON_PASSWORD` et `MAISON_LECTURE_SEULE` ; l'ancien nom du mot de passe en commentaire.
- Tests : 84 (copie du module, mot de passe commun puis ancien, lecture seule de la maison et forçage par l'appli, origine annoncée, porte du PC fermée au jeton commun).

## 0.4.4 — 15/11/2026 — « Modifier la fiche » en vrai bouton

- Le lien gris « Modifier la fiche », perdu au bout de la ligne d'infos, devient un bouton (avec un crayon) à droite du titre du livre (sous le titre sur iPhone). La ligne d'infos dit « pas d'ISBN » tant qu'il n'y en a pas.

## 0.4.3 — 15/11/2026 — listes numérotées réparées, ISBN par le code-barres

- **Listes numérotées** (`fabrication.reparer_listes`) : dans un essai, l'« ordre de préparation » d'un livre de cocktails est arrivé dans l'EPUB avec ses seuls numéros (constat noté par Comptoir). Avant la mise en page, trois formes de la lecture sont remises en vraie liste (`<ol>`) : le numéro seul sur sa ligne et son texte sur la suivante ; les numéros en colonne, tous d'abord, puis les textes dans l'ordre ; « 1 Verser le gin » sans point (pas « 1 trait d'amer », qui est un ingrédient). Seule une suite 1, 2, 3… est touchée : le numéro de page de fin de page reste ignoré. Vaut pour l'EPUB et le PDF A5. **Pas vérifié sur la page réelle** : la forme exacte rendue par Mistral pour cette page n'est pas connue.
- **ISBN par le code-barres** : « Photographier le code-barres » dans la fiche ouvre l'appareil photo de l'iPhone ; la photo du dos du livre est lue sur le NAS (zxing-cpp, EAN-13 978/979 seulement), l'ISBN remplit le champ et la fiche est aussitôt cherchée. Pas besoin de HTTPS ni d'un lecteur dans Safari. Rien n'est enregistré sans « Reprendre » puis « Enregistrer la fiche ».
- Tests : 77 (trois formes de listes et ce qui n'en est pas, code-barres lu sur une photo de travers, photo sans code, code de produit qui n'est pas un ISBN, écran sur iPhone).

## 0.4.2 — 15/11/2026 — numéro de page dans l'écran de la page

- L'écran de relecture d'une page permet de changer son numéro imprimé (« Enregistrer le numéro » ; vide : sans numéro), avec son origine (« posé à la main » ou « lu par Mistral »), et d'écarter la page ou de la remettre dans le livre. Le titre et les boutons précédente/suivante suivent aussitôt.
- Un numéro qui n'est pas un nombre est refusé proprement (422 au lieu d'une erreur du serveur).
- Tests : 70 (numéro non numérique, numéro changé depuis l'écran de la page).

## 0.4.1 — 15/11/2026 — tuiles du bilan cliquables

Demande de l'utilisateur, qui lisait « À vérifier : rien » comme « rien à vérifier avec le PC ».

- Les tuiles du bilan des pages filtrent la grille : un clic ne montre que les pages manquantes (avec leur bouton « Prendre »), les trous à vérifier (et les pages qui les bordent), les pages en double, les pages sans numéro lu ; un second clic, ou « Tout montrer », montre tout. Une tuile vide n'est pas cliquable.
- « À vérifier » devient « Trous à vérifier » : il s'agit de la numérotation, pas du texte.
- Nouvelle tuile « Mots à relire (PC) » : les pages signalées par la contre-lecture, ou l'avancement du PC (« PC : 40 faites, 260 en attente »), ou « pas de PC ».
- Test d'écran du filtre (69 tests).

## 0.4.0 — 15/11/2026 — fiche par l'ISBN, couverture, PDF A5

- **Fiche du livre** : éditeur, année et ISBN en plus du titre et de l'auteur (plusieurs auteurs séparés par des virgules). L'ISBN est vérifié (clé de contrôle) et gardé en ISBN-13 ; un ISBN-10 est converti.
- **Chercher la fiche par l'ISBN** (`app/notice.py`) : l'ISBN tapé, ou à défaut celui repéré dans le texte lu des 12 premières et 8 dernières pages (page de copyright, dos). Recherche au catalogue général de la BnF (API SRU, critère `bib.fuzzyISBN`), puis sur Open Library. La fiche trouvée est **proposée** (« Reprendre dans la fiche »), jamais enregistrée d'office. Lecture seule ; `SCRIPTORIUM_RECHERCHE_WEB=non` coupe la recherche. Le code-barres lu à l'iPhone n'est pas fait : l'ISBN se tape ou se trouve dans le texte.
- **Couverture** : « Prendre comme couverture » sur n'importe quelle page (par défaut : la première page gardée). Elle sert à l'EPUB (vraie couverture, vue par Grimmory et la liseuse) et au PDF.
- **EPUB** : ISBN (`urn:isbn`), éditeur, année, un `dc:creator` par auteur, mention de la recomposition par Scriptorium.
- **PDF A5 soigné** (`app/pdf_livre.py`, WeasyPrint) : même texte que l'EPUB, en EB Garamond (polices incluses, licence OFL) ; couverture pleine page, page de titre, sommaire avec numéros de page, titre courant et folio, numéro de la page du livre papier en marge, page gardée en image sur sa propre page, titres jamais seuls en bas de page, listes d'ingrédients non coupées, colophon. Fabriqué en tâche de fond (« Mettre en page un PDF A5 », puis « PDF A5 » à télécharger). Le PDF d'archive des images de pages reste à côté. Le PDF A5 n'est pas déposé dans Grimmory (une seconde fiche du même livre).
- **Ingrédients** : « Complétez avec… » est reconnu comme une ligne d'ingrédient (avant, seul « Compléter » l'était, et la liste entière restait en paragraphe), dans l'EPUB comme dans le PDF.
- Image Docker : pango et harfbuzz pour WeasyPrint (environ 40 Mo de plus).
- Tests : 68 au total (ISBN, BnF et Open Library simulées, recherche coupée, fiche refusée si ISBN faux, métadonnées et couverture de l'EPUB, PDF A5 au format A5 avec sommaire, repères de page, page en image et ISBN, écran de la fiche et de la couverture).

## 0.3.1 — 15/11/2026 — contre-lecture par le PC (fin de la 0.3)

- **Contre-lecture par Marker sur le PC** : nouveau dossier `pc/` (`calcul.yml` pour Docker Desktop, `calcul.py`, `Dockerfile`, `LISEZMOI.md`). Le conteneur demande une page au NAS toutes les 30 s, la lit avec Marker 2.2 sur le processeur (mode « fast », modèles chargés une fois et gardés dans un volume) et renvoie le texte. Image publiée sur `ghcr.io/baloodusudouest/scriptorium-calcul` par une action à part (seulement quand `pc/` change).
- **Porte du PC** (`/calcul/travail`, `/calcul/pages/…`) : hors session, gardée par son propre jeton `SCRIPTORIUM_JETON_CALCUL` (comparaison à temps constant) ; jeton vide : porte fermée (404). Le PC ne peut que prendre une page et rendre sa lecture. Une page prise et jamais rendue (PC éteint en route) est reproposée au bout de 15 minutes. Les pages déjà lues par Mistral passent en premier.
- **Mots à relire** (`app/comparaison.py`) : le texte de Mistral et celui de Marker sont comparés mot à mot (ponctuation, mise en forme, numéros de page, lettres de marge et césures ignorés). Seules les substitutions courtes (1 à 4 mots de chaque côté) deviennent des mots à relire ; si les deux lectures se ressemblent trop peu (accord < 0,5), toute la page est signalée. La comparaison se refait à chaque nouveau texte (lecture Mistral, contre-lecture, texte corrigé).
- **Écran de relecture** : au-dessus du texte, la liste des mots à relire (« vermouth — Marker lit vermout ») ; toucher un mot le sélectionne dans le texte, « Prendre » met la lecture de Marker à sa place. « Page relue, rien à changer » ou « Enregistrer le texte » sortent la page de la liste. « Page suivante à relire » saute aux pages signalées. La lecture complète de Marker est dépliable sous le texte.
- **Livre** : l'étape 2 dit où en est la contre-lecture et combien de pages sont à relire (« Relire la première ») ; les vignettes signalées portent « n mots à relire ».
- **Connexion** : tuile « PC de calcul » (dernier passage, moteur, pages en attente).
- Une page tournée perd sa contre-lecture, refaite par le PC.
- Tests : 56 au total (comparaison, porte et jeton, PC simulé de bout en bout avec un faux Marker, page abandonnée reproposée, page illisible par le PC, relue ou corrigée, écran des mots à relire sur PC et iPhone). **Marker lui-même n'est pas testé ici** (trop lourd pour la CI) : l'essai réel se fait sur le PC.

## 0.3.0 — 15/11/2026 — reprise des pages manquantes et relecture page par page

Deux demandes de l'utilisateur, avancées avant la contre-lecture Marker (qui reste à faire).

- **Reprendre une page manquante à l'iPhone.** Chaque case « page manquante » a un bouton « Prendre » : sur l'iPhone il ouvre l'appareil photo (sur PC, le choix d'un fichier). Une autre page (fin du livre, cas douteux) se reprend par son numéro, sous la grille. La photo est remise droite (EXIF), recadrée sur le papier (le recadrage de la sonde, `app/capture.py`), réduite à 2400 px, puis **rangée à sa place d'après son numéro** : après la dernière page de numéro inférieur et les pages sans numéro qui la suivent (photos pleine page), avant la suivante. Elle attend ensuite la lecture par Mistral comme les autres ; son numéro, posé à la main, n'est pas remplacé. Les photos HEIC sont acceptées si `pillow-heif` est là.
- **Relecture d'une page** (`#/livre/ID/page/RANG`) : un clic sur une page ouvre l'image à gauche et le texte lu à droite (l'un sous l'autre sur iPhone), avec la page précédente et la suivante.
  - Corriger le texte et l'enregistrer : un texte corrigé à la main n'est plus jamais écrasé par une nouvelle lecture.
  - « Faire relire par Mistral » : cette seule page repart chez Mistral (le texte corrigé est alors abandonné).
  - « Recomposer (texte) » / « Garder en image » : une page gardée en image entre en image dans l'EPUB, même lue.
  - « Tourner » : un quart de tour pour une photo prise de travers ; une page déjà lue repasse « à lire ».
- Base : les pages ont une place (`ordre`, qui permet d'en insérer une entre deux), une origine (`pdf` ou `photo`), un rendu choisi et la marque « texte corrigé à la main ». Migration automatique des livres existants.
- Les images de page restent en cache une minute au lieu d'un jour (une page peut être tournée).
- Tests : 45 au total, dont photo recadrée, page insérée à sa place (au milieu, avant la première, après la dernière), photo illisible refusée, rotation, texte corrigé gardé, relecture d'une seule page, page gardée en image dans l'EPUB, et deux tests d'écran (prise d'une page manquante, relecture sur PC et iPhone).

## 0.2.4 — 15/11/2026 — icône propre

- Icône de Scriptorium à la place de celle du socle : une lettrine « S » sépia en EB Garamond (tracée en chemin, sans dépendre d'une police installée), à côté de lignes de texte, sur le fond sombre commun. `icone.svg`, `icone-180.png` et `icone-512.png` ; c'est elle que l'Anneau affiche sur la tuile.

## 0.2.3 — 14/11/2026 — EPUB lisible par Comptoir

Le livre de cocktails sera importé dans Comptoir (l'appli des cocktails). Comptoir découpe un EPUB en recettes : un titre (`h1`–`h3`), les ingrédients (liste, ou lignes qui commencent par une quantité), puis la préparation ; il garde la page d'origine de chaque recette.

- **Les pages sont regroupées en fichiers qui commencent à un titre** : une recette qui passe d'une page à l'autre n'est plus coupée en deux fichiers. Les repères de page restent dans le fil du texte. Les identifiants sont propres à chaque page, pour ne jamais se répéter dans un même fichier.
- **Les lignes d'ingrédients deviennent une vraie liste** (« 45 ml de tequila », « 1 trait de bitters », « Compléter avec du champagne ») ; les autres lignes (« VERRE : coupe ») restent des paragraphes.
- Test : une recette sur deux pages, ingrédients en liste, deux repères de page dans le même fichier, aucun identifiant en double.

## 0.2.2 — 14/11/2026 — Mistral donne les numéros de page, EPUB d'essai, pages de l'original dans l'EPUB

Constat sur le premier vrai livre : même corrigée, la lecture locale des numéros reste peu sûre. Demande de l'utilisateur : tout faire lire par Mistral, y compris le numéro de page, et pouvoir regarder un EPUB partiel.

- **La lecture par Mistral part dès la découpe**, sans attendre l'inventaire. Le numéro imprimé est repéré dans le texte rendu (une ligne qui n'est qu'un nombre : « 72 », « — 72 — », « Page 72 » ; le dernier l'emporte). Il remplace celui de Tesseract, sauf un numéro corrigé à la main. L'inventaire des pages manquantes est recalculé après chaque lecture.
- **EPUB d'essai** : seulement les pages déjà lues, à fabriquer à tout moment, même pendant la lecture. Il n'est jamais déposé dans Grimmory.
- **Pages du livre papier dans l'EPUB** : un repère discret « p. 72 » en tête de chaque page, et la liste des pages EPUB 3 (`page-list`), que KOReader sait utiliser pour afficher les numéros de l'original.
- **Le dépôt dans Grimmory attend l'inventaire confirmé** (le livre déposé doit être complet, ou accepté tel quel).
- Tests : numéro repéré dans le texte de Mistral, numéros de Mistral et pages manquantes, numéro corrigé à la main gardé, EPUB d'essai, liste des pages, archive EPUB valide.

## 0.2.1 — 14/11/2026 — numéros de page mieux lus

Constat sur le premier vrai livre : la page imprimée 72 était lue « 2 ». Dans ce livre de cocktails, la marge porte un index de lettres A à Z, et le numéro est un petit chiffre dans le coin en bas. Avec la liste blanche de chiffres, Tesseract changeait le « Z » en « 2 ».

- Seule la **dernière ligne d'encre** du bas de la page est lue (la première du haut, à défaut). Une ligne de texte (plus de trois mots, ou un bloc large de 30 % de la page) n'est pas prise pour une ligne de numéro.
- Un nombre n'est gardé que si une **lecture libre** (sans liste blanche) le confirme.
- Les bords noirs du scan ne comptent plus comme de l'encre ; la bande lue passe de 9 à 12 % de la hauteur.
- **« Relire les numéros »** : relit les numéros d'un livre déjà découpé, sans redécouper le PDF. Disponible avant la lecture par Mistral ; les numéros corrigés à la main sont remplacés, les pages écartées le restent.
- Tests : page à index de marge (numéro dans le coin, « Z » ignoré, « 5 ml » de la dernière ligne ignoré), relecture des numéros.

## 0.2.0 — 14/11/2026 — première livraison (import, inventaire, lecture, EPUB, Grimmory)

- **Import d'un livre déjà scanné**, par morceaux de 8 Mo :
  - reprise après une coupure, sans morceau en double ni trou ;
  - place disque vérifiée avant l'envoi.
- **Découpe en pages** sur le NAS (200 points par pouce), en tâche de fond qui reprend après un redémarrage.
- **Inventaire** :
  - numéros imprimés lus en local par Tesseract ;
  - pages manquantes montrées à leur place, trous à vérifier, pages en double, pages sans numéro ;
  - numéro corrigé d'un clic, page écartée ou remise ;
  - confirmation à la main.
- **Lecture par Mistral OCR** :
  - sur un clic, coût estimé affiché avant ;
  - arrêt immédiat si la clé est refusée ou le crédit épuisé ;
  - une page rendue de façon douteuse est marquée et entre dans le livre en image.
- **Fabrication** :
  - EPUB 3 recomposé : une section par page, numéros de page et lettres de marge retirés, illustrations replacées, table des matières par les titres ;
  - PDF d'archive des images de pages.
- **Dépôt dans Grimmory** : l'EPUB seul, jamais par-dessus un fichier existant, noté au journal.
- **Écrans** : Livres (lettrine sépia en EB Garamond), un livre en trois étapes (pages, lecture, livre), Connexion (Mistral, Grimmory, dossier de données), Réglages (journal).
- Lecture seule : rien n'est envoyé à Mistral et rien n'est déposé dans Grimmory.
- Retiré du socle : l'écran Synthèse et la bibliothèque de graphiques.
- Tests :
  - chemin complet d'un livre avec faux Mistral, inventaire réel par Tesseract, client Mistral, lecture seule, clé refusée ;
  - écran sur PC et iPhone (`tools/demo.py`) ;
  - en CI : Tesseract et Playwright.

## Inventaire et décisions — 14/11/2026

- `sonde/outils/inventaire.py` (`docker compose run --rm inventaire`) : pages manquantes, à vérifier, en double, et pages sans numéro d'un PDF déjà scanné. La lecture du numéro imprimé se fait en local (taches d'encre lues une à une par Tesseract) ; le PDF est lu page par page.
- Dossier : décisions prises après la sonde (Mistral d'abord avec contre-lecture locale, prise page par page, import d'un gros PDF, inventaire).

## Sonde, tour 2 — 14/11/2026

- Préparation des pages, version 2 :
  - sens de lecture trouvé par Tesseract (lecture d'un extrait dans les quatre sens) ;
  - recadrage sur le papier (clair et peu coloré), d'abord en hauteur sur toute la double page, puis en largeur page par page ;
  - coupe au pli : une bande sombre des deux côtés, pour qu'une photo sombre pleine page n'attire pas la coupe.
- Image légère : Tesseract français et numpy.
- `docs/sonde.md` : compte rendu du tour 1.

## Sonde — 14/11/2026

- `sonde/` : kit à lancer sur le PC, dans Docker Desktop.
  - Préparation des pages : PDF, JPEG, HEIC.
  - Quatre moteurs : Docling (Tesseract en français) et Marker sur le processeur ; modèle de vision par LM Studio ; Mistral OCR.
  - Rapport HTML autonome, avec les rendus côte à côte et les temps.
- Tests de la partie légère, avec de faux serveurs Mistral et LM Studio, ajoutés à GitHub Actions. `pytest.ini` limite les tests de l'appli au dossier `tests/`.

## 0.1.0 — 14/11/2026

- Squelette copié du socle 0.3.2 : FastAPI, Svelte 5, Tailwind 4, shadcn-svelte, mot de passe commun et cookie de l'Anneau, mode lecture seule, `/health`.
- Nom Scriptorium, variables `SCRIPTORIUM_PASSWORD`, `SCRIPTORIUM_DATA`, `SCRIPTORIUM_LECTURE_SEULE` et `SCRIPTORIUM_PORT`, port 8091.
- Couleur sépia papier ancien (`#c4a07a`).
- Écran « Composants » du socle retiré.
- `docs/dossier.md` : conception en six sections, issue du grill.
