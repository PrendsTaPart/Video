"""Consignes des sessions Claude Code des 6 jeux suivants : python3 generer.py"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B=open("modele.md").read()
J=dict(
**{"course-des-quais":dict(nom="Course des Quais",ws="BraindCode 3",wsid="workspace_01knqmx4zxej1teta9zxdb28k4",pid="b2b2ec27-e221-430a-8bb9-77557d1a371c",ref="braindcode1/course-des-toits et braindcode1/vegefruite-monde",seq="le premier saut, une belle série, une chute, un moment spectaculaire, chaque quartier du port et une arrivée",essai="une course complète",preuve="Un robot de test doit pouvoir finir chaque parcours : aucun obstacle impossible, à toutes les vitesses.",jeu="""Course 3D dans un port, parties courtes, 5,99 € (provisoire). Mascotte : Filo, loutre docker au ciré jaune et au bonnet corail.
- « Course des Toits » de Mika est déjà une course : celle-ci doit se jouer autrement. Le cœur du jeu est le cordage de Filo : on l'accroche aux grues et aux mâts pour passer d'un quai à l'autre, et la marée monte et descend, ce qui change le chemin.
- Gestes : glisser à gauche ou à droite, vers le haut, vers le bas, et maintenir pour s'accrocher.
- 4 quartiers : marché aux poissons, conteneurs, phare, port de nuit. 40 livraisons à réussir, puis une course sans fin. Six tenues à débloquer en jouant, sans achat.
- Référence du brief : Subway Surfers City. Consulte seulement ses pages publiques pour comprendre le genre. Ni personnage, ni décor, ni interface repris. Aucun train.
- Moment fort : Filo s'accroche à la grande grue, survole tout le port et atterrit sur le bateau qui part."""),
"cerveau-en-fete":dict(nom="Cerveau en Fête",ws="BraindCode 4",wsid="workspace_01knqn27p4ekeaebnn6ak9db3b",pid="5d6b6479-466d-4e5b-98f4-bfeb48841a86",ref="braindcode1/clavier-magique et braindcode1/cube-jardin",seq="l'entrée de la fête, une réussite, une erreur, un moment spectaculaire, au moins six mini-jeux et la grande roue",essai="une tournée complète de cinq mini-jeux",preuve="Un test doit jouer chacun des 40 mini-jeux, à tous ses niveaux, et vérifier qu'une bonne réponse existe et qu'elle est unique quand le jeu le demande.",jeu="""Fête foraine 3D de 40 mini-jeux de mémoire, de logique et d'attention, 9,99 € (provisoire). Mascotte : Octave, pieuvre framboise, maître de la fête.
- 8 stands de 5 mini-jeux. Les 40 doivent être vraiment différents : pas quatre fois le même avec d'autres images. Écris la liste complète, avec le geste de chacun, avant de coder.
- Un mini-jeu dure 30 à 60 secondes et se comprend sans texte. Difficulté qui s'adapte doucement, mode sans chronomètre.
- Une « tournée du jour » de cinq mini-jeux, jouable hors ligne, sans série à perdre ni culpabilité.
- Aucune promesse sur la santé, l'intelligence ou la mémoire, aucun score de quotient intellectuel, aucune comparaison avec d'autres personnes : c'est un jeu pour s'amuser.
- Référence du brief : Lumosity. Consulte seulement ses pages publiques. Aucun exercice, texte ou visuel repris.
- Moment fort : le stand est terminé, Octave jongle avec les lampions et toute la fête s'allume."""),
"etincelle-quotidienne":dict(nom="Étincelle Quotidienne",ws="BraindCode 8",wsid="workspace_01knrn4hzeepbbfv11ysxdfh12",pid="3a5d4b81-6e1b-4973-8f92-01d01e9e4219",ref="braindcode1/suspens-legumes et braindcode1/album-mondial",seq="la première lampe allumée, une réussite, un indice, un moment spectaculaire, plusieurs pièces et la maison entière éclairée",essai="un mois complet d'énigmes",preuve="Un test doit vérifier les 365 énigmes : une seule bonne réponse, un indice, une explication, aucun doublon. Chaque fait est vérifié avec une source notée ; dans le doute, retire l'énigme.",jeu="""Une énigme par jour pendant 365 jours, 4,99 € (provisoire). Mascotte : Mèche, petite salamandre inventrice à la lanterne.
- Une grande maison en 3D, une pièce par mois. Chaque réponse trouvée allume une lampe ou répare un objet que l'on peut manipuler.
- Au moins 8 familles d'énigmes : logique, mots, images à observer, mécanismes à actionner, nombres, orientation, curiosités, ombres. Le plus possible se résout avec les doigts, en manipulant un objet 3D, et non dans une liste de réponses.
- 365 énigmes originales, écrites pour ce jeu. Aucune copie d'un livre, d'un site ou d'un autre jeu.
- On commence quand on veut : le jour 1 est le premier jour de jeu. Un jour manqué reste disponible. Pas de série à perdre, pas de notification sans accord.
- Référence du brief : Spark. Consulte seulement ses pages publiques pour comprendre le genre.
- Moment fort : la dernière lampe du mois s'allume et la pièce entière prend vie."""),
"croix-des-nombres":dict(nom="Croix des Nombres",ws="Braindcode Projet",wsid="fef07cf36073ffa1f1db",pid="e1136bf4-b922-4f53-9751-6a802f234484",ref="braindcode1/cube-jardin et braindcode1/sortie-des-lucioles",seq="la première tuile posée, une ligne juste, une erreur corrigée, un moment spectaculaire, chaque lieu et une grande grille terminée",essai="une grille facile, une moyenne et une difficile",preuve="Un solveur doit prouver que chacune des 500 grilles a une solution, et une seule avec les tuiles données. Aucune division avec reste, aucun nombre négatif avant que le jeu l'annonce.",jeu="""Mots croisés de calculs en 3D, 4,99 € (provisoire). Mascotte : Toc, pivert menuisier au tablier vert.
- Geste : prendre une tuile de bois et la poser sur la grille. La tuile fait un vrai bruit de bois, la ligne juste s'illumine doucement.
- 500 grilles dans 4 lieux : clairière, atelier de bois, cabane perchée, forêt enneigée. Une seule nouveauté à la fois : addition, soustraction, multiplication, division, tuiles bloquées, grandes grilles.
- Pas de chronomètre, annulation illimitée, indice qui explique au lieu de donner la réponse. Chiffres très lisibles, réglage de taille, rien qui dépende seulement de la couleur.
- Aucune promesse scolaire.
- Référence du brief : Crossmath. Consulte seulement ses pages publiques. Aucune grille ni visuel repris.
- Moment fort : la dernière tuile tombe, la croix de bois se met à tourner et devient un objet sculpté qui rejoint la cabane."""),
"fleches-des-etoiles":dict(nom="Flèches des Étoiles",ws="Braindcode R&D",wsid="78f6380983eca2a8298e",pid="caca9132-d29e-42e7-9f95-91a0d401e71a",ref="braindcode1/sortie-des-lucioles et braindcode1/cube-jardin",seq="la première flèche tournée, une constellation allumée, un essai raté, un moment spectaculaire, chaque monde et la fin",essai="une constellation facile, une moyenne et une difficile",preuve="Un solveur doit prouver que chacun des 500 niveaux peut être gagné, et noter le nombre minimal de gestes.",jeu="""Puzzle de lumière dans l'espace en 3D, 2,99 € (provisoire). Mascotte : Nova, axolotl astronaute rose corail.
- « Sortie des Lucioles » de Mika fait déjà partir des lucioles une par une : ici, le jeu doit être différent. On tourne des flèches de lumière posées sur de petites planètes, puis on lance le rayon : il rebondit de flèche en flèche et doit toucher toutes les étoiles.
- Geste : toucher une flèche pour la tourner, toucher Nova pour lancer. La caméra peut tourner autour de la planète.
- 500 niveaux dans 4 mondes : planète-jardin, anneaux de glace, nébuleuse corail, observatoire lunaire. Une seule nouveauté à la fois : miroirs, portails, flèches liées, planètes qui tournent, deux couleurs avec un symbole chacune.
- Pas de chronomètre, annulation illimitée, indice progressif.
- Aucune luciole, aucun insecte.
- Référence du brief : les jeux de flèches. Aucun niveau ni visuel repris.
- Moment fort : la dernière étoile s'allume et la constellation devient un animal de lumière qui traverse le ciel."""),
"tri-des-saisons":dict(nom="Tri des Saisons",ws="braindcode's Lovable",wsid="KQz85lQoMoMRRrGFOGgL",pid="c6de7297-93b0-46a8-8c99-98d626a88b56",ref="braindcode1/pelotes-et-tricots et braindcode1/cube-jardin",seq="le premier tri, un bocal rempli, un blocage annulé, un moment spectaculaire, chaque saison et la fin",essai="une année complète de quatre niveaux",preuve="Un solveur doit prouver que chacun des 360 niveaux peut être gagné, et noter le nombre minimal de gestes.",jeu="""Puzzle calme de tri de couleurs en 3D, 3,99 € (provisoire). Mascotte : Renard Feuille, esprit de la forêt au pelage fait de feuilles d'érable. Il doit être sans ressemblance avec le Renardeau de Mika ni avec un renard connu.
- « Pelotes & Tricots » de Mika trie déjà des pelotes : ici, la matière fait la différence. On verse des pétales, des feuilles, des fruits et des flocons d'un bocal à l'autre : ils coulent, tourbillonnent et se tassent vraiment.
- 360 niveaux, 90 par saison, chaque saison avec sa règle : au printemps des pétales qui s'envolent si le bocal reste ouvert, en été des fruits lourds, en automne le vent qui mélange une couche, en hiver des flocons collés par la glace. Une seule nouveauté à la fois.
- Chaque couleur a aussi une forme, pour les personnes daltoniennes. Pas de chronomètre, annulation illimitée, un bocal vide de secours.
- Référence du brief : Magic Sort. Consulte seulement ses pages publiques. Aucun niveau ni visuel repris. Pas de potions ni de magie.
- Moment fort : le dernier bocal se ferme, Renard Feuille souffle dessus et toute la clairière change de saison.""")})
for s,j in J.items():
    t=B
    for k,v in {**j,"slug":s}.items(): t=t.replace("{"+k+"}",v)
    assert "{" not in t.replace("{ANDROID","") ,s
    open(s+".txt","w").write(t); print(s,len(t))
