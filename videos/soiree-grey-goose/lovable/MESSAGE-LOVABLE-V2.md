# Brouillon · message Lovable « Soirée Grey Goose » v2

Projet : https://lovable.dev/projects/de0164a2-7478-420b-b320-f2c94d6375d0
Statut : **brouillon, non envoyé** (l'envoi direct par l'agent est bloqué : un humain envoie).
À coller tel quel dans le chat du projet Lovable.

## État constaté du projet (02/12/2026)

- Demande Grey Goose déjà envoyée le 02/12 à 14h23 (message `main:user#00000000000015#usr:U3YYZCJC`),
  réponse terminée à 14h29 (`main:agent#00000000001174#don:JWOFGCDC`, edit `edt-159cfe62-5225-44e6-9d1d-5f23e363be76`).
- Images déjà présentes dans le projet :
  - `public/assets/grey-goose/soiree-grey-goose-affiche.png` (+ .webp), 1080×1350
  - `public/assets/grey-goose/soiree-grey-goose-story.png` (+ .webp), 1080×1920
  - `public/assets/grey-goose/soiree-grey-goose-carre.png` (+ .webp), 1080×1080
  - `public/assets/grey-goose/soiree-grey-goose-banniere.png` (+ .webp), 1920×1080
  - sources : `design/grey-goose/{affiche,story,carre,banniere}.png`, `design/grey-goose/logo-villa-beach-or.png`
  - plus la banque « Noche Reggaeton » (52 JPG dans `public/assets/reggaeton/`, autre soirée)
- Non téléchargeables d'ici : l'aperçu renvoie 401, le site publié (noche-reggaeton-banque-images.lovable.app)
  ne contient pas encore ces fichiers, et `read_file` du connecteur abîme les binaires.
  D'où l'export base64 demandé en fin de message.

---

## Message à envoyer

Nouvelle version (v2) des visuels « Soirée Grey Goose à la Villa Beach ». Garde les 4 visuels actuels tels quels, et ajoute une série v2 centrée sur la bouteille.

### Illustration à générer (sans texte, sauf l'étiquette)
Illustration de la bouteille de vodka Grey Goose dans un style d'affiche de jeu vidéo d'action open-world (traits épais encrés, couleurs saturées, ciel de coucher de soleil rose-orange, néons bleu glacier, découpage en cases inclinées). La bouteille givrée est posée sur une table en bois, devant une banquette en cuir caramel et un mur végétal fleuri (le vrai décor de la Villa Beach : voir la photo de référence). La marque « GREY GOOSE » doit être bien lisible sur l'étiquette, comme sur la vraie bouteille (seul texte autorisé dans l'illustration générée). Si l'étiquette générée n'est pas nette, corrige-la en composition (texte « GREY GOOSE » posé proprement sur l'étiquette) plutôt que de laisser des lettres déformées. Aucune personne réelle, aucun logo ni nom de jeu vidéo existant.

Photo de référence (bouteille au restaurant) : https://rapido-software.s3.eu-west-3.amazonaws.com/rapidosoftware/cms/bibliotheque/bouteille-grey-goose-villa-beach
Logo Villa Beach officiel, à poser tel quel (ne pas le redessiner) : https://rapido-software.s3.eu-west-3.amazonaws.com/rapidosoftware/cms/bibliotheque/logo-villa-beach-or

### Formats (composés avec scripts/compose_grey_goose.py, textes ajoutés en composition)
- 1080×1350 → public/assets/grey-goose/v2/soiree-grey-goose-v2-affiche.png
- 1080×1920 → public/assets/grey-goose/v2/soiree-grey-goose-v2-story.png
- 1080×1080 → public/assets/grey-goose/v2/soiree-grey-goose-v2-carre.png

Textes (titres en police condensée blanche contour noir) :
- « SOIRÉE GREY GOOSE »
- « VILLA BEACH · LISSES »
- « Places limitées · 01 84 60 20 46 »
- En bas, lisible, entièrement dans le cadre avec une marge d'au moins 40 px : « L'abus d'alcool est dangereux pour la santé, à consommer avec modération. »

Aucun texte ne doit être coupé ni sortir du cadre ; le logo Villa Beach doit rester entier.

Ajoute ces 3 visuels v2 à la page /soiree-grey-goose (section « Version 2 »), sans retirer les anciens.

### Export texte (important : je ne peux lire que des fichiers texte du dépôt)
Pour chacun des 7 PNG (les 4 actuels de public/assets/grey-goose/ et les 3 nouveaux v2), écris dans export/base64/ une copie JPEG qualité 90 à la taille d'origine, encodée en base64 (une seule ligne, sans préfixe data:), découpée en morceaux de 300 000 caractères maximum : export/base64/<nom-sans-extension>.part01.txt, .part02.txt, etc. Ajoute export/base64/manifest.txt listant pour chaque image : nom, dimensions, nombre de morceaux, sha256 du JPEG. Ne publie pas le site.

---

## Mise à jour (02/12/2026, 14h45)

- Projet mis en production (deployment `ed8197dd-e71b-4797-a3c1-0ef6499b20ac`) sur https://noche-reggaeton-banque-images.lovable.app
- Les 4 visuels v1 ont été récupérés depuis le site publié et enregistrés dans ce dossier.
- Le message v2 ci-dessus n'a pas encore été reçu par Lovable. Il reste utile pour avoir « GREY GOOSE » lisible
  sur l'étiquette (sur les visuels v1, la bouteille illustrée est vierge). La partie « Export texte » n'est plus nécessaire :
  après la v2, une nouvelle mise en production suffit pour récupérer les fichiers.
