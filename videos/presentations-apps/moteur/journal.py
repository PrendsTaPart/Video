#!/usr/bin/env python3
"""journal.py <sorties> : copie dans journal-assets/jeux/<projet>/ les vidéos, couvertures, icône et vraies captures de chaque jeu.
Ne publie rien. `journal.py --json <commit>` écrit les fiches (projet, assets, épisode) à déposer en brouillon dans le journal."""
import sys, os, json, glob, shutil, subprocess
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ICI)
from apps import APPS
from pubs import PUBS
from paquet import T, public
RAC=os.path.abspath(ICI+"/../../.."); BASE=RAC+"/journal-assets/jeux"
F="docs/fiche-google-play/"
CAP={"album-mondial":F+"visuels/telephone/[168]*","atelier-des-merveilles":F+"captures/telephone-*","cafe-des-marees":F+"images/telephone/*","clavier-magique":F+"visuels/telephone/*","colonie-soleil":"store/captures/brutes/*",
"course-des-quatre-jardins":F+"telephone/*","course-des-toits":F+"telephone/*","cube-jardin":F+"captures/telephone/*","nuit-chauve-souris":F+"images/telephone-*","pelotes-et-tricots":"store/fr-FR/images/telephone/*","phare-des-brumes":F+"captures/*",
"pronoclip":"docs/ecrans/*","sortie-des-lucioles":"store/fr-FR/images/captures-telephone/*","suspens-legumes":F+"assets/telephone/*","vegefruite":"store/visuels/telephone/*","vegefruite-monde":"communication/store/telephone/*","riko":"play/captures/*"}
VID=[("gameplay-vertical-1080x1920.mp4","pub-tiktok-1080x1920.mp4"),("presentation-verticale-1080x1920.mp4","presentation-verticale-1080x1920.mp4"),("presentation-youtube-1920x1080.mp4","presentation-youtube-1920x1080.mp4"),
("couverture-gameplay-1080x1920.jpg","couverture-pub-1080x1920.jpg"),("couverture-verticale-1080x1920.jpg","couverture-presentation-1080x1920.jpg"),("miniature-youtube-1280x720.jpg","miniature-youtube-1280x720.jpg"),
("sous-titres-gameplay-fr.srt","sous-titres-pub-fr.srt"),("sous-titres-fr.srt","sous-titres-presentation-fr.srt")]
ORDRE="riko vegefruite suspens-legumes vegefruite-monde cube-jardin course-des-toits pelotes-et-tricots sortie-des-lucioles phare-des-brumes atelier-des-merveilles cafe-des-marees course-des-quatre-jardins nuit-chauve-souris colonie-soleil album-mondial clavier-magique pronoclip".split()
def projet(s): return "ecole-de-riko" if s=="riko" else s
def captures(s):
    if s=="phare-des-brumes": return sorted(glob.glob("/tmp/claude-0/s/330947852493/scratchpad/phare/*.png"))
    R="/home/user/"+APPS[s].get("depot",s)+"/"; f=sorted(x for x in glob.glob(R+CAP[s]) if x.lower().endswith((".png",".jpg",".webp"))); assert len(f)>=3,(s,f); return f[:4]
def vtt(a,b): open(b,"w").write("WEBVTT\n\n"+"\n".join(l.replace(",",".") if "-->" in l else l for l in open(a).read().split("\n")))
def copier(O):
    for s in ORDRE:
        D=f"{BASE}/{projet(s)}"; os.makedirs(D,exist_ok=True); R="/home/user/"+APPS[s].get("depot",s)+"/"
        for a,b in VID:
            if a.endswith(".srt"): vtt(f"{O}/{s}/{a}",f"{D}/{b[:-4]}.vtt")
            else: shutil.copyfile(f"{O}/{s}/{a}",f"{D}/{b}")
        shutil.copyfile(R+APPS[s]["icone"],D+"/icone-officielle-512.png")
        for i,f in enumerate(captures(s)): shutil.copyfile(f,f"{D}/capture-{i+1}{os.path.splitext(f)[1].lower()}")
        print(s,sum(os.path.getsize(x) for x in glob.glob(D+"/*"))//10**6,"Mo")
def fiches(c):
    from PIL import Image
    U=lambda p:f"https://raw.githubusercontent.com/PrendsTaPart/Video/{c}/journal-assets/jeux/{p}"; out=[]
    for i,s in enumerate(ORDRE):
        A=APPS[s]; P=projet(s); n=A["nom"]; dep="App-flutter-renardo" if s=="riko" else s; tags=["jeux-braindcode",P]; phrase,fait,acc,_=T[s]; pub=public(A["paquet"]); play="https://play.google.com/store/apps/details?id="+A["paquet"]
        def a(cat,titre,f,src,**k): return dict(projet_slug=P,url=U(f"{P}/{f}"),categorie=cat,titre=f"{n} · {titre}",source=src,tags=tags,**k)
        v="Montage Braindcode à partir du vrai gameplay, voix de synthèse ElevenLabs"; L=[
         a("video","Pub TikTok verticale","pub-tiktok-1080x1920.mp4",v,largeur=1080,hauteur=1920,poster=U(f"{P}/couverture-pub-1080x1920.jpg"),sous_titres=U(f"{P}/sous-titres-pub-fr.vtt")),
         a("video","Présentation verticale 30 s","presentation-verticale-1080x1920.mp4",v,largeur=1080,hauteur=1920,poster=U(f"{P}/couverture-presentation-1080x1920.jpg"),sous_titres=U(f"{P}/sous-titres-presentation-fr.vtt")),
         a("video","Présentation YouTube 30 s","presentation-youtube-1920x1080.mp4",v,largeur=1920,hauteur=1080,poster=U(f"{P}/miniature-youtube-1280x720.jpg"),sous_titres=U(f"{P}/sous-titres-presentation-fr.vtt")),
         a("image","Couverture de la pub","couverture-pub-1080x1920.jpg","Montage Braindcode, vrais écrans",largeur=1080,hauteur=1920),a("image","Couverture de la présentation","couverture-presentation-1080x1920.jpg","Montage Braindcode, vrais écrans",largeur=1080,hauteur=1920),
         a("image","Miniature YouTube","miniature-youtube-1280x720.jpg","Montage Braindcode, vrais écrans",largeur=1280,hauteur=720),a("icone","Icône officielle","icone-officielle-512.png",f"Fichier officiel du dépôt {dep}",largeur=512,hauteur=512)]
        for f in sorted(glob.glob(f"{BASE}/{P}/capture-*")): l,h=Image.open(f).size; b=os.path.basename(f); L.append(a("ecran","Capture réelle "+b[8],b,f"Capture réelle de l'application, dépôt {dep}",largeur=l,hauteur=h))
        S=PUBS[s]["scenes"]; ad=s in("vegefruite","pronoclip")
        out.append(dict(slug=P,depot=s,public=pub,projet=dict(slug=P,nom=n,url=play,categorie="moi",hook=A["hook"],punchline=S[-1][0].replace("trois D","3D"),description=f"{phrase} {fait}"+("" if "18" in fait or not ad else " Réservé aux plus de 18 ans.")+f" Prix : {A['prix']}.",
          charte=dict(couleur_principale=A["vif"],couleur_secondaire=A["accent"],couleur_fond=A["sombre"],couleur_texte="#FFFFFF"),liens=[dict(type="android",libelle="Google Play",url=play)] if pub else []),assets=L,
          episode=dict(episode=157+i,serie="quotidien",projet_slug=P,titre=f"{n} : {A['hook']}",video_url=U(f"{P}/pub-tiktok-1080x1920.mp4"),miniature_url=U(f"{P}/couverture-pub-1080x1920.jpg"),tags=["jeux","un jeu par jour",P],
            texte=f"{S[0][0]}\n\n{phrase}\n{fait}\n\n{n}, {A['prix']} sur Google Play.\n\n{S[-1][0]}".replace("trois D","3D"))))
    json.dump(out,open(ICI+"/../journal.json","w"),ensure_ascii=False,indent=1); print(len(out),"fiches")
if __name__=="__main__": fiches(sys.argv[2]) if sys.argv[1]=="--json" else copier(sys.argv[1])
