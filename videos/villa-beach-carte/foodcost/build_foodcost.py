"""Fiches techniques de la carte Le Garden (Villa Beach) : grammages par couvert,
coût matière à partir des prix FoodEatUp (établissement 46, relevés le 02/12/2026).
Les grammages sont des propositions standard à valider avec le Chef."""
import csv, pathlib

# id FoodEatUp -> (nom, unité de prix, prix €/unité). None = ingrédient absent de FoodEatUp.
P = {
 837:("Nem poulet halal 33 g","pcs",0.32), 868:("Sauce piment pour nems","l",5), 1775:("Salade multifeuilles","kg",8.99),
 874:("Menthe cocktail","kg",14.99), 1733:("Huile de friture","l",2.2), 823:("Œuf calibre M","pcs",0.25),
 1749:("Crème UHT 35%","l",4.21), 822:("Crème UHT 30%","l",3.28), 834:("Cèpes extra","kg",59.16), 1776:("Échalion","kg",1.99),
 1702:("Beurre doux","g",0), 836:("Pain bruschelline","kg",6.35), 1820:("Ciboulette (botte)","pièce",0),
 826:("Courge butternut (≈1,2 kg)","pcs",1.49), 831:("Oignon jaune","kg",1.69), 1682:("Lait de coco","ml",0),
 864:("Fond de volaille déshydraté","g",0.01), 1832:("Brisures de châtaigne","kg",11.96), 910:("Camembert entier 250 g","pcs",2.8),
 918:("Miel","kg",7), 919:("Chutney de figues","kg",8), 876:("Thym frais","g",0.05), 818:("Burrata","kg",14.3),
 866:("Tomates séchées","kg",6.31), 1704:("Huile d'olive","pièce",0), 829:("Roquette","kg",6.99), 817:("Crevettes tropicales 200/400","kg",16.39),
 825:("Avocat pré-mûri","pcs",1.49), 912:("Mangue","kg",4.23), 873:("Citron vert","kg",5.49), 877:("Coriandre fraîche","g",0.03),
 1709:("Oignon rouge","g",0), 927:("Foie gras de canard mi-cuit","kg",42), 923:("Brioche","kg",3.58), 1750:("Comté AOP 6 mois","kg",16.18),
 849:("Emmental français","kg",7.52), 911:("Crottin de chèvre (≈60 g)","pcs",0.9), 917:("Cerneaux de noix","kg",12),
 1742:("Confiture extra de figue","kg",7.78), 854:("Bœuf fumé 4 épices halal","kg",22.21), 855:("Spianata dinde et bœuf halal","kg",15.81),
 856:("Jambon de dinde halal","kg",13.83), 1757:("Jambon sec de bœuf halal","kg",66.63), 1758:("Chorizo dinde/bœuf halal","kg",19.87),
 870:("Cornichons extra fins","g",0), 811:("Steak haché frais 15% halal","kg",13.95), 835:("Pain brioché burger","pcs",0.45),
 1752:("Cheddar rouge mature tranches","kg",13.5), 1824:("Mayonnaise haute fermeté","kg",2.55), 1803:("Ketchup Heinz","l",0),
 879:("Tomate ronde","kg",1.86), 828:("Pomme de terre Agria","kg",0.79), 1763:("Aiguillette de poulet cornflakes halal","kg",8.54),
 807:("Filet de bœuf halal","kg",29.99), 1794:("Sauce soja salée","pièce",0), 1737:("Sauce soja sucrée","l",8.15), 1831:("Ail pelé","kg",5.79),
 869:("Piment moulu","kg",7.97), 833:("Riz basmati","kg",3.26), 808:("Entrecôte de bœuf","kg",24.99), 852:("Bleu des Causses AOP","kg",11.77),
 809:("Suprême de poulet halal","kg",8.89), 948:("Lait demi-écrémé","l",1.17), 810:("Souris d'agneau (≈400 g)","kg",12), 1772:("Carotte","kg",1.09),
 865:("Jus de rôti de bœuf déshydraté","g",0.02), 944:("Vin blanc du moment","cl",0.05), 936:("Vin rouge du moment","cl",0.05), 1696:("Magret de canard (≈350 g)","pièce",0),
 1815:("Orange","kg",0), 871:("Sucre en poudre","kg",1), 820:("Feta AOP","kg",14.08), 1801:("Tomates confites","kg",0),
 1764:("Filet de dorade royale ASC 120/150","kg",21.68), 1773:("Courgette","kg",2.19), 1774:("Poivron mixte","kg",4.69),
 830:("Haricot vert fin","kg",7.99), 908:("Filet de saumon frais","kg",16.99), 832:("Riz carnaroli","kg",3.67), 920:("Parmesan AOP","kg",14),
 909:("Raviolis frais à la truffe","kg",18.63), 1823:("Tagliatelles aux œufs","kg",3.65), 1802:("Pesto vert","kg",0),
 1777:("Salade romaine","pièce",1.65), 842:("Croûtons ail","kg",6.1), 827:("Tomates cerises","kg",4.99), 872:("Citron jaune","kg",2.29),
 925:("Chocolat de couverture noir","kg",9), 1736:("Farine T55","kg",0.64), 1826:("Sauce pistache","kg",17), 839:("Crème glacée vanille","l",6.64),
 1744:("Arôme vanille","l",12.16), 841:("Kit caramel flambé (dose)","pcs",0.45), 900:("Cartouche gaz chalumeau","pcs",2.81),
 1753:("Bouchon de chèvre frais 20 g","pièce",0.44), 1743:("Gousse de vanille","kg",293.83), 1795:("Nappage caramel","pièce",0), 921:("Fromage frais nature","kg",11.92),
 926:("Café en grains","kg",20.09), 838:("Mini coulant chocolat 30 g","pcs",0.8), 1762:("Macaron exotique","pièce",0.54),
 895:("Verrine 4 cl","pcs",0.05), 1738:("Maïzena","kg",4.28), 1767:("Framboises (barquette 125 g)","pièce",1.99), 1768:("Kiwi","kg",5.99),
}
NEW = {  # à créer dans FoodEatUp (absents)
 "curry":"Curry en poudre", "campagne":"Pain de campagne", "basilic":"Basilic frais (botte)", "balsa":"Crème de balsamique",
 "rasel":"Épices orientales / ras el hanout", "gingembre":"Gingembre frais", "nuoc":"Nuoc-mâm (sauce poisson)",
 "truffe":"Huile ou brisures de truffe", "grenaille":"Pommes de terre grenailles", "stracci":"Stracciatella",
 "poivre":"Poivre noir concassé (mignonnette)", "cassonade":"Cassonade", "amande":"Amandes effilées (nougatine)",
 "beurresel":"Beurre demi-sel", "anchois":"Anchois à l'huile", "cpi":"Champignons de Paris", "supboeuf":"Suprême de bœuf halal (tranche)", "salchichon":"Salchichon halal",
}

# (plat, prix TTC, catégorie, [(ref, quantité, unité de la quantité, remarque)])
# unités : g, ml, cl, pcs (pièce)
CARTE = [
("Les Nems au Poulet qui croustillent",9,"Entrées",[(837,5,"pcs","5 nems"),(868,40,"ml",""),(1775,25,"g","salade"),(874,5,"g",""),(1733,15,"ml","huile absorbée")]),
("L'Œuf Cocotte aux Cèpes",10,"Entrées",[(823,1,"pcs",""),(1749,60,"ml",""),(834,30,"g","ou cèpes surgelés, moins chers"),(1776,10,"g",""),(1702,10,"g",""),(1820,0.05,"pcs","≈2 g"),(836,40,"g","mouillettes")]),
("Velouté de Butternut, châtaigne, émulsion coco-curry",12,"Entrées",[(826,0.17,"pcs","≈200 g de chair"),(831,25,"g",""),(864,8,"g","bouillon 150 ml"),(1702,5,"g",""),(1682,80,"ml","50 velouté + 30 émulsion"),(1749,10,"ml","émulsion"),("curry",1,"g",""),(1832,15,"g","éclats")]),
("Le Camembert qui a pris un coup de chaud",12,"Entrées",[(910,1,"pcs","camembert entier 250 g"),(918,15,"g",""),(919,30,"g",""),("campagne",80,"g","pain de campagne"),(1775,20,"g",""),(876,1,"g","")]),
("La Burrata, tomates séchées, basilic, balsamique",14.5,"Entrées",[(818,125,"g",""),(866,40,"g",""),("basilic",8,"g","sauce basilic"),(1704,20,"ml","sauce basilic"),("balsa",10,"ml",""),(829,20,"g",""),(836,40,"g","")]),
("Le Tartare Exotique (avocat, crevettes, mangue)",16,"Entrées",[(817,80,"g","crevettes cuites décortiquées"),(825,1,"pcs","≈130 g de chair"),(912,70,"g",""),(873,15,"g",""),(877,3,"g",""),(1709,10,"g",""),(1704,10,"ml","")]),
("Le Foie Gras Maison",22,"Entrées",[(927,70,"g","ou foie gras cru 80 g si fait maison"),(919,30,"g",""),(923,60,"g","pain brioché"),(1775,15,"g","")]),
("Planche de Fromage",16,"Planches",[(1750,78,"g","60 g + 30 %"),(849,78,"g","60 g + 30 %"),(1753,2.6,"pcs","chèvre 52 g (40 g + 30 %)"),(910,0.26,"pcs","camembert 65 g (50 g + 30 %)"),(917,10,"g",""),(1742,20,"g",""),(836,100,"g","")]),
("Planche de Charcuterie",16,"Planches",[("supboeuf",3.9,"pcs","3 tranches + 30 %"),(1758,26,"g","20 g + 30 %"),("salchichon",26,"g","20 g + 30 %"),(856,117,"g","90 g + 30 %"),(870,20,"g",""),(836,100,"g","")]),
("Planche Mixte",19,"Planches",[("supboeuf",3,"pcs","3 tranches"),(1758,20,"g",""),("salchichon",20,"g",""),(856,90,"g",""),(1750,60,"g",""),(849,60,"g",""),(1753,2,"pcs","chèvre 40 g"),(910,0.2,"pcs","camembert 50 g"),(870,20,"g",""),(917,10,"g",""),(1742,15,"g",""),(836,120,"g","")]),
("Le Burger Signature de la Villa",19.5,"Plats",[(811,180,"g","steak façon oriental"),("rasel",2,"g",""),(835,1,"pcs",""),(1752,40,"g","cheddar mature"),(1824,20,"g","sauce burger"),(1803,10,"ml","sauce burger"),(870,5,"g","sauce burger"),(879,40,"g",""),(831,20,"g",""),(1775,15,"g",""),(828,200,"g","frites fraîches"),(1733,25,"ml","huile absorbée")]),
("Le Burger au Poulet croustillant",18.5,"Plats",[(1763,200,"g",""),(835,1,"pcs",""),(1752,40,"g",""),(1824,20,"g",""),(1803,10,"ml",""),(870,5,"g",""),(879,40,"g",""),(831,20,"g",""),(1775,15,"g",""),(828,200,"g","frites"),(1733,35,"ml","poulet + frites")]),
("Laissez-le pleurer ! Le Tigre et son Riz Parfumé",26,"Plats",[(807,180,"g","filet de bœuf mariné"),(1794,15,"ml","marinade"),(1737,10,"ml","marinade"),(1831,3,"g",""),("gingembre",3,"g",""),("nuoc",10,"ml","sauce"),(873,10,"g",""),(869,1,"g",""),(877,3,"g",""),(833,80,"g","riz cru (≈220 g cuit)")]),
("Belle Entrecôte & Purée Truffée",32,"Plats",[(808,300,"g","poids cru"),(828,250,"g","purée"),(1702,20,"g","purée"),(948,50,"ml","purée"),("truffe",3,"ml","purée truffée"),(852,25,"g","sauce bleu (réf.)"),(1749,50,"ml","sauce"),(1733,10,"ml","cuisson")]),
("Le Suprême de Poulet, gratin dauphinois, sauce cèpes",22,"Plats",[(809,220,"g",""),(828,200,"g","gratin"),(822,120,"ml","gratin (MEP)"),(1831,2,"g","gratin"),(1749,60,"ml","sauce cèpes"),(834,15,"g","sauce cèpes"),(1776,10,"g",""),(1733,10,"ml","")]),
("Souris d'Agneau confite miel-thym, purée du Chef",28,"Plats",[(810,400,"g","1 souris"),(918,20,"g",""),(876,2,"g",""),(1831,5,"g",""),(831,40,"g",""),(1772,40,"g",""),(865,10,"g","jus"),(944,5,"cl",""),(828,200,"g","purée"),(1702,15,"g","purée"),(948,40,"ml","purée")]),
("Le Magret de Canard, grenailles, sauce orange",26,"Plats",[(1696,1,"pcs","1 magret ≈350 g"),("grenaille",200,"g",""),(1815,120,"g","½ orange, jus"),(871,10,"g","gastrique"),(865,5,"g",""),(1702,10,"g",""),(876,1,"g",""),(1831,3,"g","")]),
("La Butternut farcie feta & tomates confites",18.5,"Plats",[(826,0.5,"pcs","½ courge"),(820,80,"g",""),(1801,50,"g",""),(831,30,"g",""),(1704,15,"ml",""),(876,1,"g",""),(829,30,"g","")]),
("La Daurade Royale, sauce vierge, poêlée de légumes",22,"Plats",[(1764,100,"g","filet"),(879,30,"g","sauce vierge"),(1704,25,"ml","vierge + poêlée"),(872,10,"g",""),("basilic",3,"g",""),(1773,80,"g","poêlée"),(1774,60,"g","poêlée"),(1772,40,"g","poêlée"),(830,40,"g","poêlée"),(1831,3,"g","")]),
("Le Saumon qui nage dans son Risotto",24,"Plats",[(908,150,"g","pavé"),(832,80,"g","riz cru"),(920,20,"g",""),(1776,20,"g",""),(944,3,"cl",""),(864,5,"g","bouillon"),(1702,15,"g",""),(1749,20,"ml",""),(1733,10,"ml","")]),
("Les Raviolis à la Truffe",24,"Plats",[(909,350,"g",""),(834,30,"g","sauce forestière"),(1749,80,"ml",""),(1776,15,"g",""),("truffe",3,"ml",""),(920,15,"g","copeaux"),(1702,5,"g","")]),
("Les Tagliatelles Pesto & Stracciatella",19,"Plats",[(1823,120,"g","pâtes crues"),(1802,40,"g",""),("stracci",80,"g",""),(920,10,"g",""),("basilic",2,"g","")]),
("L'indispensable Salade César",19.5,"Plats",[(1763,120,"g","poulet croustillant"),(1777,0.5,"pcs","≈150 g"),(920,20,"g","parmesan"),(842,30,"g",""),(827,60,"g",""),(823,1,"pcs","œuf dur"),(1824,30,"g","sauce César"),(872,5,"g",""),(1733,20,"ml","")]),
("La Salade du Berger",17.5,"Plats",[(1775,100,"g",""),(911,1,"pcs","2 toasts"),(836,60,"g",""),(918,15,"g",""),(827,80,"g",""),(917,20,"g",""),(1704,15,"ml","vinaigrette"),("balsa",5,"ml","")]),
("Moelleux chocolat, cœur pistache, glace vanille",10,"Desserts",[(925,30,"g","appareil ≈100 g"),(1702,25,"g",""),(871,20,"g",""),(823,1,"pcs",""),(1736,10,"g",""),(1826,15,"g","cœur pistache"),(839,60,"ml","1 boule")]),
("Crème Brûlée Flambée sous vos Yeux",10,"Desserts",[(1749,110,"ml",""),(948,30,"ml",""),(823,1.7,"pcs","jaunes"),(871,20,"g",""),(1744,2,"ml","ou ⅛ gousse"),("cassonade",10,"g","caramélisation"),(841,1,"pcs","flambage"),(900,0.02,"pcs","")]),
("Île Flottante vanille & caramel beurre salé",14,"Desserts",[(948,125,"ml","crème anglaise"),(823,1.5,"pcs","jaunes + blancs"),(871,40,"g","anglaise 15 + meringue 25"),(1743,0.5,"g","vanille de Madagascar"),(871,15,"g","caramel"),(1749,10,"ml","caramel"),("beurresel",5,"g","caramel"),("amande",8,"g","nougatine"),(871,8,"g","nougatine")]),
("Cheese Cake Saint-Sébastien",14,"Desserts",[(921,110,"g","type Philadelphia"),(1749,45,"ml",""),(871,25,"g",""),(823,1,"pcs",""),(1736,3,"g","")]),
("Café ou Thé Gourmand",12,"Desserts",[(926,7,"g","ou 1 sachet de thé (0,18 €)"),(838,1,"pcs",""),(1762,1,"pcs",""),(1749,35,"ml","mini crème brûlée"),(823,0.5,"pcs",""),(871,8,"g",""),(895,1,"pcs",""),(839,40,"ml","mini boule")]),
("La Brioche Perdue façon Crème Brûlée",14,"Desserts",[(923,200,"g",""),(823,1.3,"pcs","appareil + pâtissière"),(948,105,"ml","60 appareil + 45 pâtissière"),(1749,30,"ml",""),(871,20,"g",""),(1738,4,"g","pâtissière"),("cassonade",10,"g",""),(900,0.02,"pcs",""),(839,60,"ml","glace vanille"),(1767,0.25,"pcs","≈30 g framboises"),(1768,20,"g","kiwi")]),
]

FACT = {("kg","g"):0.001,("l","ml"):0.001,("l","cl"):0.01,("g","g"):1,("ml","ml"):1,("cl","cl"):1,("pcs","pcs"):1,("pièce","pcs"):1,("pcs","pièce"):1}
out_rows, md = [], []
missing_price, new_used = {}, {}
md.append("# Fiches techniques & food cost · Carte Le Garden\n")
md.append("Prix d'achat FoodEatUp (établissement 46) relevés le 02/12/2026. Prix de vente TTC de la carte, HT = TTC ÷ 1,10. "
          "Grammages par couvert, **à valider avec le Chef**. « ⚠ prix » = ingrédient dans FoodEatUp sans prix ; « ✗ à créer » = absent de FoodEatUp. "
          "Le coût affiché ne compte que les lignes qui ont un prix : c'est un minimum tant qu'il reste des ⚠/✗.\n")
summary=[]
for name, ttc, cat, lines in CARTE:
    ht = ttc/1.10; cost=0; incomplete=[]
    md.append(f"\n## {name} · {ttc:.2f} € TTC ({cat})\n\n| Ingrédient | Quantité | Coût | Remarque |\n|---|---|---|---|")
    for ref, q, u, rem in lines:
        if isinstance(ref,str):
            nm=NEW[ref]; new_used.setdefault(nm,[]).append(f"{name} ({q:g} {u})")
            c=None; status="✗ à créer"
        else:
            nm,pu,pr=P[ref]
            f=FACT.get((pu,u))
            if pr==0 or f is None:
                c=None; status="⚠ prix"; missing_price.setdefault(f"{nm} (id {ref}, unité {pu})",[]).append(f"{name} ({q:g} {u})")
            else:
                c=q*f*pr; cost+=c; status=""
        if c is None: incomplete.append(nm)
        md.append(f"| {nm} | {q:g} {u} | {('%.2f €'%c) if c is not None else status} | {rem} |")
        out_rows.append([name,ttc,cat,nm,ref if not isinstance(ref,str) else "",q,u,round(c,3) if c is not None else "",status,rem])
    fc=cost/ht*100
    flag = "" if not incomplete else f" (minimum : {len(incomplete)} ligne(s) sans prix)"
    md.append(f"\n**Coût matière : {cost:.2f} € · Prix HT : {ht:.2f} € · Food cost : {fc:.0f} %**{flag}")
    summary.append((name,ttc,cost,fc,len(incomplete)))

md.insert(2,"\n## Synthèse\n\n| Plat | Prix TTC | Coût matière | Food cost | Lignes sans prix |\n|---|---|---|---|---|\n"+
  "\n".join(f"| {n} | {t:.2f} € | {c:.2f} € | {f:.0f} % | {i or ''} |" for n,t,c,f,i in summary)+"\n")
md.append("\n## Ingrédients à créer dans FoodEatUp\n\n| Ingrédient | Utilisé dans |\n|---|---|")
for k,v in new_used.items(): md.append(f"| {k} | {'; '.join(v)} |")
md.append("\n## Ingrédients présents mais sans prix (ou unité à corriger)\n\n| Ingrédient | Utilisé dans |\n|---|---|")
for k,v in missing_price.items(): md.append(f"| {k} | {'; '.join(v)} |")
d=pathlib.Path(__file__).parent
(d/"FICHES-TECHNIQUES-CARTE.md").write_text("\n".join(md)+"\n")
with open(d/"fiches-techniques-carte.csv","w",newline="") as fh:
    w=csv.writer(fh,delimiter=";"); w.writerow(["plat","prix_ttc","categorie","ingredient","id_foodeatup","quantite","unite","cout","statut","remarque"]); w.writerows(out_rows)
for n,t,c,f,i in summary: print(f"{f:5.0f}% {c:6.2f}€ {t:5.2f} {'!'*i} {n}")
print("NEW:",list(new_used)); print("PRIX:",list(missing_price))
