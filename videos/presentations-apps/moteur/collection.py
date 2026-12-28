#!/usr/bin/env python3
"""collection.py <travail> : prépare la vidéo « un nouveau jeu chaque jour » (17 jeux créés, 14 en préparation).
Même voix, mêmes règles que prep.py. Les prochains jeux n'ont encore ni image ni gameplay : on ne montre que leur nom et leur prix."""
import sys, os, json, glob, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep import *
ORDRE = "riko vegefruite-monde cube-jardin course-des-toits pelotes-et-tricots sortie-des-lucioles phare-des-brumes atelier-des-merveilles cafe-des-marees course-des-quatre-jardins nuit-chauve-souris colonie-soleil album-mondial clavier-magique suspens-legumes vegefruite pronoclip".split()
SUITE = [("Convoi Arc-en-Ciel","3,99 €"),("Pétanque des Cimes","4,99 €"),("Ferme de la Lune","6,99 €"),("Planète Blagues",""),("Course des Quais","5,99 €"),("Usine des Lucioles","7,99 €"),("Royaume des Ateliers","6,99 €"),
 ("Tri des Saisons","3,99 €"),("Flèches des Étoiles","2,99 €"),("Blocs du Potager","2,99 €"),("Cerveau en Fête","9,99 €"),("Étincelle Quotidienne","4,99 €"),("Croix des Nombres","4,99 €"),("Braindcode Academy","19,99 €")]
JEUX = ["Fais la course avec Riko.","Sauve les graines.","Pose des légumes carrés.","Cours sur les toits.","Range tes pelotes avant le chat.","Libère les lucioles.","Rallume le phare.","Réveille l'atelier.","Ouvre un café.","Lance le dé.","Croque une cerise.","Creuse une colonie.","Colle tes cartes.","Joue du piano.","Démasque le coupable.","Et pour les plus de dix-huit ans : des fruits qui font leur cinéma,","et des pronos en trois D."]
SCENES = [("hook","Et si demain matin... un nouveau jeu t'attendait ?"),("defi","C'est le défi de Braindcode : un nouveau jeu chaque jour, sur Google Play !")]+[("jeu",x) for x in JEUX]+[("mur","Dix-sept jeux !"),
 ("suite","Et après ? Quatorze autres se préparent."),("s0","Un convoi arc-en-ciel."),("s1","Une pétanque à la montagne."),("s2","Une ferme sous la lune."),("s3","Et même une planète de blagues !"),
 ("carte","Braindcode : un jeu par jour, à partir de deux euros quatre-vingt-dix-neuf."),("punch","Alors... on joue à quoi, demain ?")]
def texte(): return " ".join(x[1] for x in SCENES)
PLANS = {}  # slug : plan choisi à la main ; sinon le premier plan du hook de sa pub
def main(W):
    D=f"{W}/collection"; os.makedirs(D+"/i",exist_ok=True)
    for x in glob.glob(D+"/i/*"): os.remove(x)
    T=json.load(open(f"{VOIX}/collection.json")); mots=T["mots"]; v=audio(f"{VOIX}/collection.mp3")
    assert " ".join(m[0] for m in mots)==texte()
    idx=[];p=0
    for _,x in SCENES: idx.append(p); p+=len(x.split())
    bornes=[0]
    for i in idx[1:]:
        z=i-1
        while mots[z][0] in "?!:;": z-=1
        deb=max(mots[z][2]-.02 if z<i-1 else mots[z][1]+.12, mots[i][1]-.40); a,b=int(deb*SR),int((mots[i][1]+.05)*SR); w=int(.05*SR)
        b=max(b,a+2*w); e=np.convolve(np.abs(v[a:b]),np.ones(w)/w,"same"); bornes.append(a+int(e.argmin()))
    bornes.append(len(v)); parole=len(v)/SR
    poids=[.8 if k=="defi" else 2.2 if k=="mur" else 1.4 if k in("s3","carte") else 1 for k,_ in SCENES][:-1]; poids[17]=.3
    pause=max(.12,min(.42,(59.5-2.6-parole-.15)/sum(poids))); dur=round((.15+parole+pause*sum(poids)+2.6)*FPS)/FPS
    n=int(dur*SR); piste=np.zeros(n+SR,np.float32); t=.15; dec=[]
    for k in range(len(bornes)-1):
        s=v[bornes[k]:bornes[k+1]].copy(); f=int(.006*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); i=int(t*SR); piste[i:i+len(s)]+=s; dec.append(t-bornes[k]/SR); t+=len(s)/SR+pause*(poids[k] if k<len(poids) else 0)
    voix=piste[:n]; sc=[]; lim=idx+[len(mots)]
    for k,(typ,_) in enumerate(SCENES):
        ws=[[m[0],m[1]+dec[k],m[2]+dec[k]] for m in mots[lim[k]:lim[k+1]]]; sc.append(dict(typ=typ,t0=0 if k==0 else ws[0][1]-.16,brut=ws,mots=fusion(ws)))
    for a,b in zip(sc,sc[1:]+[dict(t0=dur)]): a["t1"]=b["t0"]
    jeux=[]
    for i,s in enumerate(ORDRE):
        A=APPS[s]; R="/home/user/"+A.get("depot",s)+"/"; S=sc[2+i]; q=PLANS.get(s) or PUBS[s]["scenes"][0][1][0]; cl={**A["clips"],**PUBS[s].get("clips",{})}
        d=S["t1"]-S["t0"]; vit=q[2] if len(q)>2 else 1; cad=q[3] if len(q)>3 else A["cadre"]; f=sorted(glob.glob(R+cl[q[0]][0])); assert len(f)==1,(s,f)
        x,y,l,h=cad; pay=l>h; larg=1100 if pay else 780; haut=int(round(larg*h/l/2)*2); base="" if (A.get("paysage") and q[0]=="G") else "scale=1080:1920,"
        run("ffmpeg","-y","-v","error","-ss",f"{q[1]:.3f}","-t",f"{d*vit+.4:.3f}","-i",f[0],"-an","-vf",f"{base}crop={l}:{h}:{x}:{y},setpts=(PTS-STARTPTS)/{vit},fps={FPS},scale={larg}:{haut}:flags=lanczos","-q:v","3","-start_number","0",f"{D}/i/{i:02d}_%04d.jpg")
        nb=len(glob.glob(f"{D}/i/{i:02d}_*.jpg")); assert nb>=int(d*FPS),(s,nb,d)
        Image.open(R+A["icone"]).convert("RGBA").resize((400,400),Image.LANCZOS).save(f"{D}/ico{i:02d}.png")
        jeux.append(dict(nom=A["nom"],prix=A["prix"],n=nb,l=larg,h=haut,sombre=A["sombre"],accent=A["accent"],vif=A["vif"],adulte=bool(A.get("adulte"))))
    run("cp","/home/user/"+APPS["riko"].get("depot","riko")+"/"+APPS["riko"]["police"],D+"/police.ttf"); run("cp",ICI+"/logo-braindcode.png",D+"/logo.png")
    ev=[(s["t0"]-.1,"souffle") for s in sc[1:]]
    for i,s in enumerate(sc):
        if s["typ"]=="jeu": ev.append((s["t0"]+.1,("n1","n2","n3")[i%3]))
        if s["typ"] in("mur","carte"): ev+=[(s["t0"]+.2,"n1"),(s["t0"]+.32,"n2"),(s["t0"]+.44,"n3")]
    m=musique_calculee("album",n); m=m/(np.sqrt(np.mean(m**2))+1e-9)*.10
    w=int(.18*SR); env=np.convolve(np.abs(voix),np.ones(w)/w,"same"); env=np.convolve(np.minimum(1,env/.03),np.ones(w)/w,"same")
    voix=voix/(np.sqrt(np.mean(voix[np.abs(voix)>.02]**2))+1e-9)*.16; m=m*(.62-.40*env); g=np.ones(n,np.float32); a=int(1.2*SR); g[-a:]=np.linspace(1,0,a)**1.5
    ecrire(D+"/brut.wav",(voix+(m+synth(ev,n)*.45)*g)*.7); run("ffmpeg","-y","-v","error","-i",D+"/brut.wav","-af","alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000",D+"/son.wav")
    json.dump(dict(duree=dur,fps=FPS,scenes=[{k:s[k] for k in("typ","t0","t1","mots")} for s in sc],jeux=jeux,suite=SUITE),open(D+"/data.json","w"),ensure_ascii=False)
    def h(t): ms=int(round(t*1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
    with open(D+"/sous-titres-fr.srt","w") as f:
        for i,s in enumerate(sc): f.write(f"{i+1}\n{h(s['brut'][0][1])} --> {h(min(s['t1']-.02,s['brut'][-1][2]+.35))}\n{SCENES[i][1].replace(' ?',chr(160)+'?').replace(' !',chr(160)+'!').replace(' :',chr(160)+':')}\n\n")
    print("collection",dur,"s, pause",round(pause,2))
if __name__=="__main__": main(sys.argv[1])
