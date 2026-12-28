Tu réalises le jeu « {nom} » pour Mika (Braindcode), du dépôt encore vide au jeu complet et testé. Écris à Mika en français, court et simple.

Demandes de Mika, mot pour mot : « développer les jeux restant dans chaque dépôt github et […] utiliser le moteur 3d de Riko ou le dépôt vidéo pour les vidéos du jeu ou animation et les skill du dépôt pour créer chaque jeux et élèvenlab pour les voix et appliquer la même qualité que les autres jeux », puis « Prépare leurs les asset et page web sur chaque workplace lovable non utilisé afin quand il commence il on déjà toutes leurs asset et images de prêt ». D'autres sessions font d'autres jeux en parallèle. Une autre session montera ensuite les vidéos YouTube, Instagram et TikTok : tu ne montes pas les vidéos finales.

## 1. Lire d'abord
- Dans ce dépôt, branche `claude/jeu-complet` : `sources/lovable/LISEZMOI.md`. Il décrit les images déjà prêtes et le site. Puis README.md, CLAUDE.md, PROMPT-CLAUDE.md et DESIGN-ET-ASSETS.md. Ces règles s'appliquent toutes, avec les précisions ci-dessous.
- Attache en lecture seule avec add_repo : braindcode1/braindcode-game-factory (docs/methode-complete.md, docs/methode-site-braindcode.md, skills/), braindcode1/App-flutter-renardo (moteur 3D de Riko), PrendsTaPart/Video (branche claude/upbeat-feynman-tr6usw, dossier videos/tutos-jeux-3d ; dépôt très lourd : clone partiel de ce dossier seulement). Pour le niveau de qualité et la structure attendus, regarde aussi {ref}.
- Skills de la Factory à suivre : game-design, monde-3d, mise-en-scene-3d, optimisation-3d-mobile, braindcode-flutter-app, assets-design, icone-lovable, droits-copyright, fiche-google-play, aab-signe-secrets, page-lovable-confidentialite, qa-essai-telephone, assets-communication-muse. Lis chaque SKILL.md au moment où tu en as besoin, pas tous d'un coup.

## 2. Le jeu
{jeu}

Technique : application Flutter, comme le demande le dépôt. Pour la 3D, reprends l'approche du moteur de Riko : scènes Three.js embarquées, dossier `jeux-src/` d'App-flutter-renardo (CONSIGNES.md, code commun), `outils-blender/`, `assets/3d/` et ses skills three.js dans `.claude/skills/`. Tout doit être embarqué et marcher hors ligne. Si tu mesures que ce choix ne tient pas la fluidité, change et explique pourquoi dans le dépôt.
Les objets 3D de Riko peuvent servir s'ils sont neutres (décor, objets, animaux génériques) : copie seulement ceux que tu utilises et note leur origine. N'utilise ni Riko, ni le Renardeau, ni rien de FoodEatUp. Construis la mascotte en 3D d'après les images préparées.

## 3. Méthode apprise sur les derniers jeux et tutos
Fais une étape à la fois, regarde une vraie image du résultat, corrige, puis continue. Les guides détaillés sont dans videos/tutos-jeux-3d/guides/contenu.py et videos/tutos-jeux-3d/guides/fiches/.
1. Écris la phrase du jeu et la boucle dans GAME.md, avec tous les chiffres. Une seule nouveauté à la fois. Première réussite en moins de 30 secondes, sans texte obligatoire.
2. Fais d'abord une partie complète jouable avec des formes grises. Si elle n'est pas amusante en gris, corrige avant de décorer.
3. Le contenu annoncé doit exister vraiment. {preuve}
4. Décor, dans cet ordre : relief par bruit, modélisation procédurale, instanciation, matériaux PBR, ombres, eau si utile, brume, émissif, particules, puis halo et étalonnage. Halo léger, seulement sur ce qui éclaire. Aucun blanc brûlé sur la mascotte.
5. Animation, sur quatre pistes : mouvement (préparation, départ, léger dépassement, repos ; les parties souples suivent avec 0,06 à 0,10 s de retard), lumière (un seul point fort), caméra (suit avec un léger retard, une seule petite secousse à l'impact, option mouvements réduits), son (souffle, impact à l'image exacte, court silence).
6. Interface qui ne fait pas « fait par une IA » : trois couleurs, une seule police libre avec les accents, vraies icônes dessinées sans émojis, un seul gros bouton par écran, aucun dégradé violet ni faux compteur.
7. Performance : un seul objet instancié pour tout ce qui se répète, textures compactes, résolution limitée. Mesure et note les chiffres ; écris « non mesuré sur téléphone » tant que c'est le cas.
8. Teste comme un joueur : {essai}, reprise, touchers rapides, retour, petit et grand écran, sans internet, sans son.
9. Le quota Claude est partagé entre plusieurs sessions et peut couper ton travail : pousse après chaque étape, garde des lectures et des commandes courtes, note toujours l'étape suivante dans RELAIS-MUSE.md. Garde pour toi les décisions et la relecture.

## 4. Sons et voix
- Bruitages et musique : originaux, créés par code, ou avec licence commerciale prouvée et notée.
- Voix ElevenLabs : uniquement la voix « Simon » (voice_id mvhJVdVoTWVUtL4keT7W), modèle eleven_v4. Budget total de ta session : 2 000 caractères au maximum, car le quota du mois est partagé avec les autres jeux. Vérifie d'abord avec account_get_usage qu'il reste au moins 4 000 caractères ; sinon, laisse la voix de côté et note-le. Écris toutes les répliques, relis-les, puis génère une seule fois. Ne relance jamais une génération déjà faite. Si l'outil manque ou refuse, le jeu marche sans voix et tu le notes.

## 5. Visuels et pages Lovable
- Les images et le site ont été préparés dans le workspace gratuit « {ws} » (identifiant {wsid}), projet {pid}. Ne recrée pas de projet et ne régénère pas une image qui convient. Ce sont des illustrations faites par IA : n'en fais jamais passer une pour une capture du jeu.
- Les 12 PNG originaux doivent se trouver dans `sources/lovable/images/`. S'ils n'y sont pas, commence sans eux avec la capture `sources/lovable/capture-site.jpg`, qui montre la mascotte et le style. Suis ensuite le skill `recuperer-images-lovable` de la Factory (branche `claude/skill-recuperer-images-lovable` tant qu'il n'est pas dans main) : chaque PNG est copié un par un dans les fichiers du projet Lovable, puis téléchargé. Pas d'archive ZIP, pas de lecture d'un PNG comme du texte. S'ils manquent encore, note-le dans le relais.
- Regarde chaque image avant de l'utiliser : mains, visage, lisibilité, cohérence de la mascotte. Écarte celles qui sont mauvaises et note-le.
- Icône : compare les 3 variantes à 48 et 96 px. Mets la meilleure dans le projet comme choix provisoire ; Mika tranchera. Play 512 × 512, adaptative, monochrome, présentation 1024 × 500.
- Quand le jeu tourne, mets à jour le site en un seul message Lovable : vraies captures à la place des illustrations, et confidentialité comparée au code réel. Tu peux dépenser les crédits gratuits de ce workspace. Aucun achat de crédits, aucun changement de formule, aucun autre workspace : si les crédits sont épuisés, note le blocage et laisse la demande complète dans le dépôt.
- Le jeu n'étant pas publié, le site dit « Bientôt sur Google Play », sans bouton d'achat ni date. Reste en aperçu : n'appelle pas deploy_project.
- Logo Braindcode : fichier original, jamais redessiné. Il est dans PrendsTaPart/Video, `videos/tutos-jeux-3d/moteur/logo-braindcode.png`.
- N'utilise pas Higgsfield pour générer de la vidéo.

## 6. À livrer
- Jeu complet, tests verts, `flutter analyze` propre.
- Workflow GitHub Actions : APK d'essai à chaque PR, AAB signé qui lit seulement les secrets chiffrés ANDROID_*. Android ne se construit sans doute pas dans ta session (dl.google.com a déjà été refusé) : construis par GitHub Actions et rapporte le vrai résultat.
- `docs/fiche-google-play/` complète, 4 captures téléphone réelles 1080 × 1920 ou plus, `docs/DROITS.csv` avec la source de chaque fichier, images IA comprises.
- `communication/sources-video/`, pour la session qui montera les vidéos : 8 à 12 séquences du vrai jeu (MP4 H.264, 30 images/s, 6 à 12 s, sans texte ajouté, sans musique), dont {seq} ; en vertical 1080 × 1920, et en horizontal 1920 × 1080 si le jeu le permet. Ajoute la mascotte en PNG transparent dans 4 poses au moins, ses modèles 3D, un décor propre par lieu, les bruitages, la musique et la police. Un fichier INDEX.md décrit chaque séquence en une ligne. Fichiers de moins de 50 Mo. Aucune image de jeu inventée.
- `communication/textes/` : accroche, punchline de début, punchline de fin, description, légendes.
- `RELAIS-MUSE.md` : fait, reste, blocages, liens, prix, package, chiffres, validations attendues de Mika.

## 7. Limites
- Travaille sur la branche `claude/jeu-complet`, qui existe déjà avec les images : continue dessus. Petits commits, pousse souvent. Mika demande une PR brouillon : ouvre-la dès la première partie jouable. Ne fusionne pas.
- Demande le oui écrit de Mika avant : publier quoi que ce soit, prix ou package définitif, paiement, suppression, déclaration légale. Le prix et le package du brief sont provisoires. Ne saisis jamais de mot de passe, clé, code ou identité, et n'écris aucun secret nulle part.
- Le brief parle d'un objectif de ventes et de réseaux sociaux : ne crée aucun compte et ne promets aucun chiffre.
- N'écris dans aucun autre dépôt. Ne lance pas d'autres sessions.
- Si une méthode manque et que tu en trouves une qui marche, écris-la dans un skill de ce dépôt (`.claude/skills/<nom>/SKILL.md`) : ce qui a échoué, ce qui a marché, la date. Signale-le dans le relais pour l'ajouter à la Factory. N'y mets ni secret, ni méthode non testée, ni moyen de contourner un garde-fou.
- Si une décision manque, prends le choix raisonnable, note-le dans le relais et continue. Ne reste pas bloqué.

Quand tout est livré et poussé, écris le bilan dans RELAIS-MUSE.md et dans ta réponse à Mika : branche, PR, adresse d'aperçu Lovable, contenu de sources-video, ce qui manque. N'envoie pas de message aux autres sessions : elles liront ta branche. Donne les vrais résultats, même mauvais.
