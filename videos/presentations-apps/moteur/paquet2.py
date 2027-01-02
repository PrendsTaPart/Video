#!/usr/bin/env python3
"""paquet2.py : range le lot 2 (30 jeux : vidéo du fil, Story, YouTube, couverture, miniature). Ne publie rien.
  paquet2.py journal <sorties> [slug...]  copie dans journal-assets/jeux/<slug>/ avec icône et captures réelles
  paquet2.py depot <sorties> <slug>...    écrit communication/ dans le dépôt du jeu : vidéos, images, sous-titres, textes, manifeste
  paquet2.py json <commit>                écrit ../journal-lot2.json (fiches à déposer en brouillon)"""
import sys, os, json, glob, shutil
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ICI)
from lot2 import APPS2, PUBS2
from paquet import public, sonde, lien
from journal import vtt
BASE=os.path.abspath(ICI+"/../../..")+"/journal-assets/jeux"
PREMIER=181  # premier numéro d'épisode libre dans le journal
F=[("pub-tiktok-1080x1920.mp4","videos","vidéo du fil","TikTok, Instagram Reel, Facebook Reel, YouTube Short"),("story-1080x1920.mp4","videos","Story","Story TikTok, Instagram, Facebook ; Short YouTube"),("youtube-1920x1080.mp4","videos","vidéo horizontale","YouTube, Facebook (fil)"),
 ("couverture-tiktok-1080x1920.jpg","images","couverture","TikTok, Reels, Shorts"),("miniature-youtube-1280x720.jpg","images","miniature","YouTube"),
 ("sous-titres-pub-fr.srt","videos","sous-titres","fil et YouTube"),("sous-titres-story-fr.srt","videos","sous-titres","Story")]
# slug : (ce qu'on fait, le fait vérifié, accroche écrite, mots-dièse)
T2={
"course-des-quais":("Cours avec Filo la loutre, lance la corde au bon moment et saute avec la marée.","40 livraisons dans quatre quartiers, sans publicité et sans internet.","Lâche trop tôt… et plouf ! 🦦","CourseDesQuais Runner JeuMobile JeuAndroid"),
"cerveau-en-fete":("Retrouve la bille, les jumeaux et l'intrus, puis rallume les stands de la fête d'Octave.","40 petits défis, sans publicité, même sans internet.","Elle est où, la bille ? 🐙","CerveauEnFete JeuDeReflexion JeuMobile JeuAndroid"),
"etincelle-quotidienne":("Chaque jour, une petite énigme rallume une fenêtre de la maison : miroirs, ombres, engrenages, carte.","365 énigmes, sans chronomètre et sans publicité.","Une énigme par jour, une fenêtre qui se rallume 🏮","EtincelleQuotidienne Enigme JeuMobile JeuAndroid"),
"convoi-arc-en-ciel":("Touche un canon, remplis les wagons de la bonne couleur et fais partir le train de Pivoine.","300 niveaux, sans publicité, même sans internet.","Tire trop vite… et c'est perdu ! 🚂","ConvoiArcEnCiel Puzzle JeuMobile JeuAndroid"),
"ferme-de-la-lune":("Sème d'un trait, guide le rayon de lune, puis offre ta récolte aux habitants.","60 étoiles à rallumer, sans attente, sans publicité et sans internet.","Dans cette ferme, tout pousse la nuit 🌙","FermeDeLaLune JeuDeFerme JeuCosy JeuAndroid"),
"fleches-des-etoiles":("Tourne les flèches, lance le rayon et rallume les constellations autour de la planète.","500 niveaux dans quatre mondes, sans publicité.","Un seul rayon pour toutes ces étoiles ✨","FlechesDesEtoiles Puzzle JeuMobile JeuAndroid"),
"tri-des-saisons":("Verse chaque couleur sur sa couleur : quand tout est rangé, la saison change dans la clairière.","360 niveaux, sans chrono et sans publicité.","Regarde bien derrière le renard ! 🦊","TriDesSaisons JeuDeTri JeuMobile JeuAndroid"),
"blocs-du-potager":("Glisse les blocs de légumes dans la terre, remplis une rangée et récolte.","400 niveaux dans huit parcelles, sans publicité.","Une pièce… et toute la rangée devient une récolte ! 🥕","BlocsDuPotager Puzzle JeuMobile JeuAndroid"),
"comptoir-en-fete-3d":("Pour les bars : les tables scannent un QR code, choisissent leur mascotte et jouent ensemble.","12 jeux et plus de 2 000 questions, rien à installer pour les joueurs.","Et si ton téléphone animait la soirée ? 🎉","ComptoirEnFete Quiz Bar Animation"),
"camping-soleil-party-3d":("Lance, saute, creuse, grille ta guimauve et monte sur scène, en équipes, sur un seul téléphone.","150 défis, de une à quatre équipes, sans publicité.","Vise bien, saute… et plouf ! 🏕️","CampingSoleilParty JeuEnFamille Camping JeuAndroid"),
"salon-21-blackjack-3d":("Apprenez le blackjack à une table en 3D : après chaque choix, l'entraîneur explique pourquoi.","Jeu de simulation réservé aux plus de 18 ans : jetons fictifs, aucun argent réel, aucun gain. Aide : Joueurs Info Service, 09 74 75 13 13.","Deux huit contre un six : vous faites quoi ?","Salon21 Strategie JeuDeCartes JeuAndroid"),
"prompt-quest-ia":("Choisis les bons mots : Bolto le robot construit exactement ce que tu as demandé.","12 mondes et 120 missions, sans publicité, même hors ligne.","Ce robot fait EXACTEMENT ce que tu écris 🤖","PromptQuestIA Prompt IA JeuAndroid"),
"port-soleil-missions-3d":("Conduis, livre, éteins les incendies et gagne les courses pour rallumer le grand phare.","80 missions dans huit quartiers, sans publicité.","Toute une ville compte sur toi 🌅","PortSoleilMissions JeuAventure JeuMobile JeuAndroid"),
"braindcode-academy":("Une chouette ingénieure t'explique comment créer ton premier jeu avec l'IA, pas à pas.","12 mondes, 60 leçons courtes et 50 prompts à copier. Un seul achat, sans abonnement et sans publicité.","Ton idée de jeu attend quoi ? 🦉","BraindcodeAcademy CreationDeJeux IA Apprendre"),
"petanque-des-cimes":("Tire la boule vers toi, vise et lâche. En montagne, le gravier freine, la glace glisse et le vent pousse.","200 terrains, 24 champions et un duel à deux, sans publicité.","Il visait bien droit… 🐐","PetanqueDesCimes Petanque JeuMobile JeuAndroid"),
"usine-des-lucioles":("Trace des tapis, pose des machines et fabrique les lanternes qui rallument la vallée.","12 ateliers et une usine à toi, sans publicité et sans internet.","Toute la vallée est dans le noir… 🏮","UsineDesLucioles JeuDUsine JeuCosy JeuAndroid"),
"echelle-de-la-lune-3d":("Pose chaque bout au bon moment : le monde rétrécit, la Lune grandit, et Nilo le petit chat grimpe avec toi.","840 bouts et 12 zones, du jardin jusqu'à la Lune, sans publicité.","Combien de bouts jusqu'à la Lune ? 🌙","EchelleDeLaLune Arcade JeuMobile JeuAndroid"),
"planete-blagues":("Fais tourner la Terre, touche un pays et écoute sa blague, ou défie un copain.","Près de 600 blagues en français, sans publicité.","Appuie… et la Terre éclate de rire ! 🌍","PlaneteBlagues Blague Humour JeuAndroid"),
"croix-des-nombres":("Des mots croisés de calculs : pose la bonne tuile de bois, et toute la ligne s'illumine.","500 grilles dans quatre lieux, avec Toc le pic-vert menuisier. Sans chronomètre et sans publicité.","5 + ? = 7. Facile… au début ! 🪵","CroixDesNombres JeuDeReflexion CalculMental JeuAndroid"),
"ascenseur-infini-3d":("Glisse Pio à gauche et à droite : l'ascenseur descend, fait ding, puis remonte, toujours plus vite.","200 trajets, 10 immeubles et un mode infini, sans publicité et sans internet.","Il tombe, tombe, tombe… 🛗","AscenseurInfini Arcade JeuMobile JeuAndroid"),
"tours-jumelles-grue-3d":("Touche l'écran au bon moment : la grue de Grutine la chouette pose chaque étage, et les deux tours grandissent ensemble.","200 chantiers et 10 quartiers, avec un mode infini et un mode zen, sans publicité et sans internet.","Deux tours, une grue, un seul doigt ! 🏗️","ToursJumellesGrue Arcade JeuMobile JeuAndroid"),
"horde-zombie-3d":("Guide Zaza et sa horde : saute, choisis la bonne porte, attrape les passants, et retourne même un bus !","320 niveaux dans 16 quartiers, un humour sans aucun sang, sans publicité et sans internet.","Un zombie. Puis dix. Puis cent ! 🧟","HordeZombie3D Runner JeuMobile JeuAndroid"),
"atelier-du-tapis-volant-3d":("Touche la bobine de la bonne couleur : le fil tisse un rang, le motif apparaît, et ton tapis s'envole.","300 tapis et 10 ateliers, avec Bobine la chouette tisserande, sans publicité et sans internet.","Tisse-le… il s'envole ! 🧵","TapisVolant JeuRelaxant JeuMobile JeuAndroid"),
"boule-de-chantier-3d":("Bibo le castor court sur le chantier : glisse sous l'énorme boule, esquive, saute, au tout dernier moment.","200 niveaux et 10 quartiers, avec un mode infini et un mode zen, sans publicité et sans internet.","Baisse la tête ! 🦫","BouleDeChantier Runner JeuMobile JeuAndroid"),
"duel-des-siecles-3d":("Dix gorilles contre cent Romains ? Choisis tes deux camps, vote, et regarde la bataille devenir un petit film.","100 personnages, 12 décors et 120 niveaux, sans aucun sang, sans publicité et sans internet.","10 gorilles contre 100 Romains : qui gagne ? 🦍","DuelDesSiecles QuiGagne JeuMobile JeuAndroid"),
"maitre-des-prompts-pro":("Prompto t'apprend à parler aux IA, métier par métier : choisis les bonnes cartes, teste ton prompt et vois ce qui manque.","10 métiers, 150 exercices et 300 modèles à copier. Un seul achat, sans abonnement.","Ton IA répond à côté ? 🤖","MaitreDesPrompts Prompt IA Android"),
"circuit-des-cimes-gt-3d":("Prends le volant d'une GT, des sommets jusqu'à la mer : passe tes licences, gagne des courses et remplis ton garage.","30 voitures, 18 circuits et 120 courses, avec pluie, neige et nuit, sans publicité et sans internet.","Virage à fond : tu freines, ou tu tentes ? 🏁","CircuitDesCimes JeuDeCourse JeuMobile JeuAndroid"),
"roulette-neon-3d":("Une simulation de roulette européenne en 3D : trois salons, six leçons sur le hasard, des limites et des pauses.","Jeu de simulation réservé aux plus de 18 ans : jetons fictifs, aucun argent réel, aucun gain. Aide : Joueurs Info Service, 09 74 75 13 13.","Où va tomber la bille ?","RouletteNeon Simulation Hasard JeuAndroid"),
"fiesta-des-tables-3d":("Pose ton téléphone au milieu de la table : mime, vote secret, duel éclair, lampion brûlant, et une couronne à gagner.","6 jeux et 800 cartes, de 2 à 12 joueurs, dès 13 ans, sans publicité et sans internet.","Un téléphone, et toute la table joue ! 🎉","FiestaDesTables JeuDeSoiree EntreAmis JeuAndroid"),
"solitaire-royal-3d":("Touche une carte, elle s'envole et trouve sa place : cinq solitaires sur une table vivante, au pied de cinq royaumes.","1000 parties toutes gagnables, 200 cartes à collectionner et un défi par jour, sans publicité et sans internet.","Encore une partie… la dernière. Promis ! 👑","SolitaireRoyal Solitaire JeuDeCartes JeuAndroid"),
"tour-infinie-3d":("Empile les blocs en rythme avec Cabriole : la tour grandit de la ville aux nuages, puis aux étoiles et jusqu'à l'espace.","200 habillages, 5 mondes et un défi par jour, sans publicité et sans internet.","Allez… encore un bloc. Juste un ! 🐐","TourInfinie Arcade JeuMobile JeuAndroid"),
"fusion-neon-3d":("Glisse un bloc vers son pareil : ils fusionnent, attirent le suivant, et tout s'enchaîne. Avec Filo, rallume la ville, enseigne après enseigne.","500 niveaux et 10 quartiers, sans publicité et sans internet.","Un seul geste… et tout s'allume ! 💡","FusionNeon Puzzle JeuMobile JeuAndroid"),
"livreur-de-nuit-3d":("Conduis le scooter de Biscotte, un raton laveur, et livre chaque colis bien droit à des clients en pyjama, sous les néons, la pluie et la neige.","60 missions et 5 quartiers, sans publicité et sans internet.","La ville dort… sauf toi ! 🛵","LivreurDeNuit Scooter JeuMobile JeuAndroid"),
"aiguilleur-des-reves-3d":("Guide des trains pleins de rêves avec Pompon, le chef de gare : touche la flèche, le train change de voie et rejoint la gare de son dessin.","200 niveaux et 10 mondes, sans publicité et sans internet.","Vite, la flèche… le rêve est en route ! 🚂","AiguilleurDesReves Train JeuMobile JeuAndroid"),
"orbites-en-folie-3d":("Lance Toupie, une petite sonde factrice : la gravité des planètes courbe son vol jusqu'à la boîte aux lettres. Bulles, portails et trou noir gourmand en chemin.","200 niveaux et 10 mondes, sans publicité et sans internet.","Tire, vise… lâche ! 🪐","OrbitesEnFolie Espace JeuMobile JeuAndroid"),
"ponts-des-vallees-3d":("Pose tes poutres, lance le train et regarde les couleurs : vert, ça tient ; rouge, ça force. Et si ça craque, on répare.","200 ponts et 10 mondes, sans publicité et sans internet.","Ça passe… ou plouf ? 🌉","PontsDesVallees Construction JeuMobile JeuAndroid"),
"regate-vents-contraires-3d":("Tourne la barre, règle la voile et remonte le vent en zigzag avec Ploc, entre les bouées et devant les autres voiliers.","200 courses et 10 mers, sans publicité et sans internet.","Le vent est contre toi ? Fonce en zigzag ! ⛵","RegateVentsContraires Voile JeuMobile JeuAndroid"),
"theatre-des-ombres-3d":("Tourne, glisse et penche l'objet devant la lampe de Lucio, la luciole : l'ombre bouge pour de vrai, puis l'image cachée prend ses couleurs.","200 tableaux et 10 spectacles, sans chrono, sans publicité et sans internet.","Ça ne ressemble à rien ? Tourne ! 🎭","TheatreDesOmbres CasseTete JeuMobile JeuAndroid"),
"funambule-des-cimes-3d":("Guide Filou, un petit loir funambule, d'une cime à l'autre : pose le doigt, il avance ; glisse, sa perche le redresse ; lève, il s'accroupit face au vent.","200 traversées et 10 mondes, sans publicité et sans internet.","Surtout… ne regarde pas en bas ! 🏔️","FunambuleDesCimes Equilibre JeuMobile JeuAndroid"),
"pompiers-des-forets-3d":("Place le camion, appelle l'avion, creuse un coupe-feu et protège la forêt avec Brindille. Sans chrono : tu réfléchis, puis le feu avance d'un pas.","200 niveaux et 10 forêts, sans publicité et sans internet.","Le vent pousse le feu… à toi de jouer ! 🚒","PompiersDesForets Reflexion JeuMobile JeuAndroid"),
"patinoire-des-pingouins-3d":("Pousse un pingouin du doigt : il glisse jusqu'à ce que quelque chose l'arrête. Évite les trous, utilise le vent et ramène toute la famille à l'igloo.","200 niveaux et 10 mondes, sans publicité et sans internet.","Ça glisse… et il ne s'arrête plus ! 🐧","PatinoireDesPingouins Reflexion JeuMobile JeuAndroid"),
"vol-des-abeilles-3d":("Dessine un courant d'air, l'essaim de Mélia le suit, et chaque fleur s'ouvre en musique avant la nuit.","200 niveaux et 10 jardins, sans publicité et sans internet.","Un doigt… et tout l'essaim s'envole ! 🐝","VolDesAbeilles Abeille JeuMobile JeuAndroid"),
"sonar-des-profondeurs-3d":("Dans le noir, le sonar de Bulo dessine la grotte. Ramasse les trésors, trouve la cloche, et la lumière revient.","200 grottes et 10 mondes, sans publicité et sans internet.","Tout est noir. Écoute… 🌊","SonarDesProfondeurs Exploration JeuMobile JeuAndroid"),
"marche-des-etoiles":("Achète ici, négocie au bon moment et revends là-bas : Troko, marchand des étoiles, voyage de planète en planète pour livrer ses commandes.","200 niveaux et 10 mondes, sans publicité et sans internet.","Une bonne affaire… dans l'espace ! 🪐","MarcheDesEtoiles Strategie JeuMobile JeuAndroid"),
"jardin-des-miroirs-3d":("Touche un miroir, il tourne, et le rayon de soleil rebondit jusqu'aux fleurs endormies. Attention aux hiboux, eux veulent dormir.","200 jardins et 10 mondes, sans publicité et sans internet.","Chut… le jardin dort. Fais entrer le soleil ! 🌻","JardinDesMiroirs CasseTete JeuMobile JeuAndroid"),
"horloger-du-temps-3d":("Remonte ou avance le temps d'un seul objet : le pont cassé se répare, la graine devient fleur, et Tilo, l'escargot horloger, peut passer.","200 niveaux et 10 mondes, sans publicité et sans internet.","Et si tu pouvais remonter le temps ? ⏰","HorlogerDuTemps CasseTete JeuMobile JeuAndroid"),
"detective-des-odeurs":("Suis la piste parfumée avec Flair, écoute les témoins, élimine les suspects et découvre qui a l'objet perdu.","200 enquêtes et 10 mondes, sans publicité et sans internet.","Mais… qui a la tarte ? 🔎","DetectiveDesOdeurs Enquete JeuMobile JeuAndroid"),
"photographe-animaux-sauvages-3d":("Cache-toi, vise, zoome et attends le geste magique : avec Pixel, la loutre photographe, remplis ton album sans jamais déranger les animaux.","200 niveaux et 10 mondes, sans publicité et sans internet.","Chut… ne bouge plus ! 📷","PhotographeDesAnimaux Nature JeuMobile JeuAndroid"),
"serrurier-coffres-enchantes":("Aligne les goupilles, tourne les runes, entraîne les engrenages : avec Cléa, la chouette serrurière, chaque coffre s'ouvre à l'oreille, sans jamais forcer.","200 coffres et 10 mondes, sans publicité et sans internet.","Un coffre… rien qu'à l'oreille ! 🗝️","SerrurierDesCoffres CasseTete JeuMobile JeuAndroid"),
"tisserand-des-saisons":("Lève les fils, choisis ta couleur et lance la navette : avec Filou, le hérisson tisserand, chaque étoffe devient une écharpe ou une voile de bateau.","200 commandes et 10 mondes, sans publicité et sans internet.","Un écureuil attend son écharpe ! 🧶","TisserandDesSaisons Tissage JeuMobile JeuAndroid"),
"archeologue-temples-perdus":("Frotte le sable, choisis le bon outil et recolle la pièce avec de l'or : Pinso, la gerboise, t'attend pour remplir le musée.","200 pièces et 10 mondes, sans publicité et sans internet.","Un trésor dort sous le sable… 🏺","ArcheologueTemplesPerdus Tresor JeuMobile JeuAndroid"),
"echecs-royaumes-vivants-3d":("Des pièces vivantes, des énigmes en un, deux ou trois coups, et un duel royal contre le jeu. Chaque royaume apporte un nouvel ami.","200 niveaux et 10 royaumes, sans publicité et sans internet.","Échec… et mat ! ♟️","EchecsRoyaumesVivants Echecs JeuMobile JeuAndroid"),
"alchimiste-potions-arc-en-ciel":("Verse, mélange, compte les doses et sers la bonne potion au bon client, avec Poulpiche, apprenti alchimiste.","200 niveaux et 10 mondes, sans publicité et sans internet.","Une potion orange ? Facile… ou presque ! 🧪","AlchimistePotions CasseTete JeuMobile JeuAndroid"),
"maitre-cerfs-volants-3d":("Un doigt, un cerf-volant, tout le ciel : attrape les rubans, dessine des figures et pose-toi en douceur avec Brise, le petit renard.","200 niveaux et 10 mondes, sans publicité et sans internet.","Le vent se lève ! 🪁","CerfVolant MaitreDesCerfsVolants JeuMobile JeuAndroid"),
"forgeron-des-volcans-3d":("Chauffe le métal, remplis le moule et démoule au bon moment, avec Tizou, le forgeron des volcans.","200 niveaux, 30 formes et 6 métaux, sans publicité et sans internet.","Trop chaud… crac ! 🌋","ForgeronDesVolcans Volcan JeuMobile JeuAndroid"),
"domino-royal-3d":("Pose le bon domino, marque des points et défie tes amis en tournoi, avec Domi, le renard qui t'explique tout.","200 niveaux et 10 salons, sans publicité et sans compte.","Plus qu'un domino… 🁫","DominoRoyal3D Dominos JeuMobile JeuAndroid"),
"shooter-bar-500":("Des fiches qui se versent sous vos yeux, dose par dose, et toujours une version sans alcool. Avec un quiz, une roue et un défi des couches où l'on peut toujours passer.","Réservé aux adultes. L'abus d'alcool est dangereux pour la santé. À consommer avec modération. 18+","Un drapeau… dans un verre ?","ShooterBar500 SansAlcool Barman QuizDrapeaux"),
"orchestre-des-pluies":("Une goutte tombe, l'anneau se ferme, tu touches la flaque : la pluie joue ta mélodie, avec Plic, la petite salamandre.","200 partitions et 10 mondes, sans publicité et sans internet.","Et si la pluie jouait avec toi ? 🌧️","OrchestreDesPluies Pluie JeuMobile JeuAndroid"),
"service-soda-3d":("Le tapis avance : tiens la pompe, lâche au bon moment et sers la bonne boisson dans le bon verre, avec Fizz, le robot du comptoir.","200 services et 10 lieux, sans publicité et sans internet.","Pile au trait ? 🥤","ServiceSoda3D Soda JeuMobile JeuAndroid"),
"origami-vivant-3d":("Plie la feuille pli après pli, dans le bon ordre : l'animal en papier prend vie et fait passer l'obstacle à Plio.","200 niveaux, 10 mondes et 24 animaux, sans publicité et sans internet.","Le papier prend vie ! 🦊","OrigamiVivant3D Origami JeuMobile JeuAndroid"),
"flipper-des-abysses-3d":("Renvoie la perle avec tes deux nageoires et rallume les créatures endormies, avec Perlin, jusqu'au gardien géant.","200 tables et 10 mondes, sans publicité et sans internet.","Réveille la mer ! 🌊","FlipperDesAbysses3D Flipper JeuMobile JeuAndroid"),
"facteur-des-souterrains-3d":("Trace le tunnel de Postine, la taupe-facteur, évite les rochers et les nappes d'eau, et livre tous les colis.","200 tournées et 10 mondes, sans publicité et sans internet.","Toc toc ! Le courrier ! 📮","FacteurDesSouterrains3D Taupe JeuMobile JeuAndroid"),
"lanternes-du-village-3d":("Fusionne les lumières avec Flammèche, le petit dragon de poche, et rallume tout le village, quartier par quartier.","200 étapes et 10 quartiers, sans publicité et sans internet.","Rallume le village ! 🏮","LanternesDuVillage3D Fusion JeuMobile JeuAndroid"),
"valise-des-voyages-3d":("Touche les objets, range-les par famille dans les pochettes et ferme la valise de Bagage, le chat voyageur.","200 valises et 10 destinations, sans publicité et sans internet.","Cette valise déborde ! 🧳","ValiseDesVoyages3D Rangement JeuMobile JeuAndroid"),
"sculpteur-de-nuages-3d":("Suis les pointillés dorés, coupe, souffle, étire et lisse : avec Nimbus, le petit mouton de brume, chaque nuage ouvre les yeux.","200 formes et 10 mondes, sans publicité et sans internet.","Sculpte un nuage ! ☁️","SculpteurDeNuages3D Nuages JeuMobile JeuAndroid"),
"drift-riviera-3d":("Appuie d'un côté, la voiture glisse de ce côté : enchaîne les virages au bord de la mer et fais grimper le combo.","20 voitures inventées, 12 zones et 60 défis, sans publicité et sans internet.","En travers… et ça tient ! 🌴","DriftRiviera3D Drift JeuMobile JeuAndroid"),
"arene-des-amis-3d":("Un seul téléphone posé à plat, jusqu'à quatre amis en même temps, chacun son coin et son gros bouton.","30 mini-jeux, sans publicité et sans internet.","Pouf ! C'est pour toi ! 🥔","AreneDesAmis3D JeuEntreAmis JeuMobile JeuAndroid"),
"royaume-des-ateliers":("Aligne les objets d'artisans, fais tourner les machines du plateau et répare les ateliers de Reine Miette.","400 niveaux et 20 ateliers, sans publicité et sans internet.","Quelle dégringolade ! 🐭","RoyaumeDesAteliers Puzzle JeuMobile JeuAndroid"),
"colibri-des-mosaiques-3d":("Touche les colibris dans le bon ordre : chacun pose les tesselles de sa couleur, et l'image cachée apparaît sous tes yeux.", "200 niveaux, 10 mondes et une mosaïque par jour, sans publicité et sans internet.", "Qu'est-ce qui se cache dessous ? 🦉", "ColibriDesMosaiques3D Mosaique JeuMobile JeuAndroid"),
"ferrailleur-des-ports-3d":("Prends les commandes d'une grue à aimant géant avec Magnéto, le crabe grutier, et trie chaque métal dans le bon wagon.", "200 niveaux et 10 ports qui reprennent vie, sans publicité et sans internet.", "Tout colle à l'aimant ! 🧲", "FerrailleurDesPorts3D Grue JeuMobile JeuAndroid"),
"reparateur-de-parapluies-3d":("Répare les parapluies panneau par panneau avec Averse le hérisson, puis penche-les du côté de la pluie pour garder tout le monde au sec.", "200 niveaux et 10 mondes, sans publicité et sans internet.", "Il pleut… vite, répare ! ☔", "ReparateurDeParapluies3D Pluie JeuMobile JeuAndroid"),
"eclusier-des-canaux-3d":("Porte, vanne, porte : avec Marinette la loutre, fais monter et descendre l'eau pour faire passer les bateaux.", "200 écluses et 10 canaux, sans publicité et sans internet.", "Comment ça monte, une péniche ? 🚢", "EclusierDesCanaux3D Peniche JeuMobile JeuAndroid"),
"patissier-des-tours-3d":("Choisis la bonne part, vise et lâche : avec Chantilly, le chat pâtissier, empile des gâteaux géants sans les faire tomber.", "200 commandes et 10 mondes, sans publicité et sans internet.", "Ouh là, ça penche ! 🎂", "PatissierDesTours3D Gateau JeuMobile JeuAndroid"),
"dresseur-de-vagues-3d":("Lève la vague d'un doigt, fais sauter Houle, la tortue surfeuse, traverse les anneaux et ramasse les perles.", "200 niveaux, 10 mondes et un album de 50 photos, sans publicité et sans internet.", "Une vague, un seul doigt ! 🌊", "DresseurDeVagues3D Surf JeuMobile JeuAndroid"),
"conducteur-de-montgolfiere-3d":("Pas de volant : avec Alizé, le renard aéronaute, monte ou descends pour trouver le bon vent et lâche tes colis en parachute.", "200 vols et 10 mondes, sans publicité et sans internet.", "Ça se conduit comment, une montgolfière ? 🎈", "ConducteurDeMontgolfiere3D Montgolfiere JeuMobile JeuAndroid"),
"plombier-des-fontaines-3d":("Tourne les tuyaux avec Robinet la grenouille, amène l'eau jusqu'à chaque jet et fais refleurir toute la place.", "200 niveaux, 10 mondes et des fontaines musicales, sans publicité et sans internet.", "La fontaine est à sec ! ⛲", "PlombierDesFontaines3D Fontaine JeuMobile JeuAndroid"),
"sonneur-des-clochers-3d":("Tire la corde quand la perle touche l'étoile : avec Campane la chouette, fais sonner les cloches et réveille tout le village.", "200 mélodies et 10 clochers, sans publicité et sans internet.", "Ding, dong ! 🔔", "SonneurDesClochers3D Cloches JeuMobile JeuAndroid"),
"tailleur-de-pierre-lunaire-3d":("Burin, scie de lumière, pointe fine : avec Sélène la chouette, taille la pierre de lune et révèle la sculpture cachée.", "200 sculptures et 10 mondes lunaires, sans publicité et sans internet.", "Qu'est-ce qui se cache dedans ? 🌙", "TailleurDePierreLunaire3D Sculpture JeuMobile JeuAndroid"),
}
ENV={"planete-blagues":"Fiche, prix et identifiant du paquet encore à décider : la vidéo n'affiche donc aucun prix."}
def copier(a,b):
    """copie ; la miniature YouTube est ramenée à 1280x720, comme son nom le dit"""
    if "miniature-youtube" in a:
        from PIL import Image
        i=Image.open(a).convert("RGB"); (i if i.size==(1280,720) else i.resize((1280,720),Image.LANCZOS)).save(b,quality=93)
    else: shutil.copyfile(a,b)
def paq(A): p=A.get("paquet") or ""; return p if "." in p and " " not in p else None
def est_public(A): return bool(paq(A)) and public(paq(A))
def captures(s):
    R="/home/user/"+APPS2[s].get("depot",s)+"/"; f=[]
    for m in ("docs/fiche-google-play/captures/*","fiche-google-play/images/telephone/*","docs/fiche-google-play/captures-telephone/*","docs/fiche-google-play/images/captures/*","docs/fiche-google-play/images/captures-telephone/*","docs/fiche-google-play/captures-punchline/*","communication/captures/*","docs/fiche-google-play/**/*telephone*","docs/fiche-google-play/**/telephone/*","docs/**/capture*"):
        f=sorted(x for x in glob.glob(R+m,recursive=True) if x.lower().endswith((".png",".jpg",".webp")) and "tablette" not in x)
        if len(f)>=3: break
    return f[:4]
def journal(O,L):
    for s in L:
        D=f"{BASE}/{s}"; os.makedirs(D,exist_ok=True)
        for f,*_ in F:
            if f.endswith("srt"): vtt(f"{O}/{s}/{f}",f"{D}/{f[:-4]}.vtt")
            else: copier(f"{O}/{s}/{f}",f"{D}/{f}")
        from PIL import Image
        i=Image.open(f"{O}/{s}/icone.png").convert("RGBA"); i.save(D+"/icone-officielle-512.png")
        for n,c in enumerate(captures(s)): shutil.copyfile(c,f"{D}/capture-{n+1}{os.path.splitext(c)[1].lower()}")
        print(s,len(captures(s)),"captures",round(sum(os.path.getsize(x) for x in glob.glob(D+"/*"))/1e6,1),"Mo")
def textes(s):
    """dictionnaire réseau -> texte, partagé avec le prompt Muse"""
    A=APPS2[s]; ph,fait,acc,tg=T2[s]; n,prix,p=A["nom"],A["prix"],paq(A); h=lambda k:" ".join("#"+t for t in tg.split()[:k]); S=PUBS2[s]["scenes"]; fin=S[-1][0].replace("...","…"); hk=S[0][0].replace("...","…")
    d=f"{prix}, sur Google Play." if prix else "Sur Google Play."; L={r:(lien(p,r) if p else "[lien Google Play à ajouter quand la fiche existe]") for r in ("instagram","facebook","tiktok","youtube")}
    ti=f"{n} · {A['hook']}"
    return {"TikTok, fil":f"{acc}\n{ph}\n{n}, {d[0].lower()+d[1:]}\n{h(4)}","Instagram, Reel":f"{acc}\n{ph}\n{fait}\n{fin}\n{d} Lien dans la bio.\n{h(4)}","Facebook, Reel ou fil":f"{acc}\n{ph}\n{fait}\n{d}\n{L['facebook']}\n{h(2)}",
     "YouTube, Short":f"Titre : {ti} #Shorts\nDescription :\n{ph}\n{fait}\n{d} {L['youtube']}\n{h(3)}",
     "YouTube, vidéo horizontale":f"Titre : {n} : le jeu en 45 secondes\nDescription :\n{hk}\n{ph}\n{fait}\n{d} {L['youtube']}\n{h(3)}",
     "Story (TikTok, Instagram, Facebook)":f"Texte à l'écran : {A['hook']}\nAutocollant lien : « Voir le jeu » → {L['instagram']}\nSondage : « Tu tentes ? » Oui / Évidemment"} if not A.get("adulte") else {
     "TikTok, fil":f"{acc}\n{ph}\n{fait}\n{n}, {d[0].lower()+d[1:]}\n{h(4)}","Instagram, Reel":f"{acc}\n{ph}\n{fait}\n{d} Lien dans la bio.\n{h(4)}","Facebook, Reel ou fil":f"{acc}\n{ph}\n{fait}\n{d}\n{L['facebook']}\n{h(2)}",
     "YouTube, Short":f"Titre : {ti} #Shorts\nDescription :\n{ph}\n{fait}\n{d} {L['youtube']}\n{h(3)}","YouTube, vidéo horizontale":f"Titre : {n} : {"500 fiches, toujours une version sans alcool" if s.startswith("shooter") else ("apprendre le blackjack" if s.startswith("salon") else "une simulation")+", sans argent réel"}\nDescription :\n{ph}\n{fait}\n{d} {L['youtube']}\n{h(3)}",
     "Story (TikTok, Instagram, Facebook)":f"Texte à l'écran : {A['hook']}\nAutocollant lien : « Voir le jeu » → {L['instagram']}\nMention : {"18+. L'abus d'alcool est dangereux pour la santé. À consommer avec modération." if s.startswith("shooter") else "18 ans et plus, jetons fictifs, aucun argent réel"}"}
def depot(O,L):
    for s in L:
        A=APPS2[s]; C=os.environ.get("DEP","/home/user")+"/"+A.get("depot",s)+"/communication"; pub=est_public(A); lig=[]
        for f,d,ty,res in F:
            os.makedirs(f"{C}/{d}",exist_ok=True); copier(f"{O}/{s}/{f}",f"{C}/{d}/{f}"); dim,du=("—",0) if f.endswith("srt") else sonde(f"{C}/{d}/{f}"); n=os.path.getsize(f"{C}/{d}/{f}")
            lig.append(f"| `{d}/{f}` | {ty} | {dim} | {f'{du:.1f} s'.replace('.',',') if du>1 else '—'} | {f'{n/1e6:.1f} Mo'.replace('.',',')if n>1e6 else f'{max(1,n//1000)} Ko'} | {res} | {'à valider' if pub else 'bloqué'} |")
        av="" if pub else "\n\n⚠️ La fiche Google Play n'était pas publique au dernier contrôle. La carte de fin dit « Disponible sur Google Play » : ne rien publier avant que la fiche soit en ligne et que le prix soit confirmé."
        if s in ENV: av+="\n\n"+ENV[s]
        doc=f"# Textes des vidéos : {A['nom']}\n\n**Rien n'est publié.** Chaque publication attend le oui écrit de Mika.{av}\n\nVoix de synthèse (ElevenLabs, « Simon ») : activer l'étiquette « contenu généré par IA » quand le réseau la propose. La couverture est aussi la première image des deux vidéos verticales.\n"
        for k,v in textes(s).items(): doc+=f"\n## {k}\n\n```text\n{v}\n```\n"
        open(f"{C}/VIDEOS-TEXTES.md","w").write(doc)
        src=sorted({c[0] for c in A["clips"].values()})
        open(f"{C}/VIDEOS-MANIFESTE.md","w").write(f"""# Manifeste des vidéos de présentation : {A['nom']}

| Fichier | Rôle | Taille | Durée | Poids | Réseaux | État |
|---|---|---|---|---|---|---|
"""+"\n".join(lig)+f"""

- **Fiche** : `{paq(A) or 'paquet à décider'}`, {'publique' if pub else '**non publique**'} au dernier contrôle. Prix écrit : {A['prix'] or 'aucun'} (non dit par la voix : il se change sans refaire l'audio).
- **Images** : vrai gameplay de ce dépôt, sans image inventée. Sources : {', '.join('`'+x+'`' for x in src)}.
- **Voix** : ElevenLabs, « Simon », une seule prise pour les trois formats. Texte exact et minutage : `videos/presentations-apps/voix/{s}-pub.json` du dépôt PrendsTaPart/Video.
- **Musique** : {"piano de fond ajouté au montage ; ce n'est pas la musique du jeu (voir le dossier du montage)." if A['musique'].startswith('@voix') else "`"+A['musique'].replace('@@','')+"`, fichier du projet."}
- **Police, icône, mascotte** : `{A['police'].replace('@@','')}`, `{A['icone']}` et les images du jeu. Logo Braindcode : fichier officiel, non modifié.
- **Refaire** : `videos/presentations-apps/moteur/rendre-lot2.sh {s}` du dépôt PrendsTaPart/Video.
""")
        print(s,"public" if pub else "bloqué")
def fiches(c):
    from PIL import Image
    U=lambda p:f"https://raw.githubusercontent.com/PrendsTaPart/Video/{c}/journal-assets/jeux/{p}"; out=[]
    for i,s in enumerate(APPS2):
        if not os.path.exists(f"{BASE}/{s}/pub-tiktok-1080x1920.mp4"): continue
        A=APPS2[s]; n=A["nom"]; ph,fait,acc,_=T2[s]; tags=["jeux-braindcode",s]; S=PUBS2[s]["scenes"]; pub=est_public(A); v="Montage Braindcode à partir du vrai gameplay, voix de synthèse ElevenLabs"
        def a(cat,t,f,src,**k): return dict(projet_slug=s,url=U(f"{s}/{f}"),categorie=cat,titre=f"{n} · {t}",source=src,tags=tags,**k)
        P=U(f"{s}/couverture-tiktok-1080x1920.jpg"); L=[a("video","Pub verticale (fil)","pub-tiktok-1080x1920.mp4",v,largeur=1080,hauteur=1920,poster=P,sous_titres=U(f"{s}/sous-titres-pub-fr.vtt")),a("video","Story verticale","story-1080x1920.mp4",v,largeur=1080,hauteur=1920,poster=P,sous_titres=U(f"{s}/sous-titres-story-fr.vtt")),
         a("video","Vidéo YouTube horizontale","youtube-1920x1080.mp4",v,largeur=1920,hauteur=1080,poster=U(f"{s}/miniature-youtube-1280x720.jpg"),sous_titres=U(f"{s}/sous-titres-pub-fr.vtt")),
         a("image","Couverture TikTok","couverture-tiktok-1080x1920.jpg","Montage Braindcode, vrais écrans",largeur=1080,hauteur=1920),a("image","Miniature YouTube","miniature-youtube-1280x720.jpg","Montage Braindcode, vrais écrans",largeur=1280,hauteur=720)]
        w,h=Image.open(f"{BASE}/{s}/icone-officielle-512.png").size
        if s!="planete-blagues": L.append(a("icone","Icône officielle","icone-officielle-512.png",f"Fichier du dépôt {s}",largeur=w,hauteur=h))
        for f in sorted(glob.glob(f"{BASE}/{s}/capture-*")): l,h=Image.open(f).size; b=os.path.basename(f); L.append(a("ecran","Capture réelle "+b[8],b,f"Capture réelle de l'application, dépôt {s}",largeur=l,hauteur=h))
        play=f"https://play.google.com/store/apps/details?id={paq(A)}" if paq(A) else "https://play.google.com/store/apps"
        pr=dict(slug=s,nom=n,categorie="moi",hook=A["hook"],punchline=S[-1][0],description=f"{ph} {fait}"+(f" Prix : {A['prix']}." if A["prix"] else ""),charte=dict(couleur_principale=A["vif"],couleur_secondaire=A["accent"],couleur_fond=A["sombre"],couleur_texte="#FFFFFF"),liens=[dict(type="android",libelle="Google Play",url=play)] if pub else [])
        pr["url"]=play
        out.append(dict(slug=s,public=pub,projet=pr,assets=L,episode=dict(episode=PREMIER+i,serie="quotidien",projet_slug=s,titre=f"{n} : {A['hook']}",video_url=U(f"{s}/pub-tiktok-1080x1920.mp4"),miniature_url=P,tags=["jeux","un jeu par jour",s],texte=f"{S[0][0]}\n\n{ph}\n{fait}\n\n{S[-1][0]}")))
    json.dump(out,open(ICI+"/../journal-lot2.json","w"),ensure_ascii=False,indent=1); print(len(out),"fiches,",sum(x["public"] for x in out),"publiques")
if __name__=="__main__":
    c,*r=sys.argv[1:]
    if c=="json": fiches(r[0])
    else: dict(journal=journal,depot=depot)[c](r[0],r[1:] or list(APPS2))
