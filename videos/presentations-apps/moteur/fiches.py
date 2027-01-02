#!/usr/bin/env python3
"""Réunit, pour chaque application, sa fiche Google Play et ses vidéos.
fiches.py <textes extraits des dépôts .json> <sortie privée .md> [noms des jeux en création .txt]
Écrit store/fiches-google-play.json (jeux terminés seulement) et un dossier complet pour Muse. À lancer après catalogue.py."""
import json,sys,re,os,glob,subprocess
from PIL import Image
RAC=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../../.."); EX=json.load(open(sys.argv[1])); C=json.load(open(f"{RAC}/store/catalogue.json"))
PUBS={}
for p in C["publications"]: PUBS.setdefault(p["jeu_slug"],[]).append(p["id"])
def net(t):
    if not t: return None
    t=re.sub(r"<!--.*?-->","",t).strip().strip("`").strip()
    return None if "à remplir" in t else t
def prive(t): return t and re.sub(r"\n{3,}","\n\n","\n".join(l for l in t.split("\n") if "@" not in l)).strip()
def visuel(s):
    o=f"journal-assets/jeux/{s}/presentation-1024x500.jpg"
    if not os.path.exists(f"{RAC}/{o}"):
        r="/home/user/"+s; L=[x for x in glob.glob(r+"/**/*.[pj][np]g",recursive=True) if re.search(r"1024x500",x) and not re.search(r"(-[BC]\.|variante|option|sans-texte|en-US)",x)]
        if not L: return None
        L.sort(key=lambda x:("fiche" not in x,len(x))); im=Image.open(L[0]).convert("RGB")
        if im.size!=(1024,500): return None
        im.save(f"{RAC}/{o}",quality=90)
    return f"https://raw.githubusercontent.com/PrendsTaPart/Video/{C['commit']}/{o}"
OUT=[]
for j in C["jeux"]:
    e=EX.get(j["slug"],{}); co,lo=net(e.get("courte")),net(e.get("longue")); ti=net(e.get("titre"))
    if ti and len(ti)>30: ti=None
    V={k:v for k,v in j["videos"].items() if v}
    OUT.append(dict(slug=j["slug"],nom=j["nom"],statut=j["statut"],google_play_url=j["google_play_url"],page_web_url=j.get("page_web_url"),prix=j["prix"],prix_confirme=j["prix_confirme"],adulte=j["adulte"],mention_legale=j["mention_legale"],
      fiche=dict(titre=ti or j["nom"],description_courte=co if co and len(co)<=80 else None,description_complete=lo or j["description"],complete=bool(lo),notes_de_version=net(e.get("notes")),categorie=(re.split(r"\*\*|\. |\(| : |, au choix",e.get("categorie") or "")[0].strip(" .") or None) if "remplir" not in (e.get("categorie") or "") else None),
      accroche=j["accroche"],punchline=j["punchline"],visuels=dict(icone=j["icone_url"],presentation_1024x500=visuel(j["slug"]),captures=j["captures"],couverture_verticale=j["couverture_verticale_url"],miniature_youtube=j["miniature_youtube_url"]),videos=V,publications=PUBS.get(j["slug"],[])))
pub=json.loads(json.dumps(OUT))
for x in pub: x["fiche"]["description_complete"]=prive(x["fiche"]["description_complete"])
json.dump(dict(version=1,commit=C["commit"],applications=pub),open(f"{RAC}/store/fiches-google-play.json","w"),ensure_ascii=False,indent=1)
P={p["id"]:p for p in C["publications"]}; creer=[x.strip() for x in open(sys.argv[3]) if x.strip()] if len(sys.argv)>3 else []
ST=dict(en_ligne="EN LIGNE : vidéos publiables",bientot="BIENTÔT : ne rien publier tant que la fiche Google Play n'est pas ouverte")
L=[f"# Dossier Muse : {len(OUT)+len(creer)} applications","",f"{sum(x['statut']=='en_ligne' for x in OUT)} en ligne · {sum(x['statut']=='bientot' for x in OUT)} terminées, pas encore ouvertes sur Google Play · {len(creer)} en création.","","## Règles","","- Publie seulement les applications marquées EN LIGNE, et seulement après le oui de Mika pour chaque lot.","- Pour les autres, prépare en brouillon. N'écris ni lien d'achat, ni date, ni prix tant que la fiche n'est pas ouverte.","- Reprends les textes tels quels. N'invente aucun avis, chiffre, classement ou promesse.","- Applications 18+ : active la restriction d'âge, garde la mention légale, aucune publicité payante.","- Les textes complets de chaque post, réseau par réseau, avec jour et heure, sont dans PROMPT-MUSE.md et dans le catalogue.","- Catalogue : https://raw.githubusercontent.com/PrendsTaPart/Video/refs/heads/claude/upbeat-feynman-tr6usw/store/catalogue.json",""]
for n,x in enumerate(OUT,1):
    f=x["fiche"]; v=x["visuels"]; L+=[f"## {n}. {x['nom']}","",f"**{ST[x['statut']]}**"+(" · **18+**" if x["adulte"] else ""),""]
    L+=[f"- Titre Google Play : {f['titre']}",f"- Description courte : {f['description_courte'] or 'à écrire'}",f"- Catégorie : {f['categorie'] or 'à choisir'}",f"- Prix : {x['prix'] or 'à fixer'}"+("" if x["prix_confirme"] else " (prévu, à confirmer)")]
    if x["google_play_url"]: L.append(f"- Google Play : {x['google_play_url']}")
    if x["page_web_url"]: L.append(f"- Page du jeu : {x['page_web_url']}")
    if x["mention_legale"]: L.append(f"- Mention obligatoire : {x['mention_legale']}")
    L+=[f"- Accroche : {x['accroche']}",f"- Punchline : {x['punchline']}","","Description complète"+("" if f["complete"] else " (résumé : la fiche du dépôt n'est pas remplie)")+" :","","\n".join("> "+l for l in (f["description_complete"] or "").split("\n")),""]
    if f["notes_de_version"]: L+=["Notes de version : "+f["notes_de_version"].replace("\n"," "),""]
    L.append("Vidéos :"); L+=[f"- {dict(pub='TikTok, Reel, Short (9:16)',story='Story (9:16)',youtube='YouTube (16:9)',tutoriel='Tutoriel (9:16)')[k]} : {u}" for k,u in x["videos"].items()] or ["- aucune"]
    L+=["","Images :"]+[f"- {k} : {u}" for k,u in (("Icône",v["icone"]),("Bannière 1024x500",v["presentation_1024x500"]),("Couverture verticale",v["couverture_verticale"]),("Miniature YouTube",v["miniature_youtube"])) if u]+[f"- Capture {i} : {u}" for i,u in enumerate(v["captures"],1)]
    if x["publications"]: L+=["",f"Publications préparées : {len(x['publications'])} ("+", ".join(sorted({P[i]['reseau'] for i in x['publications']}))+")"]
    L.append("")
if creer: L+=["## Jeux en création : rien à publier","","Aucune vidéo, aucun prix et aucune fiche pour l'instant. Ne pas les annoncer.",""]+[f"{len(OUT)+i}. {c}" for i,c in enumerate(creer,1)]
open(sys.argv[2],"w").write("\n".join(L)+"\n")
print(len(OUT),"fiches, complètes",sum(x["fiche"]["complete"] for x in OUT),"· courtes",sum(bool(x["fiche"]["description_courte"]) for x in OUT),"· bannières",sum(bool(x["visuels"]["presentation_1024x500"]) for x in OUT),"· sans complète :",[x["slug"] for x in OUT if not x["fiche"]["complete"]],"· sans courte :",[x["slug"] for x in OUT if not x["fiche"]["description_courte"]],"· vidéos",sum(bool(x["videos"]) for x in OUT))
