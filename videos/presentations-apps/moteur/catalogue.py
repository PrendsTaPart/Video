#!/usr/bin/env python3
"""catalogue.py : écrit store/catalogue.json (jeux, vidéos, publications proposées), lu par le site du store.
Ne publie rien. Les textes viennent de paquet2.py et des dépôts des jeux ; l'état Google Play est relu à chaque passage."""
import os,json,re,glob,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor
import journal,paquet,paquet2
from lot2 import APPS2,PUBS2
RAC=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../../.."); SHA=subprocess.check_output(["git","-C",RAC,"rev-parse","HEAD"],text=True).strip()
U=lambda p:f"https://raw.githubusercontent.com/PrendsTaPart/Video/{SHA}/{p}"; E=lambda p:os.path.exists(f"{RAC}/{p}")
CAT={"Course et conduite":"course-des-toits course-des-quatre-jardins course-des-quais circuit-des-cimes-gt-3d livreur-de-nuit-3d drift-riviera-3d regate-vents-contraires-3d",
"Cuisine et gestion":"cafe-des-marees comptoir-en-fete-3d camping-soleil-party-3d port-soleil-missions-3d usine-des-lucioles ferme-de-la-lune colonie-soleil marche-des-etoiles patissier-des-tours-3d service-soda-3d royaume-des-ateliers shooter-bar-500 atelier-des-merveilles",
"Cartes et table":"salon-21-blackjack-3d roulette-neon-3d solitaire-royal-3d domino-royal-3d echecs-royaumes-vivants-3d fiesta-des-tables-3d arene-des-amis-3d petanque-des-cimes flipper-des-abysses-3d",
"Apprendre et découvrir":"ecole-de-riko clavier-magique braindcode-academy prompt-quest-ia maitre-des-prompts-pro cerveau-en-fete album-mondial planete-blagues pronoclip photographe-animaux-sauvages-3d orchestre-des-pluies archeologue-temples-perdus",
"Action et adresse":"nuit-chauve-souris phare-des-brumes horde-zombie-3d duel-des-siecles-3d boule-de-chantier-3d tours-jumelles-grue-3d tour-infinie-3d ascenseur-infini-3d echelle-de-la-lune-3d funambule-des-cimes-3d pompiers-des-forets-3d patinoire-des-pingouins-3d vol-des-abeilles-3d sonar-des-profondeurs-3d orbites-en-folie-3d maitre-cerfs-volants-3d forgeron-des-volcans-3d dresseur-de-vagues-3d vegefruite vegefruite-monde suspens-legumes"}
cat=lambda s:next((c for c,l in CAT.items() if s in l.split()),"Réflexion et puzzle")
MENTION={"alcool":"L'abus d'alcool est dangereux pour la santé. À consommer avec modération.","jeu":"Jetons fictifs, aucun argent réel. Joueurs Info Service : 09 74 75 13 13 (appel non surtaxé).","prono":"Aucun pari, aucun argent. Joueurs Info Service : 09 74 75 13 13 (appel non surtaxé)."}
ADULTE={"vegefruite":None,"pronoclip":"prono","salon-21-blackjack-3d":"jeu","roulette-neon-3d":"jeu","shooter-bar-500":"alcool"}
def textes1(s):
    r="App-flutter-renardo" if s=="riko" else s
    t=subprocess.run(["gh","api",f"repos/braindcode1/{r}/contents/communication/PRESENTATION-TEXTES.md?ref=claude/videos-presentation","-H","Accept: application/vnd.github.raw"],capture_output=True,text=True,check=True).stdout
    return {m[1].strip():"\n".join(l for l in m[2].strip().split("\n") if not l.startswith(("Fichier :","Version Short"))).strip() for m in re.finditer(r"^## (.+?)\n(.*?)(?=^#{1,2} |\Z)",t,re.S|re.M)}
def yt(t):
    m=re.match(r"Titre : (.+?)\nDescription :\n(.*)",t,re.S); return (m[1],m[2].strip()) if m else (None,t)
POSTS=[]; JEUX=[]
def post(jeu,slug,reseau,fmt,jour,heure,fichier,cover,texte,bloque,titre=None,st=None):
    POSTS.append(dict(id=f"{slug}-{reseau}-{fmt}".lower(),jeu_slug=jeu,reseau=reseau,format=fmt,jour=jour,heure=heure,video_url=fichier,miniature_url=cover,sous_titres_url=st,titre=titre,texte=texte,statut="bloque" if bloque else "a_valider",raison_blocage=bloque or None))
ATT="La fiche Google Play n'est pas encore en ligne."
old=[("ecole-de-riko" if s=="riko" else s,s) for s in journal.ORDRE]; P1={s:journal.APPS[k]["paquet"] for s,k in old}; P2={s:paquet2.paq(a) for s,a in APPS2.items()}
with ThreadPoolExecutor(8) as x:
    L=list({**P1,**P2}.items()); EN={s:r for (s,_),r in zip(L,x.map(lambda q:bool(q[1]) and paquet.public(q[1]),L))}
    TX=dict(zip([s for s,_ in old],x.map(lambda q:textes1(q[1]),old)))
fiche1={x["slug"]:x for x in json.load(open("../journal.json"))}
ordre=sorted([*P1,*P2],key=lambda s:(not EN[s],not E(f"journal-assets/jeux/{s}/pub-tiktok-1080x1920.mp4"))); jour=0
PAGES=json.load(open(f"{RAC}/store/pages-web.json"))  # pages publiques des jeux, adresses vérifiées
for n,s in enumerate(ordre):
    D=f"journal-assets/jeux/{s}"; os.makedirs(f"{RAC}/{D}",exist_ok=True); neuf=s in APPS2
    if neuf:
        A=APPS2[s]; ph,fait,*_=paquet2.T2[s]; nom,prix,hook=A["nom"],A["prix"],A["hook"]; pun=PUBS2[s]["scenes"][-1][0].replace("...","…"); ch=[A["vif"],A["accent"],A["sombre"]]; desc=f"{ph} {fait}"
        if not E(f"{D}/icone-officielle-512.png"):
            R="/home/user/"+A.get("depot",s)+"/"; i=R+A["icone"]
            if os.path.exists(i):
                from PIL import Image; m=Image.open(i).convert("RGBA"); m.thumbnail((512,512)); m.save(f"{RAC}/{D}/icone-officielle-512.png")
            for k,c in enumerate(paquet2.captures(s)): shutil.copyfile(c,f"{RAC}/{D}/capture-{k+1}{os.path.splitext(c)[1].lower()}")
    else:
        q=fiche1[s]["projet"]; A=journal.APPS["riko" if s=="ecole-de-riko" else s]; nom,prix,hook,pun=q["nom"],A["prix"],q["hook"],q["punchline"].replace("...","…"); c=q["charte"]; ch=[c["couleur_principale"],c["couleur_secondaire"],c["couleur_fond"]]; desc=re.sub(r" ?Prix : .*$","",q["description"]).strip()
    f=lambda x:U(f"{D}/{x}") if E(f"{D}/{x}") else None
    caps=[U(f"{D}/{os.path.basename(c)}") for c in sorted(glob.glob(f"{RAC}/{D}/capture-*"))]
    V=dict(pub=f("pub-tiktok-1080x1920.mp4"),story=f("story-1080x1920.mp4") if neuf else f("presentation-verticale-1080x1920.mp4"),youtube=f("youtube-1920x1080.mp4") if neuf else f("presentation-youtube-1920x1080.mp4"))
    cv=f("couverture-tiktok-1080x1920.jpg") or f("couverture-pub-1080x1920.jpg"); mi=f("miniature-youtube-1280x720.jpg"); V["tutoriel"]=f("tutoriel-1080x1920.mp4"); pq=P1.get(s) or P2.get(s)
    JEUX.append(dict(slug=s,nom=nom,categorie=cat(s),statut="en_ligne" if EN[s] else "bientot",adulte=s in ADULTE,mention_legale=MENTION.get(ADULTE.get(s)),accroche=hook,punchline=pun,description=desc,prix=prix or None,prix_confirme=EN[s],couleurs=dict(principale=ch[0],accent=ch[1],fond=ch[2]),icone_url=f("icone-officielle-512.png"),captures=caps,couverture_verticale_url=cv,miniature_youtube_url=mi,videos=V,google_play_url=f"https://play.google.com/store/apps/details?id={pq}" if EN[s] else None,page_web_url=PAGES.get(s),ordre=n+1))
    if not V["pub"]: continue
    jour+=1; b="" if EN[s] else ATT; st=f("sous-titres-pub-fr.vtt")
    if neuf:
        t=paquet2.textes(s); sto=t["Story (TikTok, Instagram, Facebook)"]; ss=f("sous-titres-story-fr.vtt"); a=yt(t["YouTube, Short"]); z=yt(t["YouTube, vidéo horizontale"])
        for r,h in (("instagram","12:00"),("facebook","12:15"),("tiktok","12:30")): post(s,s,r,"story",jour,h,V["story"],cv,sto,b,st=ss)
        post(s,s,"youtube","video",jour,"17:00",V["youtube"],mi,z[1],b,z[0],st); post(s,s,"tiktok","video",jour,"18:00",V["pub"],cv,t["TikTok, fil"],b,st=st)
        post(s,s,"instagram","reel",jour,"18:30",V["pub"],cv,t["Instagram, Reel"],b,st=st); post(s,s,"facebook","reel",jour,"19:00",V["pub"],cv,t["Facebook, Reel ou fil"],b,st=st); post(s,s,"youtube","short",jour,"20:00",V["pub"],cv,a[1],b,a[0],st)
    else:
        t=TX[s]; a=yt(t["YOUTUBE (pub, Short)"]); z=yt(t["YOUTUBE"]); cp=f("couverture-presentation-1080x1920.jpg")
        post(s,s,"youtube","video",jour,"17:00",V["youtube"],mi,z[1],b,z[0]); post(s,s,"tiktok","video",jour,"18:00",V["pub"],cv,t["TIKTOK (pub)"],b,st=st); post(s,s,"instagram","reel",jour,"18:30",V["pub"],cv,t["INSTAGRAM (pub, Reel)"],b,st=st); post(s,s,"facebook","reel",jour,"19:00",V["pub"],cv,t["FACEBOOK (pub)"],b,st=st); post(s,s,"youtube","short",jour,"20:00",V["pub"],cv,a[1],b,a[0],st)
        for r,k in (("tiktok","TIKTOK"),("instagram","INSTAGRAM"),("facebook","FACEBOOK")): post(s,s+"-presentation",r,{"tiktok":"video"}.get(r,"reel"),jour+3,"12:30",V["story"],cp,t[k],b)
src=open("prompt_muse.py").read(); ns={}; exec(src[src.index('TU=[("bouge"'):src.index("def tuto(")],ns)
for i,(s,m,ti,tx,c) in enumerate(ns["TU"]):
    T=f"{ti}\n{tx}\nCommente {m}, et je t'envoie {c}.\n#Claude #JeuVideo #3D #CreationDeJeux"; v=U(f"videos/tutos-jeux-3d/videos/{s}.mp4"); k=U(f"videos/tutos-jeux-3d/couvertures/{s}.jpg")
    for r,fm,h in (("tiktok","video","08:00"),("instagram","reel","08:15"),("facebook","reel","08:30"),("youtube","short","08:45")): post(None,"tuto-"+s,r,fm,i+1,h,v,k,T,"",ti)
for p in POSTS:
    if p["jeu_slug"] in ADULTE and p["statut"]!="bloque": p["avertissement"]="18 ans et plus : activer la restriction d'âge. Aucune publicité payante."
json.dump(dict(version=1,commit=SHA,jeux=JEUX,publications=POSTS),open(f"{RAC}/store/catalogue.json","w"),ensure_ascii=False,indent=1)
print(len(JEUX),"jeux,",sum(EN.values()),"en ligne,",sum(bool(j["videos"]["pub"]) for j in JEUX),"avec vidéos,",len(POSTS),"publications, sans icône :",[j["slug"] for j in JEUX if not j["icone_url"]],"sans captures :",[j["slug"] for j in JEUX if not j["captures"]])
