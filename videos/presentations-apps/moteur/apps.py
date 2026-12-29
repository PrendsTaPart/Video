"""Données des vidéos de présentation : une entrée par application.

Chaque scène = (premiers mots dits, [plans]). Un plan = (clip, début en s[, vitesse[, cadre]]) ou ("img:chemin",).
Les cadres (x, y, l, h) sont exprimés dans une image 1080x1920 : ils ne gardent que l'écran réel de l'application.
"""
V = "communication/videos/"
M = "communication/medias/"

APPS = {
"cube-jardin": dict(
  nom="Cube Jardin", prix="2,99 €", paquet="com.braindcode.cubejardin", hook="Un rang plein… et tout fleurit !",
  icone="docs/fiche-google-play/icone-512.png", police="assets/polices/Grandstander_800ExtraBold.ttf",
  musique="assets/sons/musique_guitare.mp3", fond="assets/images/decor_printemps.webp",
  sombre="#1d4a1c", accent="#ffd23f", vif="#e8542f", mascotte=["assets/images/taupe_joie.webp","assets/images/taupe_montre.webp","assets/images/taupe_encourage.webp","assets/images/taupe_arrose.webp","assets/images/taupe_trophee.webp","assets/images/taupe_bonjour.webp"],
  decor=["assets/images/cube_%s.webp"%c for c in ("fraise","citron","mais","myrtille","chou","radis")],
  cadre=(60,480,860,1244), clips={"1":(M+"1-floraison.mp4",8.2),"2":(M+"2-combo.mp4",7.1),"3":(M+"3-pluie.mp4",8.2),"5":(M+"5-niveau.mp4",14.0),"6":(M+"6-saisons.mp4",10.9)},
  scenes=[("Un rang",[("1",0.0),("1",3.6)]),("Dans",[("5",2.4),("5",5.0)]),("Enchaîne",[("2",1.4),("2",3.5)]),("Plus de",[("3",2.3),("3",5.3)]),("Deux cents",[("5",9.9),("6",4.6)])],
  cles="plein fleurit Cube Jardin semis rangs bouquet pluie 200 niveaux chrono internet"),
"sortie-des-lucioles": dict(
  nom="Sortie des Lucioles", prix="2,99 €", paquet="com.braindcode.sortiedeslucioles", hook="Laquelle part en premier ?",
  icone="store/fr-FR/images/icone-512.png", police="assets/fonts/Baloo2.ttf", musique="assets/audio/musique.ogg", fond="assets/images/fond_3_ete.webp",
  sombre="#0d1440", accent="#ffe066", vif="#5b46d8", mascotte=["assets/images/luma_%s.webp"%c for c in ("03_pense","04_indice","07_vole","09_lanterne","02_joie","01_bonjour")], decor=["assets/images/luciole_%s.webp"%c for c in ("corail","jaune","menthe","violette","jaune","menthe")],
  cadre=(184,350,716,1276), clips={"1":(M+"video-01.mp4",11.0),"2":(M+"video-02.mp4",15.9),"3":(M+"video-03.mp4",15.0),"4":(M+"video-04.mp4",13.2),"5":(M+"video-05.mp4",13.2),"6":(M+"video-06.mp4",16.2)},
  scenes=[("Laquelle",[("1",2.4),("1",5.8)]),("Dans",[("2",4.6),("2",8.8)]),("Quatre cents",[("5",1.2),("5",4.4)]),("Un défi",[("4",0.7),("6",1.0)]),("Sans",[("3",4.2),("1",7.9)])],
  cles="premier Sortie Lucioles luciole libre s'envole 400 niveaux défi zen publicité, compte, ligne."),
"cafe-des-marees": dict(
  nom="Café des Marées", prix="7,99 €", paquet="com.braindcode.cafedesmarees", hook="Elle hérite d'un café… et d'un chat",
  icone="docs/fiche-google-play/images/icone-512.png", police="assets/fonts/Caprasimo.ttf", musique="assets/audio/musique_jour.ogg", fond="assets/decors/port.webp",
  sombre="#0f3a40", accent="#ffcf70", vif="#e2603f", mascotte=["assets/persos/maelle_joie.webp","assets/persos/boussole_neutre.webp","assets/persos/odile_joie.webp","assets/persos/maelle_surprise.webp","assets/persos/boussole_joie.webp","assets/persos/boussole_joie.webp"],
  decor=["assets/objets/%s.webp"%c for c in ("cafe_04","patisserie_05","fleurs_06","livres_05","cafe_06","patisserie_08")],
  cadre=(126,394,828,1376), clips={"1":(M+"video-1*.mp4",12.6),"2":(M+"video-2*.mp4",14.1),"3":(M+"video-3*.mp4",15.8),"4":(M+"video-4*.mp4",11.6),"6":(M+"video-6*.mp4",13.0)},
  scenes=[("Elle",[("3",1.2),("3",5.0)]),("Dans",[("1",1.0),("1",4.0)]),("Sers",[("4",0.1)]),("Puis",[("2",0.9),("2",4.9),("2",11.2)]),("Soixante",[("6",0.8),("4",8.4)])],
  cles="café... chat. Café Marées, fusionnent. port. rénove phare. 60 chapitres, publicité, ligne."),
"colonie-soleil": dict(
  nom="Colonie Soleil", prix="4,99 €", paquet="com.braindcode.coloniesoleil", hook="Touche la fleur… la colonie se réveille !",
  icone="store/fr-FR/icone-512.png", police="assets/polices/Fredoka-700.ttf", musique="assets/sons/musique.ogg", fond="assets/images/fond_0.webp",
  sombre="#4a2a10", accent="#ffd13b", vif="#3f9d3a", mascotte=["assets/images/sola_%d.webp"%i for i in (0,1,2,3,4,5)],
  decor=["assets/images/insecte_%d.webp"%i for i in (0,1,2,3,5,8)],
  cadre=(130,407,820,1466), clips={"1":(M+"video-1*.mp4",10.4),"2":(M+"video-2*.mp4",10.4),"3":(M+"video-3*.mp4",7.6),"4":(M+"video-4*.mp4",9.9),"5":(M+"video-5*.mp4",8.1),"6":(M+"video-6*.mp4",11.9)},
  scenes=[("Touche",[("1",0.0),("1",2.4)]),("Dans",[("6",1.3),("1",3.4)]),("Creuse",[("2",3.0),("1",6.6)]),("Quelle",[("3",1.2),("3",4.1)]),("Quatre saisons",[("5",3.4),("4",1.0),("4",7.6)])],
  cles="fleur, réveille Colonie Soleil, graines, fourmis. terre, chambres. image 40 mosaïques 4 30 insectes saisons, publicité."),
"pelotes-et-tricots": dict(
  nom="Pelotes & Tricots", prix="3,99 €", paquet="com.braindcode.pelotesettricots", hook="Touche une pelote… elle rejoint sa couleur !",
  icone="store/fr-FR/images/icone-512.png", police="assets/fonts/Baloo2.ttf", musique="assets/audio/music.ogg", fond="assets/images/bg_scarves.webp",
  sombre="#5a1d47", accent="#ffe07a", vif="#c2315f", mascotte=["assets/images/mascot/%s.webp"%c for c in ("joy","point","think","proud","heart","hello")],
  decor=["assets/images/balls/%d.webp"%i for i in (0,1,2,3,4,5)],
  cadre=(138,432,806,1460), clips={str(i):(M+"videos/%d-*.mp4"%i,f) for i,f in ((1,9.6),(2,13.1),(3,8.9),(5,10.5),(6,9.1))},
  scenes=[("Touche",[("1",0.3)]),("Dans",[("1",5.2),("2",4.0)]),("Attention",[("3",1.4)]),("Soixante",[("5",0.3)]),("Pas de",[("2",9.2),("6",0.0)])],
  cles="pelote... couleur Pelotes Tricots, pareilles, chat pelote 60 tricots chrono, publicité, d'internet."),
"nuit-chauve-souris": dict(
  nom="Nuit de la Chauve-Souris", prix="2,99 €", paquet="fr.braindcode.nuitdelachauvesouris", hook="Chut… la ville noire s'est endormie",
  icone="docs/fiche-google-play/images/icone-512x512.png", police="assets/polices/Baloo2-800.ttf", musique="assets/sons/ambiance_jeu.mp3", fond="assets/images/saison1.jpg",
  sombre="#15110a", accent="#ffd21f", vif="#d92a2a", mascotte=["assets/images/heros_%s.webp"%c for c in ("dort","vole","fort","gagne","vole","gagne")],
  decor=["assets/images/%s.webp"%c for c in ("cerise","etoile","fantome_coquin","fantome_peur","cerise","sac")],
  cadre=(137,384,806,1450), clips={"A":(V+"1-annonce-vertical.mp4",26.2),"R":(V+"2-regles-vertical.mp4",27.8)},
  scenes=[("Chut",[("A",11.6),("A",0.8)]),("Tu es",[("A",4.6),("A",6.3)]),("Une cerise",[("A",8.0),("R",14.6)]),("Arrête",[("A",17.0),("A",19.7)]),("Quarante",[("A",24.0,0.8),("A",13.2)])],
  cles="ville noire chauve-souris. cerises, fantômes. cerise, peur cambrioleurs, chefs. 40 missions, publicité, internet."),
"vegefruite-monde": dict(
  nom="Végéfruité Monde", prix="4,99 €", paquet="com.braindcode.vegefruitemonde", hook="Une fraise. Une mission. Sauver les graines !",
  icone="communication/store/icone-512.png", police="jeu/assets/polices/Baloo2-800.ttf", musique="jeu/assets/musique/monde.ogg", fond="jeu/assets/ecrans/titre.webp",
  sombre="#1f4d17", accent="#ffe14d", vif="#e8432e", mascotte=[], decor=[], paysage=True,
  cadre=(330,0,1200,1080), cadreH=(0,0,1920,1080), clips={"G":(V+"gameplay-16x9.mp4",56.5),"E":(V+"explore-9x16.mp4",15.6)},
  scenes=[("Une fraise",[("G",8.0),("G",12.4)]),("Dans",[("G",0.4),("G",4.4)]),("Saute",[("G",14.6),("G",18.7)]),("Esquive",[("G",39.4),("G",43.6)]),("Six héros",[("E",12.0,1,(135,500,811,710),(50,520,980,551)),("G",29.4),("G",33.6)])],
  cles="fraise, mission graines Végéfruité Monde, 3D. Saute, géant. Baron Doryphore, 6 héros publicité, internet."),
"vegefruite": dict(
  nom="Végéfruité", prix="6,99 €", paquet="com.braindcode.vegefruite", hook="Et si tes fruits faisaient leur cinéma ?", adulte=True,
  icone="store/visuels/icone-512.png", police="assets/marche/polices/Bricolage-800.ttf", musique="assets/musiques/conte.m4a", fond="assets/fonds/fond-ciel.webp",
  sombre="#3a1038", accent="#ffd42e", vif="#b8124f", mascotte=["planche:assets/trois-d/persos/%s.webp"%c for c in ("tomate-coucou","citron-danse","aubergine-fete","orange-danse","brocoli-rire","fraise-coucou")],
  decor=["assets/trois-d/objets/%s.webp"%c for c in ("etoile","couronne","bonbon","papillon","nuage","coupe")],
  cadre=(104,274,872,1620), clips={"D":(V+"demo-vertical.mp4",34.4),"B":(V+"dernier-bonbon-vertical.mp4",28.0),"I":(V+"imitateur-vertical.mp4",24.0)},
  scenes=[("Et si",[("I",1.9,1,(0,0,1080,1920)),("B",19.6,1,(0,0,1080,1920))]),("Avec",[("D",0.0,0.6),("D",3.0)]),("Change",[("D",19.6),("D",9.6),("D",24.8)]),("Ajoute",[("D",22.3)]),("Ta vidéo",[("D",29.6),("D",32.4,0.8)])],
  cles="fruits cinéma Végéfruité, histoire 3D. décor, personnages, paroles. confettis. vidéo partager."),
"suspens-legumes": dict(
  nom="Suspens & Légumes", prix="2,99 €", paquet="com.braindcode.suspenslegumes", hook="Un secret. Un héritage. Une trahison…",
  icone="docs/fiche-google-play/assets/icone-512.png", police="assets/fonts/Baloo2-800.ttf", musique="assets/musique/suspense.mp3", fond="docs/icone/sources/fond-telephone.webp",
  sombre="#24103f", accent="#ffd23a", vif="#e5392f", mascotte=["assets/acteurs/%s.webp"%c for c in ("aubergine/sournois-f","tomate/choc-o","citron/joie-f","poireau/choc-o","fraise/joie-o","tomate/joie-o")], decor=[],
  cadre=(0,0,1080,1920), clips={"L":(V+"lancement-vertical.mp4",13.4),"S":(V+"demo-studio-3-taps.mp4",10.4),"C":(V+"coffre-episode-1.mp4",53.0),"H":(V+"heritage-episode-1.mp4",55)},
  scenes=[("Un secret",[("L",6.9),("L",8.6),("L",1.7)]),("Suspens",[("L",3.4),("L",10.2)]),("À la fin",[("L",11.7,0.8),("C",46.6)]),("Crée",[("S",0.2),("S",2.7)]),("Sans",[("S",5.4)])],
  cles="secret, héritage, trahison... Suspens Légumes, 1 minute. votes épisode, trois gestes. publicité, compte."),
"clavier-magique": dict(
  nom="Clavier Magique", prix="39,99 €", paquet="com.braindcode.claviermagique", hook="Ta première chanson au piano ?", detail="Un seul achat",
  icone="docs/fiche-google-play/visuels/icone-512.png", police="assets/fonts/Baloo2-800.ttf", musique="@voix/_musique-piano.mp3", fond="assets/images/fond-verger.webp",
  sombre="#0c3a35", accent="#ffc83a", vif="#d8452f", mascotte=["assets/images/mirabelle-%s.webp"%c for c in ("salut","piano","encourage","ecoute","studio","bravo")],
  decor=[], cadre=(0,0,1080,1920), clips={"1":(V+"1-*.mp4",16.6),"2":(V+"2-*.mp4",25.6),"3":(V+"3-*.mp4",16.0),"4":(V+"4-*.mp4",25.6),"5":(V+"5-*.mp4",12.7)},
  scenes=[("Ta première",[("1",2.6),("1",9.8)]),("Avec",[("1",5.2),("2",7.0)]),("Tu hésites",[("2",15.6)]),("Quarante",[("3",2.4),("4",5.4)]),("Et un studio",[("5",3.4)])],
  cles="première piano maintenant. Clavier Magique, dorée. t'attend. 40 leçons, 52 morceaux. studio, musique."),
"album-mondial": dict(
  nom="Album Mondial", prix="4,99 €", paquet="com.braindcode.albummondial", hook="Qui se cache dans la pochette ?",
  icone="docs/fiche-google-play/visuels/icone-512.png", police="assets/fonts/Fredoka-700.ttf", musique="~album", fond="uni",
  sombre="#26067a", accent="#ffc61a", vif="#e8472f", mascotte=[], decor=["assets/drapeaux/%s.webp"%c for c in ("fr","br","jp","ca","ma","ch")],
  cadre=(0,0,1080,1920), clips={"O":(V+"1-*.mp4",2.2),"Q":(V+"2-*.mp4",21.4),"P":(V+"3-*.mp4",17.0)},
  scenes=[("Qui se",[("O",0.0,0.45)]),("Avec",[("P",10.95,0.5,(108,412,864,1508)),("P",0.1,0.7,(108,412,864,1508))]),("Joue",[("Q",1.7),("Q",10.0)]),("Complète",[("P",0.1,0.55,(108,412,864,1508)),("P",15.6,0.45,(108,412,864,1508))]),("Sans",[("Q",13.4),("Q",18.6)])],
  cles="cache pochette Album Mondial, 48 pays. drapeaux album, échange amis. publicité, compte."),
"pronoclip": dict(
  nom="Pronoclip", prix="9,99 €", paquet="com.braindcode.pronoclip", hook="Ton prono de foot, en vidéo !", adulte=True, bandeau="18+ · Aucun pari réel · Simulation · Aide : 09 74 75 13 13",
  icone="docs/fiche-google-play/images/icone-512.png", police="assets/fonts/LilitaOne.ttf", musique="~prono", fond="uni",
  sombre="#0a2a12", accent="#ffffff", vif="#0c0c0c", fondcol="#16b94a", mascotte=[], decor=[],
  cadre=(240,300,600,1100), clips={"R":(V+"07-*.mp4",49.0)},
  scenes=[("Ton prono",[("R",28.3),("R",42.6,0.85)]),("Avec",[("img:docs/ecrans/ecran-1.png",),("img:docs/ecrans/ecran-2.png",)]),("Des tirs",[("R",12.0,0.6),("R",23.5,0.75),("R",40.0,0.8)]),("Ta vidéo",[("img:docs/ecrans/ecran-3.png",),("img:docs/ecrans/ecran-4.png",)]),("Aucun",[("R",45.2,0.8),("R",16.7,0.7)])],
  cles="prono vidéo Pronoclip, match, prono. tirs, arrêts, ralentis 3D. partager. pari, argent plaisir."),
"course-des-quatre-jardins": dict(
  nom="Course des Quatre Jardins", prix="3,99 €", paquet="fr.braindcode.course_des_quatre_jardins", hook="Lance le dé ! Qui rentrera en premier ?",
  icone="docs/fiche-google-play/icone-512.png", police="assets/fonts/Grandstander.ttf", musique="assets/audio/musique_jardin.ogg", fond="assets/images/fond_printemps.webp",
  sombre="#1e4a1a", accent="#ffe14a", vif="#c9302c", mascotte=["assets/images/taupe_%s.webp"%c for c in ("sifflet","pointe","surprise","joie","salut","trophee")],
  decor=["assets/images/%s.webp"%c for c in ("de_02_fraise","pion_fraise_1","pion_citron_1","pion_myrtille_1","pion_menthe_1","de_05_menthe")],
  cadre=(0,480,1080,1440), clips={str(i):(M+"video-0%d.mp4"%i,f) for i,f in ((1,10.8),(2,11.2),(3,10.8),(5,11.1),(6,10.8))},
  scenes=[("Lance",[("1",2.7),("1",5.2)]),("Dans",[("3",0.2),("2",3.3)]),("Un tunnel",[("2",0.2),("2",8.6)]),("Jusqu'à",[("3",3.2),("1",0.2)]),("Sans",[("5",3.7),("5",6.0),("6",7.2)])],
  cles="dé premier Quatre Jardins, fruits course. tunnel, arrosoir, pluie surprises 4 joueurs, écran. publicité, compte, ligne."),
"atelier-des-merveilles": dict(
  nom="Atelier des Merveilles", prix="6,99 €", paquet="com.braindcode.atelier_des_merveilles", hook="Cet atelier dort depuis 100 ans",
  icone="docs/fiche-google-play/icone-512.png", police="assets/fonts/Baloo2-800.ttf", musique="assets/audio/atelier.ogg", fond="assets/images/zone_1_apres.webp",
  sombre="#0f3538", accent="#ffcb52", vif="#dd5a3a", mascotte=["assets/images/chouette_%s.webp"%c for c in ("dort","montre","saute","repare","applaudit","bonjour")],
  decor=["assets/images/tuile_%s.webp"%c for c in ("etoile","engrenage","goutte","cle","clochette","bobine")],
  cadre=(0,455,1080,1465), clips={str(i):(M+"film-%d-*.mp4"%i,f) for i,f in ((1,16.4),(2,18.8),(4,18.4),(5,17.9))},
  scenes=[("Cet",[("1",0.2),("4",0.3)]),("Dans",[("5",1.0),("5",4.6)]),("Aligne-en",[("2",9.6)]),("Avec",[("1",2.4),("1",8.8),("1",13.8)]),("Trois",[("5",15.2),("4",9.4)])],
  cles="atelier 100 ans. Atelier Merveilles, 3 jouets bois. 4, fusée étoiles, 12 pièces. 300 niveaux, publicité, compte."),
"course-des-toits": dict(
  nom="Course des Toits", prix="5,99 €", paquet="com.braindcode.coursedestoits", hook="La pigeonne veut tes croissants !",
  icone="docs/fiche-google-play/icone-512.png", police="outils/polices/Fredoka-Bold.ttf", musique="jeu/audio/musique_1.ogg", fond="jeu/images/cartes/fleurs_large.webp",
  sombre="#3a1f63", accent="#ffd24a", vif="#e0503a", mascotte=["jeu/images/persos/%s.png"%c for c in ("milo","nour","oscar","rosa","tao","milo")],
  decor=["jeu/images/objets/%s.png"%c for c in ("croissant","etoile","bottes","croissant","pigeon","aimant")],
  cadre=(0,640,1080,1280), clips={str(i):(M+"v%d-*.mp4"%i,f) for i,f in ((1,12.0),(2,10.7),(3,13.3),(4,12.9),(5,10.4))},
  scenes=[("Cours",[("1",0.4),("1",6.4)]),("Dans",[("5",3.2),("4",8.4)]),("File",[("3",0.4),("3",7.6)]),("Traverse",[("2",0.9),("2",3.0),("2",5.4),("2",8.2)]),("Six",[("4",0.2),("4",5.0),("4",10.4)])],
  cles="Milo croissants Course Toits, saute, roule. tyrolienne, haut. 4 quartiers, lanternes. 6 livreurs compte, ligne."),
"phare-des-brumes": dict(
  nom="Phare des Brumes", prix="5,99 €", paquet="com.braindcode.pharedesbrumes", hook="La brume veut éteindre le phare !",
  icone="docs/fiche-google-play/icone-512.png", police="assets/fonts/Fredoka-700.ttf", musique="assets/audio/musique_jeu.ogg", fond="uni", fondcol="#1b5fa8",
  sombre="#0b2550", accent="#ffd02e", vif="#e23b30", mascotte=["assets/images/brume_%s.png"%c for c in ("surprise","lanterne","montre","courage","salut","victoire")],
  decor=["assets/images/%s.png"%c for c in ("brume_ennemie_dodu","ui_etoile","bateau_voilier","brume_ennemie_filou","def_lanterne_1","bateau_vapeur")],
  cadre=(0,0,1080,1640), clips={"M":(V+"mission.mp4",15.8),"N":(V+"nuit.mp4",7.7),"T":(V+"tempete.mp4",12.6),"U":(V+"tutoriel.mp4",13.9)},
  scenes=[("La brume",[("T",1.8),("N",2.4)]),("Dans",[("U",4.4,1,(0,180,1080,1740)),("U",7.6,1,(0,180,1080,1740))]),("Guide",[("M",8.3)]),("La tempête",[("T",5.0),("T",7.9)]),("Huit",[("M",12.7),("M",3.6)])],
  cles="brume phare Phare Brumes, lanternes bateaux port. tempête faisceau 8 îles, 120 cartes, publicité, ligne."),
"riko": dict(
  nom="L'école de Riko", sous="Un enfant et une classe compris", prix="9,90 €", paquet="com.braindcode.renardeau.payant", hook="L'école… avec un lapin à lunettes ?",
  depot="riko-payant", icone="play/icone-512.png", police="assets/fonts/Baloo2-800.ttf", musique="assets/musique/aventure.mp3", fond="uni",
  sombre="#0f3327", fondcol="#1f7a4d", accent="#ffb52e", vif="#e8701a",
  mascotte=["assets/riko/riko-%s.webp"%c for c in ("eleve-tablette","cartable","eleve-marche","tableau","eleve-livre","eleve-trophee","famille","applaudit")], decor=[],
  cadre=(0,0,1080,1920), clips={k:("../l-cole-de-riko/public/aventure-riko/aventure-presentation.mp4",f) for k,f in (("A",42.8),("B",20.3),("C",58.2))},
  scenes=[("Et si",[("A",35.8),("A",39.6)]),("Voici",[("B",17.9)]),("Choisis",[("img:../l-cole-de-riko/public/captures-riko/03-ecole.webp",)]),
    ("Un prof",[("img:../l-cole-de-riko/public/captures-riko/04-lecon.webp",)]),("Ensuite",[("A",29.35,0.3),("C",53.6)]),("Une leçon",[("img:../l-cole-de-riko/public/captures-riko/05-cartes.webp",)]),
    ("Sans",[("img:../l-cole-de-riko/public/captures-riko/06-jeu-pizzas.webp",)])],
  cles="lapin lunettes école l'école Riko classe, CP sixième. prof rigolo leçon. joue kart, six mondes carte gagnée. publicité, abonnement."),
}

from lot2 import APPS2
APPS.update(APPS2)
