"""Génère index.html + spec.json de chaque vidéo à partir des SPEC ci-dessous (repères = chaînes entre apostrophes)."""
import json, re, os
S = {s['slug']: s for s in json.load(open('scripts.json'))}
HEAD = '''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{titre}</title>
<link rel="stylesheet" href="../fe.css"></head><body>
<div id="stage"><div id="grid"></div><div id="scenes"></div><div id="hud"></div><div id="cap"></div></div>
<script src="cfg.js"></script><script src="../../_moteur/kit.js"></script>
<script>const EP={n};const TOT={tot};const KW={kw};
const SPEC=[
{body}
];</script>
<script src="../fe.js"></script><script>render(0);</script></body></html>
'''
COMMON_KW = ["restaurant", "FoodEatUp", "foodeatup"]
V = {}
V['01-fini-dix-applis'] = (["dix", "applications", "boucle", "système", "mots"], '''
{type:"hook",at:0,items:[{k:"big",text:"10 APPLIS ?",c:"o",size:120,x:540,y:300,at:'je n\\'aurais pas',rot:-4}]},
{type:"grid",at:'Une pour la caisse.',tiles:[["Caisse",'Une pour la caisse.'],["Résa",'Une pour les réservations.'],["Hygiène",'Une pour l\\'hygiène.'],["Fidélité",'Une pour la fidélité.'],["Stock",'Dix mots de passe,'],["Planning",['Dix mots de passe,',.1]],["Compta",['Dix mots de passe,',.2]],["Promo",['Dix mots de passe,',.3]]],shake:true,stamp:{y:330,text:"10 MOTS DE PASSE",at:'Dix mots de passe,',size:86},items:[{k:"big",text:"AUCUNE NE PARLE<br>AUX AUTRES",c:"r",size:84,y:1300,at:'et aucune qui',z:6}]},
{at:'Moi, je prendrais',items:[{k:"big",text:"1 SEUL SYSTÈME",c:"o",size:110,y:330,at:.2},{k:"step",key:"menu-digital",b:"Commande à table",s:"Menu digital",y:560,at:'La commande prise',on:'La commande prise',off:'arrive en cuisine.'},{k:"step",key:"kds",b:"Arrive en cuisine",s:"KDS Cuisine",y:750,at:'arrive en cuisine.',on:'arrive en cuisine.',off:'La vente encaissée'},{k:"step",key:"caisse-mobile",b:"Vente encaissée",s:"Caisse mobile",y:940,at:'La vente encaissée',on:'La vente encaissée',off:'Le client fidèle'},{k:"step",key:"fidelite",b:"Nourrit la fidélité",s:"Fidélité",y:1130,at:'nourrit la fidélité.',on:'nourrit la fidélité.',off:'Le client fidèle'},{k:"step",key:"marketing",b:"Le bon message",s:"Marketing",y:1320,at:'Le client fidèle',on:'Le client fidèle'}]},
{type:"loop",at:'Et tout revient',text:"MÊMES<br>CHIFFRES"},
{type:"versus",at:'Ce n\\'est pas dix',a:"10 OUTILS",b:"1 BOUCLE",bAt:'C\\'est une seule boucle.',c:"o"},
{type:"loop",at:'Ça s\\'appelle FoodEatUp.'},
{type:"cta",at:'Toutes les applis'},''')
V['02-commande-qr-cuisine-caisse'] = (["QR", "cuisine,", "cuisine", "table,", "commande,", "commande", "toute"], '''
{type:"hook",at:0,items:[{k:"big",text:"PLUS DE COURSE",c:"o",size:110,x:540,y:300,at:'mes serveurs',rot:-4}]},
{at:'Le client scanne',items:[{k:"qr",x:540,y:780,w:560,at:0},{k:"chip",key:"menu-digital",x:540,y:330,at:.3}]},
{at:'La carte s\\'ouvre,',items:[{k:"tab",shot:"menu-digital-L5",y:760,at:0,out:'il commande.'},{k:"tab",shot:"menu-digital-L2",y:760,at:'il commande.'},{k:"chip",key:"menu-digital",y:380,at:.2}]},
{at:'Le ticket part',items:[{k:"phone",shot:"kds-0",x:540,y:820,w:470,at:0},{k:"chip",key:"kds",y:300,at:.2},{k:"card",h:"KDS Cuisine",key:"kds",t:"Table 7",tag:"En attente",tc:"r",s:"attend depuis trop longtemps",x:540,y:1180,at:'Le cuisinier voit',anim:"pulse"}]},
{at:'Et le serveur encaisse',items:[{k:"phone",shot:"caisse-mobile-6",y:820,w:470,at:0},{k:"chip",key:"caisse-mobile",y:300,at:.2},{k:"badge",text:"Encaissé à table ✓",c:"g",x:540,y:1240,at:'sur son téléphone.'}]},
{at:'Personne n\\'a recopié',items:[{k:"big",text:"0 LIGNE<br>RECOPIÉE",c:"b",size:140,y:780,at:.1}]},
{type:"chain",at:'Menu digital,',y0:520,steps:[{key:"menu-digital",b:"Le client commande",at:'Menu digital,'},{key:"kds",b:"La cuisine prépare",at:'KDS Cuisine,'},{key:"caisse-mobile",b:"Le serveur encaisse",at:'Caisse mobile.'}]},
{type:"loop",at:'Trois applis,',keys:["menu-digital","kds","caisse-mobile"],text:"1 SEULE<br>COMMANDE",iw:190},
{type:"cta",at:'Toutes les applis'},''')
V['03-fidelite-boucle'] = (["rachèterais", "points.", "points", "dessert.", "valide.", "revient,", "boucle", "moins"], '''
{type:"hook",at:0,items:[{k:"big",text:"NE PLUS RACHETER<br>SES CLIENTS",c:"o",size:84,x:540,y:310,at:'je ne rachèterais'}]},
{at:'Chaque client servi',items:[{k:"person",x:540,y:700,w:380,at:0,shirt:"#FFA500",hair:"#5a3a22",anim:"bob"},{k:"badge",text:"Une trace",c:"b",x:540,y:1080,at:'laisserait une trace.'}]},
{at:'Il paie,',items:[{k:"tab",shot:"fidelite-L6",y:760,at:0},{k:"chip",key:"fidelite",y:380,at:.2},{k:"badge",text:"+ points",c:"g",x:800,y:1100,at:'il gagne ses points.',rot:-5}]},
{at:'La roue cadeaux',items:[{k:"tab",shot:"fidelite-L5",y:760,at:0,out:'un dessert.'},{k:"tab",shot:"fidelite-L1",y:760,at:'un dessert.'},{k:"badge",text:"Dessert offert",x:540,y:1110,at:['un dessert.',.3]}]},
{at:'Trois mois sans',items:[{k:"big",text:"3 MOIS<small>sans le voir</small>",c:"o",size:150,y:420,at:0},{k:"card",h:"Fidélité · clients absents",key:"fidelite",t:"Sarah",tag:"94 jours",tc:"o",y:760,at:'et la liste arrive.'},{k:"card",h:"Fidélité · clients absents",key:"fidelite",t:"Karim",tag:"101 jours",tc:"o",y:960,at:['et la liste arrive.',.2]},{k:"card",h:"Fidélité · clients absents",key:"fidelite",t:"Julie",tag:"97 jours",tc:"o",y:1160,at:['et la liste arrive.',.4]}]},
{at:'Un message part,',items:[{k:"phone",shot:"sms-0",y:780,w:460,at:0},{k:"chip",key:"sms",y:290,at:.2},{k:"badge",text:"Je valide ✓",c:"g",x:540,y:1250,at:'quand je valide.'}]},
{at:'Il revient,',items:[{k:"person",x:540,y:700,w:380,at:0,shirt:"#FFA500",hair:"#5a3a22",anim:"talk"},{k:"badge",text:"Les points repartent",c:"b",x:540,y:1080,at:'et ses points repartent.'}]},
{at:'Faire revenir coûte',items:[{k:"big",text:"5 à 7×",c:"o",size:220,y:640,at:0},{k:"big",text:"moins cher<small>que d'acquérir un nouveau client</small>",size:90,y:920,at:'moins cher'}]},
{type:"loop",at:'Fidélité, Marketing,',keys:["caisse-mobile","fidelite","marketing","sms"],text:"BOUCLE<br>FERMÉE",iw:180},
{type:"cta",at:'Toutes les applis'},''')
V['04-haccp-sans-classeur'] = (["HACCP.", "HACCP", "classeur", "panique.", "enregistré,", "horodaté,", "alerte", "fermeture."], '''
{type:"hook",at:0,items:[{k:"big",text:"OÙ EST LE CLASSEUR ?",c:"o",size:84,x:540,y:300,at:'je ne chercherais',anim:"shiver"}]},
{at:'Le contrôleur pousse',items:[{k:"person",x:540,y:720,w:360,at:0,shirt:"#4a5866",hair:"#222",anim:"sway"},{k:"badge",text:"Contrôle sanitaire",c:"r",x:540,y:360,at:.3},{k:"badge",text:"Pas de panique",c:"g",x:540,y:1120,at:'Pas de panique.',rot:-4}]},
{at:'Frigo un, trois',items:[{k:"phone",shot:"haccp-1",y:800,w:460,at:0},{k:"chip",key:"haccp",y:290,at:.2},{k:"card",h:"Jarvis · à la voix",key:"haccp",t:"« Frigo 1, 3 degrés »",x:540,y:1260,w:760,at:'je le dis'}]},
{at:'C\\'est enregistré,',items:[{k:"badge",text:"✓ Enregistré",c:"g",x:540,y:520,at:0,fx:"left"},{k:"badge",text:"✓ Horodaté",c:"g",x:540,y:760,at:'horodaté,',fx:"left"},{k:"badge",text:"✓ Rattaché au frigo",c:"g",x:540,y:1000,at:'rattaché au frigo.',fx:"left"}]},
{at:'Si une valeur',items:[{k:"card",h:"Alerte HACCP",key:"haccp",t:"Frigo 2 · 7,8 °C",tag:"Hors limite",tc:"r",y:640,at:0,anim:"pulse"},{k:"card",h:"Action à faire",key:"haccp",t:"Vérifier la porte, recontrôler",tag:"Maintenant",tc:"o",y:900,at:'avec l\\'action'}]},
{at:'Les étiquettes DLC',items:[{k:"phone",shot:"haccp-2",x:540,y:800,w:460,at:0,out:'Le nettoyage est'},{k:"phone",shot:"haccp-4",x:540,y:800,w:460,at:'Le nettoyage est'},{k:"chip",key:"haccp",text:"Étiquettes · Nettoyage",y:290,at:.2}]},
{at:'Et le dossier',items:[{k:"phone",shot:"haccp-5",y:780,w:460,at:0},{k:"badge",text:"Dossier à jour, chaque jour",c:"b",x:540,y:1290,at:'tout seul,'}]},
{type:"versus",at:'Les autres boucles',a:"LA MARGE",b:"LA FERMETURE",bAt:'Celle-ci peut',c:"r",strikeAt:999},
{type:"cta",at:'Toutes les applis'},''')
V['05-prix-fournisseur-marges'] = (["coûte", "fiches.", "fiches", "recalculent.", "marge", "seuil", "valide.", "avant"], '''
{type:"hook",at:0,items:[{k:"big",text:"COMBIEN ME COÛTE<br>CE PLAT ?",c:"o",size:84,x:540,y:310,at:'je saurais'}]},
{at:'Le prix du bœuf',items:[{k:"card",h:"Fournisseur",key:"depense",t:"Bœuf",tag:"3 hausses / an",tc:"o",y:560,at:0},{k:"card",h:"Fournisseur",key:"depense",t:"Pain",tag:"+ en janvier",tc:"o",y:800,at:'Le pain augmente'},{k:"big",text:"FICHES PAS À JOUR",c:"r",size:84,y:1100,at:'Personne ne rouvre',rot:-4}]},
{at:'Avec FoodEatUp, je change',items:[{k:"card",h:"Dépense · prix fournisseur",key:"depense",t:"Bœuf haché",tag:"16,20 €/kg",tc:"o",s:"avant : 14,90 €/kg",y:520,at:.2},{k:"badge",text:"Une seule fois",c:"b",x:540,y:780,at:'une seule fois.'}]},
{type:"chain",at:'L\\'ingrédient se met',y0:470,steps:[{key:"depense",b:"Prix fournisseur",at:0},{key:"recettes",b:"Ingrédient à jour",at:'L\\'ingrédient se met'},{key:"recettes",b:"Fiches recalculées",s:"Toutes, d'un coup",at:'Toutes les fiches'},{key:"caisse-mobile",b:"Food cost et marge",s:"par plat",at:'Le food cost'}]},
{at:'Trois plats passent',items:[{k:"card",h:"Marge par plat",key:"recettes",t:"Burger maison",tag:"sous le seuil",tc:"r",y:460,at:0},{k:"card",h:"Marge par plat",key:"recettes",t:"Tartare",tag:"sous le seuil",tc:"r",y:660,at:.2},{k:"card",h:"Marge par plat",key:"recettes",t:"Bavette frites",tag:"sous le seuil",tc:"r",y:860,at:.4},{k:"card",h:"Proposition",key:"recettes",t:"Ajuster le prix ou le grammage",tag:"à valider",tc:"o",y:1110,at:'et me propose'}]},
{at:'C\\'est moi qui',items:[{k:"badge",text:"C'est moi qui valide ✓",c:"g",x:540,y:560,at:0},{k:"big",text:"AVANT<br>LE SERVICE",c:"o",size:140,y:880,at:'Et je le sais'}]},
{type:"cta",at:'Toutes les applis'},''')
V['06-stock-rupture'] = (["vendredi", "soir.", "trente", "stock,", "stock", "commande", "valide", "rupture"], '''
{type:"hook",at:0,items:[{k:"big",text:"PLAT RETIRÉ<br>VENDREDI SOIR",c:"r",size:90,x:540,y:310,at:'je ne retirerais'}]},
{at:'Le saumon fini',items:[{k:"big",text:"18 H",c:"o",size:200,y:450,at:0},{k:"card",h:"Carte du soir",key:"menu-digital",t:"Saumon grillé",tag:"Épuisé",tc:"r",y:720,at:.4},{k:"big",text:"30 COUVERTS<small>qui prennent autre chose</small>",size:110,y:1040,at:'c\\'est trente couverts'},{k:"badge",text:"… ou qui ne reviennent pas",c:"r",x:540,y:1300,at:'Ou qui ne'}]},
{type:"chain",at:'Avec FoodEatUp, chaque',y0:440,steps:[{key:"caisse-mobile",b:"Chaque vente",s:"consomme le stock",at:0},{key:"recettes",b:"Fiches techniques",s:"le bon grammage",at:'grâce aux fiches'},{key:"production",b:"Ce qui va manquer",s:"ce week-end",at:'Il lit l\\'historique,'},{key:"depense",b:"Commande fournisseur",s:"préparée",at:'et prépare la'}]},
{at:'Je valide avant',items:[{k:"badge",text:"Je valide avant l'envoi ✓",c:"g",x:540,y:760,at:0}]},
{type:"chain",at:'À la réception,',y0:560,steps:[{key:"haccp",b:"Contrôle à la réception",s:"HACCP",at:0},{key:"production",b:"Production calée",s:"sur les ventes réelles",at:'et la production'}]},
{at:'Fini la rupture',items:[{k:"big",text:"RUPTURE<br>DU SAMEDI",c:"r",size:130,y:760,at:0,strike:.5}]},
{type:"cta",at:'Toutes les applis'},''')
V['07-equipe-planning'] = (["samedi", "mardi.", "pointe", "planning", "trou,", "renfort,", "valide,", "réelle."], '''
{type:"hook",at:0,items:[{k:"big",text:"3 EN SALLE ?",c:"o",size:120,x:540,y:300,at:'je ne serais'}]},
{at:'Le mardi, douze',items:[{k:"big",text:"MARDI<small>12 couverts</small>",size:140,y:500,at:0},{k:"big",text:"SAMEDI<small>60 couverts</small>",c:"o",size:140,y:860,at:'Le samedi, soixante.'},{k:"badge",text:"Même équipe ?",c:"r",x:540,y:1180,at:'Et on fait',rot:-4}]},
{at:'Avec FoodEatUp, l\\'équipe',items:[{k:"phone",shot:"pointage-1",y:780,w:460,at:0},{k:"chip",key:"pointage",y:290,at:.2},{k:"badge",text:"Heures calculées",c:"g",x:540,y:1280,at:'et les heures'}]},
{type:"chain",at:'Le planning croise',y0:520,steps:[{key:"pointage",b:"Pointages réels",at:'les pointages réels,'},{key:"pointage",b:"Contrats",at:'les contrats,'},{key:"reservations",b:"Réservations prises",at:'et les réservations'}]},
{at:'Soixante couverts attendus,',items:[{k:"card",h:"Samedi soir",key:"reservations",t:"60 couverts attendus",tag:"Cuisine : 2",tc:"r",y:480,at:0},{k:"card",h:"Planning",key:"pointage",t:"Renfort 18 h – 23 h",tag:"proposé",tc:"o",y:720,at:'propose un renfort,'},{k:"card",h:"Planning",key:"pointage",t:"Coût du renfort",tag:"affiché",tc:"g",y:960,at:'et montre ce'},{k:"badge",text:"Je valide… ou pas",c:"g",x:540,y:1220,at:'Je valide,'}]},
{at:'Un planning fait',items:[{k:"big",text:"10 MIN<small>sur l'activité réelle</small>",c:"o",size:200,y:760,at:0}]},
{type:"cta",at:'Toutes les applis'},''')
V['08-reservations'] = (["téléphone", "service.", "geste.", "couverts", "planning", "carnet.", "soirée.", "parle."], '''
{type:"hook",at:0,items:[{k:"big",text:"LE TÉLÉPHONE<br>EN PLEIN SERVICE",c:"o",size:84,x:540,y:310,at:'le téléphone',anim:"shiver"}]},
{at:'Une réservation arrive',items:[{k:"phone",shot:"reservations-1",x:380,y:780,w:440,at:0},{k:"chip",key:"reservations",y:290,at:.2},{k:"badge",text:"✓ Confirmée",c:"g",x:820,y:560,at:'je la confirme,',fx:"right"},{k:"badge",text:"✓ Table placée",c:"g",x:820,y:760,at:'je place la',fx:"right"},{k:"badge",text:"✓ Client prévenu",c:"g",x:820,y:960,at:'je préviens le',fx:"right"}]},
{at:'Combien de couverts',items:[{k:"phone",shot:"reservations-2",y:780,w:460,at:0},{k:"chip",key:"reservations",text:"Ce soir",y:290,at:.2}]},
{type:"chain",at:'Et le planning',y0:620,steps:[{key:"reservations",b:"Couverts attendus",s:"samedi",at:0},{key:"pointage",b:"Le planning le sait",s:"déjà",at:'sait déjà'}]},
{type:"versus",at:'La réservation n\\'est',a:"UN CARNET",b:"LE DÉBUT<br>DE LA SOIRÉE",bAt:'C\\'est le début',c:"o",size:110},
{type:"loop",at:'Réservations, Pointage,',keys:["reservations","pointage","caisse-mobile"],text:"TOUT SE<br>PARLE",iw:190},
{type:"cta",at:'Toutes les applis'},''')
V['09-livraison-sans-commission'] = (["louerais", "commission", "merci.", "endroit", "cuisine.", "livreur", "fidélité", "qui"], '''
{type:"hook",at:0,items:[{k:"big",text:"MES CLIENTS<br>EN LOCATION ?",c:"o",size:90,x:540,y:310,at:'je ne louerais'}]},
{at:'Trente pour cent',items:[{k:"big",text:"30 %<small>de commission</small>",c:"r",size:220,y:640,at:0},{k:"badge",text:"Non merci",c:"g",x:540,y:1040,at:'Non merci.',rot:-5}]},
{at:'Ma carte serait',items:[{k:"card",h:"Carte · un seul endroit",key:"menu-digital",t:"Plat du jour",tag:"Mis à jour",tc:"g",y:420,at:'le plat du'},{k:"chip",key:"menu-digital",text:"Sur le site",x:540,y:660,at:'sur le site,'},{k:"chip",key:"menu-digital",text:"Sur le QR de table",x:540,y:830,at:'sur le QR'},{k:"chip",key:"livraison",text:"Dans la commande en ligne",x:540,y:1000,at:'et dans la'}]},
{at:'La commande arrive',items:[{k:"phone",shot:"kds-0",y:800,w:460,at:0},{k:"chip",key:"kds",y:290,at:.2}]},
{at:'Le livreur voit',items:[{k:"phone",shot:"livraison-1",y:800,w:460,at:0,out:'ses courses'},{k:"phone",shot:"livraison-4",y:800,w:460,at:'ses courses'},{k:"chip",key:"livraison",y:290,at:.2}]},
{at:'Et le client qui',items:[{k:"person",x:540,y:700,w:340,at:0,shirt:"#2ecc71",hair:"#1d1d1d",anim:"bob"},{k:"card",h:"Commande en direct",key:"livraison",t:"Je sais qui il est",tag:"0 % commission",tc:"g",y:1100,at:'je sais qui'}]},
{type:"loop",at:'La prochaine fois,',keys:["livraison","kds","fidelite","marketing"],text:"IL<br>REVIENT",iw:180},
{type:"cta",at:'Toutes les applis'},''')
V['10-factures-compta'] = (["semaines", "photographie,", "compta", "Z.", "stock", "cuisine", "combien", "jour,"], '''
{type:"hook",at:0,items:[{k:"big",text:"6 SEMAINES<br>D'ATTENTE ?",c:"o",size:100,x:540,y:310,at:'je n\\'attendrais'}]},
{at:'Chaque facture fournisseur,',items:[{k:"phone",shot:"depense-0",y:800,w:460,at:0,out:'et la compta'},{k:"phone",shot:"depense-1",y:800,w:460,at:'et la compta'},{k:"chip",key:"depense",y:290,at:.2}]},
{at:'Le soir, je',items:[{k:"card",h:"À la voix",key:"caisse-mobile",t:"« Fais le Z »",y:440,at:'fais le Z.'},{k:"badge",text:"✓ Caisse clôturée",c:"g",x:540,y:700,at:'La caisse est',fx:"left"},{k:"badge",text:"✓ Rapport prêt",c:"g",x:540,y:900,at:'le rapport est',fx:"left"},{k:"badge",text:"✓ Écart calculé",c:"g",x:540,y:1100,at:'l\\'écart calculé.',fx:"left"}]},
{type:"chain",at:'Et le stock',y0:560,steps:[{key:"production",b:"Stock déjà à jour",at:0},{key:"kds",b:"Chaque vente passe en cuisine",at:'parce que chaque'},{key:"caisse-mobile",b:"… avant la caisse",at:'avant la caisse.'}]},
{at:'J\\'ai fait combien',items:[{k:"card",h:"Cette semaine",key:"caisse-mobile",t:"Chiffre d'affaires",tag:"✓",tc:"g",y:440,at:'Chiffre d\\'affaires,'},{k:"card",h:"Cette semaine",key:"caisse-mobile",t:"Ticket moyen",tag:"✓",tc:"g",y:640,at:'ticket moyen,'},{k:"card",h:"Cette semaine",key:"reservations",t:"Couverts",tag:"✓",tc:"g",y:840,at:'couverts, marge.'},{k:"card",h:"Cette semaine",key:"recettes",t:"Marge",tag:"✓",tc:"g",y:1040,at:'marge.'}]},
{at:'Le chiffre du',items:[{k:"big",text:"LE CHIFFRE DU JOUR<small>avant d'éteindre la lumière</small>",c:"o",size:100,y:760,at:0}]},
{type:"cta",at:'Toutes les applis'},''')
V['11-deux-boucles'] = (["deux", "boucles.", "première", "deuxième", "commande,", "trésorerie.", "tunnels.", "base,"], '''
{type:"hook",at:0,items:[{k:"big",text:"2 BOUCLES",c:"o",size:130,x:540,y:300,at:'je le verrais'}]},
{type:"loop",at:'La première :',keys:["depense","production","haccp","pointage","recettes"],text:"OUVRIR<br>DEMAIN",r:330},
{type:"loop",at:'La deuxième :',keys:["menu-digital","caisse-mobile","fidelite","marketing","sms"],text:"FAIRE<br>REVENIR",r:330},
{at:'Elles se croisent',items:[{k:"ring",x:330,y:760,w:500,fx:"fade",at:0},{k:"ring",x:750,y:760,w:500,fx:"fade",at:0},{k:"lbl",text:"Ouvrir demain",x:250,y:440,at:.1},{k:"lbl",text:"Faire revenir",x:830,y:440,at:.1},{k:"badge",text:"La commande",c:"b",x:540,y:640,at:'la commande,'},{k:"badge",text:"La trésorerie",x:540,y:900,at:'et la trésorerie.'}]},
{at:'Dans un restaurant,',items:[{k:"big",text:"RIEN N'ARRIVE SEUL",c:"o",size:90,y:420,at:'rien n\\'arrive'},{k:"card",h:"Effet domino",key:"depense",t:"Un prix bouge",tag:"→ une marge",tc:"o",y:720,at:'Un prix qui'},{k:"card",h:"Effet domino",key:"caisse-mobile",t:"Une vente",tag:"→ un stock",tc:"o",y:960,at:'Une vente vide'}]},
{type:"grid",at:'Huit logiciels séparés,',tiles:[["Caisse",0],["Stock",.1],["HACCP",.2],["Planning",.3],["Compta",.4],["Résa",.5],["Fidélité",.6],["Promo",.7]],shake:true,stamp:{text:"8 TUNNELS",at:'c\\'est huit tunnels.',size:110}},
{type:"loop",at:'FoodEatUp, c\\'est une',text:"1 SEULE<br>BASE"},
{type:"cta",at:'Toutes les applis'},''')
V['12-saumon-campagne'] = (["matin", "saumon", "habitués", "accord.", "mesure", "campagne.", "boucle."], '''
{type:"hook",at:0,items:[{k:"big",text:"CE MATIN,<br>C'EST BON ?",c:"o",size:100,x:540,y:310,at:'mes clients sauraient'}]},
{at:'Il me reste',items:[{k:"card",h:"Stock",key:"production",t:"Saumon · 12 kg",tag:"DLC vendredi",tc:"o",y:500,at:0,anim:"pulse"},{k:"person",x:300,y:1010,w:240,at:'Mes clients qui',shirt:"#007BFF"},{k:"person",x:540,y:1030,w:240,at:['Mes clients qui',.15],shirt:"#FFA500",hair:"#5a3a22"},{k:"person",x:780,y:1010,w:240,at:['Mes clients qui',.3],shirt:"#2ecc71",hair:"#1d1d1d"},{k:"badge",text:"… ne le savent pas",c:"r",x:540,y:1290,at:'ne le savent'}]},
{at:'Alors je dis',items:[{k:"card",h:"À la voix",key:"marketing",t:"« Préviens les habitués : saumon frais ce midi »",y:620,at:.3}]},
{type:"chain",at:'Le segment est',y0:500,steps:[{key:"marketing",b:"Segment constitué",s:"amateurs de poisson",at:0},{key:"sms",b:"Message écrit",at:'le message écrit,'},{key:"marketing",b:"Visuel de la maison",at:'le visuel aux'},{key:"marketing",b:"Rien ne part sans moi",s:"je valide",at:'Et rien ne'}]},
{at:'Ensuite, on mesure',items:[{k:"phone",shot:"marketing-3",x:350,y:800,w:430,at:0},{k:"badge",text:"Envois",c:"b",x:820,y:600,at:'envois,',fx:"right"},{k:"badge",text:"Clics",c:"b",x:820,y:800,at:'clics,',fx:"right"},{k:"badge",text:"Commandes",c:"g",x:820,y:1000,at:'commandes.',fx:"right"}]},
{at:'Le stock qui',items:[{k:"big",text:"STOCK QUI PRESSE<br>= CAMPAGNE",c:"o",size:96,y:760,at:0}]},
{type:"loop",at:'Marketing, SMS, stock',keys:["marketing","sms","production","caisse-mobile"],text:"1 SEULE<br>BOUCLE",iw:180},
{type:"cta",at:'Toutes les applis'},''')
V['13-samedi-soir'] = (["samedi", "guerre.", "seul", "système.", "Dix-neuf"], '''
{type:"hook",at:0,sign:"SAMEDI SOIR",items:[{k:"big",text:"PLUS LA GUERRE",c:"o",size:110,x:540,y:300,at:'le samedi soir'}]},
{at:'Dix-neuf heures.',items:[{k:"big",text:"19:00",c:"o",size:260,y:760,at:0}]},
{type:"chain",at:'Les réservations sont',y0:330,steps:[{key:"reservations",b:"Réservations confirmées",at:0},{key:"menu-digital",b:"Commande au QR code",at:'Les tables commandent'},{key:"kds",b:"Tickets en cuisine",s:"dans l'ordre",at:'Les tickets tombent'},{key:"caisse-mobile",b:"Encaissé à table",at:'Le serveur encaisse'},{key:"fidelite",b:"Points crédités",at:'La fidélité crédite'},{key:"haccp",b:"Températures à la voix",at:'Les relevés de'}]},
{at:'Et à minuit,',items:[{k:"big",text:"00:00",c:"b",size:220,y:560,at:0},{k:"badge",text:"✓ Z fait",c:"g",x:540,y:860,at:'le Z est'},{k:"badge",text:"✓ Compta à jour",c:"g",x:540,y:1060,at:'la compta est'}]},
{at:'Une soirée, dix',items:[{k:"big",text:"1 SOIRÉE",size:130,y:460,at:0},{k:"big",text:"10 MÉTIERS",c:"b",size:130,y:720,at:'dix métiers,'},{k:"big",text:"1 SYSTÈME",c:"o",size:130,y:980,at:'un seul système.'}]},
{type:"loop",at:'C\\'est ça, FoodEatUp.'},
{type:"cta",at:'Toutes les applis'},''')
V['14-festival-cashless'] = (["festivals.", "jetons.", "borne.", "téléphone.", "payé.", "serveur", "festival."], '''
{type:"hook",at:0,sign:"FESTIVAL",items:[{k:"big",text:"+ LES FESTIVALS",c:"o",size:110,x:540,y:300,at:'je ferais aussi'}]},
{at:'Et là, plus',items:[{k:"big",text:"LA QUEUE<br>AUX JETONS",c:"r",size:130,y:760,at:0,strike:'aux jetons.'}]},
{at:'Le festivalier recharge',items:[{k:"phone",shot:"live-borne-1",y:800,w:460,at:0},{k:"chip",key:"live-borne",y:290,at:.2}]},
{at:'Son portefeuille cashless',items:[{k:"phone",shot:"live-clients-3",y:800,w:460,at:0},{k:"chip",key:"live-clients",y:290,at:.2}]},
{at:'Au bar, il',items:[{k:"phone",shot:"live-clients-4",y:800,w:460,at:0},{k:"badge",text:"Payé ✓",c:"g",x:800,y:1180,at:'et c\\'est payé.',rot:-6}]},
{at:'Pas de monnaie,',items:[{k:"big",text:"MONNAIE",c:"r",size:130,y:560,at:0,strike:.4},{k:"big",text:"JETONS PERDUS",c:"r",size:110,y:860,at:'pas de jetons',strike:['pas de jetons',.4]}]},
{at:'Et chaque euro',items:[{k:"card",h:"Serveur FoodEatUp",key:"live-clients",t:"Chaque euro enregistré",tag:"sécurisé",tc:"g",y:620,at:0},{k:"badge",text:"Jamais seulement dans le téléphone",c:"b",x:540,y:900,at:'jamais seulement'}]},
{at:'Live Clients pour',items:[{k:"chip",key:"live-clients",text:"Live Clients · portefeuille",x:540,y:620,at:0},{k:"chip",key:"live-borne",text:"Live Borne · recharge",x:540,y:860,at:'Live Borne pour'}]},
{type:"loop",at:'Le même système',keys:["live-clients","live-borne","caisse-mobile","kds"],text:"MÊME<br>SYSTÈME",iw:180},
{type:"cta",at:'Toutes les applis'},''')
V['15-sarah-revient'] = (["Sarah", "dixième.", "points.", "revient,", "fluide.", "huit", "parlent."], '''
{type:"hook",at:0,items:[{k:"big",text:"DU 1<sup>er</sup> AU 10<sup>e</sup> REPAS",c:"o",size:84,x:540,y:300,at:'je suivrais chaque'}]},
{at:'Mardi, Sarah réserve',items:[{k:"person",x:300,y:760,w:330,at:0,shirt:"#FFA500",hair:"#5a3a22",anim:"bob"},{k:"lbl",text:"Sarah",x:300,y:1000,at:.2},{k:"phone",shot:"reservations-1",x:760,y:780,w:380,at:'réserve en ligne.'}]},
{at:'Elle scanne le',items:[{k:"tab",shot:"menu-digital-L5",y:760,at:0,out:'et commande.'},{k:"tab",shot:"menu-digital-L2",y:760,at:'et commande.'},{k:"chip",key:"menu-digital",y:380,at:.2}]},
{at:'En cuisine, le',items:[{k:"phone",shot:"kds-0",y:800,w:460,at:0},{k:"chip",key:"kds",y:290,at:.2}]},
{at:'Elle paie à',items:[{k:"tab",shot:"menu-digital-L6",y:760,at:0,out:'et gagne ses'},{k:"tab",shot:"fidelite-L6",y:760,at:'et gagne ses'},{k:"badge",text:"+ points",c:"g",x:800,y:1110,at:['et gagne ses',.3],rot:-5}]},
{at:'Un mois plus',items:[{k:"big",text:"1 MOIS<small>plus tard</small>",c:"o",size:180,y:460,at:0},{k:"card",h:"Fidélité · clients absents",key:"fidelite",t:"Sarah",tag:"32 jours",tc:"o",y:840,at:'son nom sort.'}]},
{at:'Je valide une',items:[{k:"phone",shot:"sms-0",y:780,w:440,at:0},{k:"badge",text:"Offre validée ✓",c:"g",x:540,y:1270,at:.3}]},
{at:'Elle revient, avec',items:[{k:"person",x:540,y:760,w:330,at:0,shirt:"#FFA500",hair:"#5a3a22",anim:"bob"},{k:"person",x:260,y:800,w:280,at:'deux amis.',shirt:"#007BFF"},{k:"person",x:820,y:800,w:280,at:['deux amis.',.15],shirt:"#2ecc71",hair:"#1d1d1d"},{k:"badge",text:"+ 2 nouveaux clients",c:"b",x:540,y:1120,at:['deux amis.',.4]}]},
{at:'Sarah n\\'a vu',items:[{k:"person",x:540,y:700,w:330,at:0,shirt:"#FFA500",hair:"#5a3a22",anim:"bob"},{k:"lbl",text:"Un restaurant fluide",x:540,y:960,at:'qu\\'un restaurant fluide.'}]},
{type:"loop",at:'Moi, j\\'ai vu',text:"8 APPLIS<br>QUI SE<br>PARLENT"},
{type:"cta",at:'Toutes les applis'},''')
V['16-recette-reste'] = (["recette", "Malik.", "Recettes.", "haute,", "reste."], '''
{at:0,items:[{k:"ill",src:"facade-chez-lina",y:860,w:900,at:0},{k:"big",text:"MA RECETTE RESTE",c:"o",size:104,y:300,at:'ma recette ne',rot:-3}]},
{at:'Chez Lina, la',items:[{k:"ill",src:"malik-portrait",y:800,w:880,at:0},{k:"lbl",text:"Malik · la blanquette",y:1300,at:'c\\'est Malik.'}]},
{at:'Un jour, Malik',items:[{k:"ill",src:"malik-depart",y:860,w:880,at:0},{k:"big",text:"LA RECETTE PART",c:"r",size:100,y:300,at:'Et la recette',rot:-3}]},
{at:'Sauf que chez',items:[{k:"chip",key:"recettes",y:290,at:'est dans Recettes.'},{k:"phone",shot:"recettes-2",y:850,w:470,at:0}]},
{at:'Chaque étape, pas',items:[{k:"phone",shot:"recettes-4",y:830,w:470,at:0},{k:"badge",text:"Pas à pas",c:"b",x:220,y:420,at:'pas à pas.',rot:-5},{k:"badge",text:"Quantités",x:860,y:640,at:'Les quantités,',rot:5},{k:"badge",text:"Temps",x:220,y:900,at:'le temps,',rot:-4},{k:"badge",text:"Geste",c:"g",x:860,y:1140,at:'le geste.',rot:4}]},
{at:'Et l\\'appli la',items:[{k:"phone",shot:"recettes-0",y:830,w:470,at:0},{k:"badge",text:"Lu à voix haute",c:"b",x:540,y:1290,at:'à voix haute,'},{k:"big",text:"LES MAINS<br>TRAVAILLENT",c:"o",size:80,y:320,at:'pendant que les'}]},
{at:'Le nouveau commis',items:[{k:"ill",src:"commis-perdu",y:820,w:880,at:0,out:'la réussit dès'},{k:"ill",src:"commis-reussite",y:820,w:880,at:'la réussit dès'},{k:"badge",text:"1er service ✓",c:"g",x:540,y:1320,at:'premier service.'}]},
{at:'Le goût reste.',items:[{k:"big",text:"LE GOÛT RESTE",c:"o",size:110,y:300,at:0},{k:"ill",src:"lina-portrait",y:900,w:820,at:.3},{k:"lbl",text:"même quand l'équipe change",y:1330,at:'Même quand l\\'équipe'}]},
{type:"cta",at:'Toutes les applis'},''')
V['17-game-coup-de-feu'] = (["coup", "subit.", "Game,", "score.", "s'amusant.", "peur."], '''
{at:0,items:[{k:"ill",src:"coup-de-feu",y:860,w:900,at:0,anim:"sway"},{k:"big",text:"AVANT LE SAMEDI",c:"o",size:104,y:300,at:'au coup de',rot:-3}]},
{at:'Parce qu\\'un samedi,',items:[{k:"big",text:"ON N'APPREND PAS.",size:92,y:330,at:'on n\\'apprend pas.'},{k:"big",text:"ON SUBIT.",c:"r",size:130,y:520,at:'On subit.'},{k:"ill",src:"lina-stress",y:1050,w:720,at:'On subit.',anim:"shiver"}]},
{at:'Douze tables, trois',items:[{k:"ill",src:"client-attend",y:920,w:800,at:0},{k:"badge",text:"12 tables",x:250,y:330,at:0,rot:-4},{k:"badge",text:"3 serveurs",c:"b",x:830,y:430,at:'trois serveurs,',rot:4},{k:"badge",text:"Des plats qui attendent",c:"r",x:540,y:1350,at:'des plats qui'}]},
{at:'Avec Game, l\\'équipe',items:[{k:"chip",key:"game",y:290,at:0},{k:"phone",shot:"game-1",y:850,w:470,at:.2}]},
{at:'Les commandes tombent,',items:[{k:"phone",shot:"game-5",y:830,w:470,at:0},{k:"badge",text:"Dans l'ordre",c:"b",x:220,y:520,at:'dans l\\'ordre,',rot:-5},{k:"badge",text:"Rien d'oublié",c:"g",x:860,y:1080,at:'sans rien oublier.',rot:5}]},
{at:'Chacun voit son',items:[{k:"ill",src:"equipe-joue",y:820,w:900,at:0,out:'Les nouveaux progressent'},{k:"ill",src:"trophee",y:820,w:820,at:'Les nouveaux progressent'},{k:"badge",text:"Chacun son score",c:"b",x:540,y:300,at:'son score.'},{k:"lbl",text:"On progresse en s'amusant",y:1320,at:'en s\\'amusant.'}]},
{at:'Et le vrai',items:[{k:"big",text:"LE VRAI SAMEDI",c:"o",size:104,y:300,at:0},{k:"ill",src:"salle-pleine",y:880,w:880,at:.2},{k:"badge",text:"Tout le monde connaît le rythme",c:"g",x:540,y:1340,at:'connaît déjà le'}]},
{at:'Former, sans faire',items:[{k:"big",text:"FORMER",c:"b",size:150,y:560,at:0},{k:"big",text:"SANS FAIRE PEUR",c:"o",size:110,y:780,at:'sans faire peur.'},{k:"chip",key:"game",y:1060,at:.3}]},
{type:"cta",at:'Toutes les applis'},''')
V['18-sms-soiree-quiz'] = (["sauraient", "quiz.", "sait.", "SMS.", "WhatsApp", "pleine."], '''
{at:0,items:[{k:"ill",src:"telephone-messages",y:860,w:900,at:0,anim:"float"},{k:"big",text:"AVANT TOUT LE MONDE",c:"o",size:88,y:300,at:'mes clients sauraient',rot:-3}]},
{at:'Mardi soir, salle',items:[{k:"big",text:"MARDI SOIR",size:120,y:300,at:0},{k:"ill",src:"salle-vide",y:880,w:880,at:'salle vide.'}]},
{at:'Pourtant, ce soir,',items:[{k:"big",text:"SOIRÉE QUIZ",c:"o",size:150,y:330,at:'soirée quiz.'},{k:"big",text:"PERSONNE NE LE SAIT",c:"r",size:84,y:560,at:'personne ne le'},{k:"ill",src:"lina-stress",y:1060,w:700,at:'Le problème :'}]},
{at:'Alors j\\'ouvre FoodEatUp',items:[{k:"chip",key:"sms",y:290,at:0},{k:"phone",shot:"sms-4",y:850,w:470,at:.2}]},
{at:'J\\'écris une seule',items:[{k:"phone",shot:"sms-4",y:830,w:470,at:0,fx:'fade'},{k:"badge",text:"1 seule fois",c:"b",x:830,y:420,at:'une seule fois',rot:5},{k:"card",h:"Votre message",key:"sms",t:"Ce soir : soirée quiz",s:"Venez en équipe !",y:1180,at:'soirée quiz, venez',z:6}]},
{at:'Le message part',items:[{k:"phone",shot:"sms-6",y:830,w:470,at:0},{k:"badge",text:"Par SMS",c:"b",x:220,y:520,at:'par SMS à',rot:-5},{k:"badge",text:"Tous mes clients",x:860,y:760,at:'tous mes clients,',rot:5},{k:"badge",text:"Groupe WhatsApp",c:"g",x:240,y:1060,at:'dans le groupe',rot:-4}]},
{at:'À vingt et',items:[{k:"big",text:"21:00",c:"o",size:200,y:330,at:0},{k:"ill",src:"salle-pleine",y:930,w:860,at:'la salle est'}]},
{at:'Un message, écrit',items:[{k:"big",text:"1 MESSAGE",size:130,y:460,at:0},{k:"big",text:"1 SOIRÉE PLEINE",c:"o",size:110,y:700,at:'qui remplit une'},{k:"chip",key:"sms",y:1000,at:.3}]},
{type:"cta",at:'Toutes les applis'},''')
V['19-fidelite-tiroir'] = (["tiroir.", "téléphone", "points", "dessert.", "revient.", "carte."], '''
{at:0,items:[{k:"ill",src:"carte-tiroir",y:860,w:900,at:0},{k:"big",text:"FINI LE TIROIR",c:"o",size:110,y:300,at:'ne finirait plus',rot:-3}]},
{at:'La carte en',items:[{k:"big",text:"OUBLIÉE",c:"r",size:130,y:460,at:'on l\\'oublie,',strike:['on l\\'oublie,',.4]},{k:"big",text:"PERDUE",c:"r",size:130,y:700,at:'on la perd,',strike:['on la perd,',.4]},{k:"big",text:"10<sup>e</sup> TAMPON ?",c:"o",size:120,y:960,at:'et le dixième'}]},
{at:'Chez Lina, la',items:[{k:"ill",src:"client-heureux",y:860,w:880,at:0},{k:"chip",key:"fidelite",y:290,at:'la fidélité est'}]},
{at:'Il paie, ses',items:[{k:"tab",shot:"fidelite-L6",y:760,w:960,at:0},{k:"badge",text:"+ points",c:"g",x:800,y:1110,at:'ses points montent',rot:-5}]},
{at:'Il tourne la',items:[{k:"ill",src:"roue-cadeaux",y:800,w:820,at:0,anim:"pulse",out:'et gagne un'},{k:"tab",shot:"fidelite-L1",y:560,w:900,at:'et gagne un'},{k:"ill",src:"dessert-offert",y:1080,w:560,at:['et gagne un',.3]}]},
{at:'Il voit ses',items:[{k:"tab",shot:"fidelite-L4",y:760,w:960,at:0},{k:"badge",text:"Encore 60 pts",x:780,y:1120,at:'combien il lui',rot:-5}]},
{at:'Alors il revient.',items:[{k:"big",text:"IL REVIENT",c:"o",size:130,y:300,at:0},{k:"ill",src:"lina-telephone",y:900,w:820,at:.2},{k:"badge",text:"Pas relancé",c:"r",x:250,y:1320,at:'Pas parce qu\\'on',rot:-4},{k:"badge",text:"Envie de finir sa carte",c:"g",x:700,y:1380,at:'Parce qu\\'il a',rot:3}]},
{type:"cta",at:'Toutes les applis'},''')
V['20-menu-digital-rush'] = (["vingt", "rush.", "QR", "photos", "commande,", "plus"], '''
{at:0,items:[{k:"ill",src:"client-attend",y:860,w:900,at:0},{k:"big",text:"20 MIN POUR LA CARTE ?",c:"r",size:80,y:300,at:'vingt minutes pour',rot:-3}]},
{at:'Midi, le rush.',items:[{k:"big",text:"MIDI",c:"o",size:200,y:330,at:0},{k:"ill",src:"client-attend",y:920,w:800,at:'Les clients s\\'installent,',out:'Le serveur court'},{k:"ill",src:"coup-de-feu",y:920,w:800,at:'Le serveur court',anim:"sway"}]},
{at:'Chez Lina, il',items:[{k:"ill",src:"chevalet-qr",y:860,w:880,at:0},{k:"chip",key:"menu-digital",y:290,at:'un QR code'}]},
{at:'Le client le',items:[{k:"chip",key:"menu-digital",y:300,at:0},{k:"tab",shot:"menu-digital-L8",y:760,w:960,at:0,out:'avec les photos'},{k:"tab",shot:"menu-digital-L9",y:760,w:960,at:'avec les photos'}]},
{at:'Il choisit, il',items:[{k:"tab",shot:"menu-digital-L13",y:760,w:960,at:0},{k:"badge",text:"Envoyé en cuisine ✓",c:"g",x:540,y:1150,at:'sans attendre personne.'}]},
{at:'Et le serveur',items:[{k:"ill",src:"plat-burger",y:860,w:860,at:0},{k:"badge",text:"Conseiller",c:"b",x:230,y:360,at:'conseiller,',rot:-5},{k:"badge",text:"Sourire",x:540,y:300,at:'sourire,'},{k:"badge",text:"Servir",c:"g",x:850,y:360,at:'servir.',rot:5}]},
{at:'Une table qui',items:[{k:"big",text:"COMMANDE TOUT DE SUITE",size:76,y:460,at:0},{k:"big",text:"= SE LIBÈRE PLUS TÔT",c:"o",size:84,y:680,at:'c\\'est une table'},{k:"chip",key:"menu-digital",y:980,at:.3}]},
{type:"cta",at:'Toutes les applis'},''')
V['21-kds-tickets'] = (["tickets", "quarante", "l'écran", "papier,", "l'ordre,", "crie"], '''
{at:0,items:[{k:"ill",src:"tickets-volent",y:860,w:900,at:0,anim:"shiver"},{k:"big",text:"FINI LES TICKETS",c:"o",size:104,y:300,at:'mes tickets ne',rot:-3}]},
{at:'Un ticket tombe',items:[{k:"big",text:"40 MIN",c:"r",size:170,y:330,at:'quarante minutes.'},{k:"ill",src:"client-attend",y:900,w:800,at:'Une table attend'},{k:"badge",text:"Personne ne sait pourquoi",c:"r",x:540,y:1340,at:'Personne ne sait'}]},
{at:'Chez Lina, la',items:[{k:"step",key:"caisse-mobile",b:"Commande prise",s:"Caisse",y:320,at:0},{k:"ill",src:"cuisine-ecran",y:900,w:820,at:'arrive direct sur'},{k:"chip",key:"kds",y:1340,at:'de la cuisine.'}]},
{at:'Plus de papier,',items:[{k:"phone",shot:"kds-0",y:830,w:470,at:0},{k:"badge",text:"Zéro papier",c:"g",x:220,y:500,at:0,rot:-5},{k:"badge",text:"Lisible",c:"b",x:860,y:1000,at:'plus d\\'écriture illisible.',rot:5}]},
{at:'Les plats s\\'affichent',items:[{k:"phone",shot:"kds-4",y:830,w:470,at:0},{k:"badge",text:"Dans l'ordre",c:"b",x:220,y:520,at:'dans l\\'ordre,',rot:-5},{k:"badge",text:"Attend trop ?",c:"r",x:860,y:1040,at:'ce qui attend',rot:5}]},
{at:'Un geste, le',items:[{k:"ill",src:"clochette",y:800,w:780,at:0,anim:"shake"},{k:"badge",text:"Prêt ✓",c:"g",x:300,y:330,at:'le plat est',rot:-4},{k:"badge",text:"La salle le sait",c:"b",x:760,y:1280,at:'la salle le',rot:4}]},
{at:'La cuisine ne',items:[{k:"big",text:"ON NE CRIE PLUS",c:"o",size:104,y:300,at:0},{k:"ill",src:"cuisine-ecran",y:900,w:820,at:'Elle regarde l\\'écran.'}]},
{type:"cta",at:'Toutes les applis'},''')
V['22-production-juste'] = (["bacs", "poubelle", "Production,", "quantité,", "manque,", "jeter."], '''
{at:0,items:[{k:"ill",src:"poubelle-bacs",y:860,w:900,at:0},{k:"big",text:"PLUS DE BACS JETÉS",c:"o",size:96,y:300,at:'je ne jetterais',rot:-3}]},
{at:'Trop de purée',items:[{k:"badge",text:"Trop de purée lundi",c:"r",x:540,y:320,at:0},{k:"badge",text:"Pas assez de sauce samedi",x:540,y:450,at:'pas assez de'},{k:"big",text:"À L'ŒIL",size:100,y:620,at:'On prépare à'},{k:"ill",src:"poubelle-bacs",y:1060,w:700,at:'et la poubelle'}]},
{at:'Avec Production, le',items:[{k:"chip",key:"production",y:290,at:0},{k:"phone",shot:"production-2",y:850,w:470,at:.2}]},
{at:'Il sait quoi',items:[{k:"phone",shot:"production-1",y:830,w:470,at:0},{k:"badge",text:"Quoi",c:"b",x:220,y:500,at:'quoi préparer,',rot:-5},{k:"badge",text:"Combien",x:860,y:760,at:'en quelle quantité,',rot:5},{k:"badge",text:"Pour quand",c:"g",x:220,y:1040,at:'et pour quand.',rot:-4}]},
{at:'Et si un',items:[{k:"phone",shot:"production-4",y:830,w:470,at:0},{k:"badge",text:"Ingrédient manquant",c:"r",x:540,y:330,at:'ingrédient manque,'},{k:"badge",text:"Vu avant le service",c:"g",x:540,y:1320,at:'avant de commencer,'}]},
{at:'Préparer juste, c\\'est',items:[{k:"big",text:"MOINS JETER",c:"g",size:120,y:300,at:'moins jeter.'},{k:"ill",src:"bacs-ranges",y:840,w:820,at:0},{k:"big",text:"« IL N'Y EN A PLUS »",c:"r",size:70,y:1320,at:'Et ne plus',strike:['il n\\'y en',.3]}]},
{type:"cta",at:'Toutes les applis'},''')
V['23-depense-boite'] = (["boîte", "froissés,", "Dépense.", "tout.", "recopier.", "chaussures."], '''
{at:0,items:[{k:"ill",src:"boite-factures",y:860,w:900,at:0,anim:"shiver"},{k:"big",text:"FINI LA BOÎTE<br>À CHAUSSURES",c:"o",size:88,y:290,at:'mes factures ne',rot:-3}]},
{at:'Chaque fin de',items:[{k:"big",text:"FIN DU MOIS",size:120,y:300,at:0},{k:"ill",src:"boite-factures",y:880,w:800,at:'des tickets froissés,'},{k:"badge",text:"Le comptable attend",c:"r",x:540,y:1340,at:'et le comptable'}]},
{at:'Chez Lina, une',items:[{k:"ill",src:"lina-photo-facture",y:860,w:880,at:0},{k:"chip",key:"depense",y:290,at:'avec Dépense.'}]},
{at:'C\\'est tout.',items:[{k:"big",text:"C'EST TOUT.",c:"o",size:150,y:760,at:0}]},
{at:'La facture est',items:[{k:"phone",shot:"depense-1",y:830,w:470,at:0},{k:"badge",text:"Enregistrée ✓",c:"g",x:220,y:500,at:.2,rot:-5},{k:"badge",text:"Compta à jour",c:"b",x:860,y:1040,at:'et la compta',rot:5}]},
{at:'Le fournisseur, le',items:[{k:"phone",shot:"depense-0",y:830,w:470,at:0},{k:"badge",text:"Fournisseur",x:220,y:440,at:0,rot:-5},{k:"badge",text:"Montant",c:"b",x:860,y:640,at:'le montant,',rot:5},{k:"badge",text:"Date",c:"g",x:220,y:860,at:'la date :',rot:-4},{k:"big",text:"RIEN À RECOPIER",c:"o",size:84,y:1320,at:'rien à recopier.'}]},
{at:'La fin de',items:[{k:"ill",src:"lina-telephone",y:820,w:860,at:0},{k:"badge",text:"La fin de mois ne fait plus peur",c:"g",x:540,y:1320,at:'ne fait plus'}]},
{at:'Et la boîte',items:[{k:"big",text:"LA BOÎTE<br>RETROUVE SES<br>CHAUSSURES",c:"o",size:110,y:740,at:0}]},
{type:"cta",at:'Toutes les applis'},''')
V['24-pointage-feuille'] = (["feuille", "d'accord.", "geste,", "seules.", "chiffres.", "dimanche."], '''
{at:0,items:[{k:"ill",src:"feuille-heures",y:860,w:900,at:0},{k:"big",text:"FINI LA FEUILLE",c:"o",size:104,y:300,at:'je ne recompterais',rot:-3}]},
{at:'Arrivé à neuf',items:[{k:"big",text:"9:00 ?",size:180,y:380,at:0},{k:"big",text:"9:30 ?",c:"o",size:180,y:620,at:'Ou neuf heures'},{k:"ill",src:"feuille-heures",y:1050,w:600,at:'Sur papier,'},{k:"badge",text:"Personne n'est d'accord",c:"r",x:540,y:1360,at:'personne n\\'est d\\'accord.'}]},
{at:'Chez Lina, l\\'équipe',items:[{k:"ill",src:"pointage-entree",y:860,w:880,at:0},{k:"chip",key:"pointage",y:290,at:'pointe en un'},{k:"badge",text:"Arrivée · départ",c:"b",x:540,y:1340,at:'en arrivant et'}]},
{at:'Les heures se',items:[{k:"phone",shot:"pointage-3",y:830,w:470,at:0},{k:"badge",text:"Calculé ✓",c:"g",x:860,y:1080,at:'toutes seules.',rot:5}]},
{at:'En fin de',items:[{k:"phone",shot:"pointage-6",y:830,w:470,at:0},{k:"badge",text:"Plus de discussion",x:220,y:480,at:'plus de discussion',rot:-5},{k:"badge",text:"Mêmes chiffres",c:"b",x:860,y:1080,at:'les mêmes chiffres.',rot:5}]},
{at:'L\\'équipe est payée',items:[{k:"ill",src:"lina-portrait",y:880,w:820,at:0},{k:"badge",text:"Payée juste ✓",c:"g",x:540,y:330,at:'payée juste.'},{k:"big",text:"DIMANCHE LIBRE",c:"o",size:100,y:1320,at:'Et Lina garde'}]},
{type:"cta",at:'Toutes les applis'},''')
V['25-cocuisinage-gourmands'] = (["gourmands.", "réseau.", "Cocuisinage,", "chefs,", "invité.", "elle."], '''
{at:0,items:[{k:"ill",src:"carte-gourmands",y:860,w:900,at:0},{k:"big",text:"SUR LA CARTE<br>DES GOURMANDS",c:"o",size:90,y:290,at:'je voudrais qu\\'il',rot:-3}]},
{at:'Pas une plateforme',items:[{k:"big",text:"1 PLATEFORME DE +",c:"r",size:92,y:520,at:0,strike:'Un réseau.'},{k:"big",text:"UN RÉSEAU",c:"o",size:150,y:820,at:'Un réseau.'}]},
{at:'Avec Cocuisinage, les',items:[{k:"chip",key:"cocuisinage",y:290,at:0},{k:"phone",shot:"cocuisinage-0",y:850,w:470,at:.2}]},
{at:'Ils découvrent les',items:[{k:"phone",shot:"cocuisinage-7",y:830,w:470,at:0},{k:"badge",text:"Événements",c:"b",x:220,y:480,at:'les événements,',rot:-5},{k:"badge",text:"Chefs",x:860,y:740,at:'les chefs,',rot:5},{k:"badge",text:"Soirées à thème",c:"g",x:230,y:1020,at:'les soirées à',rot:-4}]},
{at:'Lina y annonce',items:[{k:"ill",src:"chef-invite",y:860,w:880,at:0},{k:"badge",text:"Soirée chef invité",x:540,y:300,at:'avec un chef'}]},
{at:'Les gourmands la',items:[{k:"phone",shot:"cocuisinage-5",y:830,w:470,at:0},{k:"chip",key:"cocuisinage",y:290,at:0}]},
{at:'Et ce soir-là,',items:[{k:"big",text:"CLIENTS DE PASSAGE",c:"r",size:80,y:300,at:'pas des clients',strike:'Ce sont des'},{k:"ill",src:"salle-pleine",y:880,w:860,at:0},{k:"badge",text:"Venus pour elle",c:"g",x:540,y:1340,at:'venus pour elle.'}]},
{at:'Cocuisinage, le réseau',items:[{k:"chip",key:"cocuisinage",y:560,at:0},{k:"big",text:"LE RÉSEAU<br>DES GOURMANDS",c:"o",size:100,y:860,at:'le réseau des'}]},
{type:"cta",at:'Toutes les applis'},''')
import sys
ONLY = sys.argv[1:]
for slug, (kw, body) in V.items():
    if ONLY and slug not in ONLY: continue
    s = S[slug]
    html = HEAD.format(titre=f"Si j'avais un restaurant · {s['n']}/{15 if s['n']<=15 else 25}", n=s['n'], tot=15 if s['n']<=15 else 25, kw=json.dumps(COMMON_KW + kw, ensure_ascii=False), body=body.strip())
    open(f"{slug}/index.html", "w").write(html)
    marks = []
    for m in re.findall(r"(?:(?:at|out|strike|on|off|bAt|strikeAt):|\[|,)'((?:[^'\\]|\\.)*)'", body):
        m = m.replace("\\'", "'")
        if m not in marks: marks.append(m)
    json.dump({"mode": "narr", "tail": 3.0, "disp": s['texte'], "marks": marks}, open(f"{slug}/spec.json", "w"), ensure_ascii=False, indent=0)
print(len(V))
