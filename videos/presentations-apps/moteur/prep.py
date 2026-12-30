#!/usr/bin/env python3
"""Prépare une application : plans extraits en images, voix espacée, musique mixée, données JSON.
Usage : prep.py <travail> <slug>...    (dépôts attendus dans /home/user)
Un nom « pub:<slug> » prépare la pub décrite dans pubs.py ; « story:<slug> » la version courte
(accroche, moment fort, carte de fin, punchline) avec la même voix. « @@depot/chemin » prend un fichier d'un autre dépôt."""
import sys, json, glob, os, re, subprocess, wave
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apps import APPS
from pubs import PUBS
ICI = os.path.dirname(os.path.abspath(__file__)); VOIX = os.path.join(ICI, "..", "voix")
SR, FPS, DUREE = 48000, 30, 30.0
FIN = 3.0  # maintien après le dernier mot

def run(*a): subprocess.run(a, check=True, stdin=subprocess.DEVNULL)
def audio(p, extra=()):
    r = subprocess.run(["ffmpeg","-v","error","-i",p,*extra,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
def ecrire(p, x):
    with wave.open(p,"wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes())

NB = [("trois cent vingt","320"),("huit cent quarante","840"),("trois cent soixante-cinq","365"),("trois cent soixante","360"),("cinq cents","500"),("quatre-vingts","80"),("cent cinquante","150"),("deux mille","2 000"),("six cents","600"),("vingt-quatre","24"),("vingt et un.","21."),("vingt et un,","21,"),("cinquante","50"),("quarante-huit","48"),("cinquante-deux","52"),("cent vingt","120"),("quatre cents","400"),("deux cents","200"),("trois cents","300"),
      ("quarante","40"),("soixante","60"),("cent ans.","100 ans."),("trois d,","3D,"),("trois d.","3D.")]
def fusion(mots):
    """Colle la ponctuation isolée au mot précédent, écrit les grands nombres en chiffres."""
    m=[]
    for t,a,b in mots:
        if t in "?!:;" and m: m[-1][0]+="\u00a0"+t; m[-1][2]=b
        else: m.append([t,a,b])
    out=[]; i=0
    while i<len(m):
        for k,v in NB:
            n=k.count(" ")+1; g=" ".join(x[0] for x in m[i:i+n]).lower()
            fin=g[len(k):] if g.startswith(k) else "x"
            if len(m[i:i+n])==n and fin in ("",",",".","..."): out.append([v+fin,m[i][1],m[i+n-1][2]]); i+=n; break
        else: out.append(m[i]); i+=1
    return out

def couper(mots):
    """Groupes courts : 5 mots au plus, coupe aux signes de ponctuation."""
    g=[[]]
    for w in mots:
        g[-1].append(w); n=len(g[-1]); car=sum(len(x[0])+1 for x in g[-1])
        if w[0][-1] in ".!?:…" or w[0].endswith("...") or (w[0][-1]=="," and (n>=2 or car>9)) or n>=5 or car>=25: g.append([])
    g=[x for x in g if x]
    # pas de mot seul en fin de phrase
    i=1
    while i<len(g):
        if len(g[i])==1 and len(g[i-1])>=3 and g[i-1][-1][0][-1] not in ".!?:,":
            g[i].insert(0,g[i-1].pop())
        i+=1
    return g

def synth(ev, n):
    """Bruitages calculés ici : souffle de transition, petites notes de fin. Aucun son externe."""
    r=np.random.default_rng(7); y=np.zeros(n+SR,np.float32)
    for t,k in ev:
        i=int(t*SR)
        if k=="souffle":
            L=int(.42*SR); x=r.standard_normal(L); u=np.linspace(0,1,L)
            f=np.fft.rfft(x); fr=np.fft.rfftfreq(L,1/SR); x=np.fft.irfft(f*np.exp(-((np.log2(np.maximum(fr,1))-10.6)/.9)**2),L)
            x=x/np.abs(x).max()*np.sin(np.pi*u)**2*.16
        else:
            f0={"n1":784,"n2":988,"n3":1319}[k]; L=int(.7*SR); u=np.arange(L)/SR
            x=(np.sin(2*np.pi*f0*u)+.35*np.sin(4*np.pi*f0*u))*np.exp(-u*7)*.13*np.minimum(1,u*400)
        i=max(0,i); y[i:i+L]+=x[:max(0,len(y)-i)]
    return y[:n]

def musique_calculee(genre, n):
    """Deux boucles originales, écrites et calculées ici (accords + basse + percussions)."""
    bpm=112 if genre=="album" else 124; b=60/bpm; y=np.zeros(n+4*SR); r=np.random.default_rng(3)
    acc=[[60,64,67],[57,60,64],[65,69,72],[67,71,74]] if genre=="album" else [[57,60,64],[57,60,64],[53,57,60],[55,59,62]]
    mel=[76,79,84,79,81,79,76,72] if genre=="album" else [69,72,76,72,74,72,69,67]
    def note(t,m,d,v,forme):
        i=int(t*SR); L=int(d*SR); 
        if i+L>len(y): return
        u=np.arange(L)/SR; f=440*2**((m-69)/12)
        if forme=="cloche": x=(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*2*f*u)*np.exp(-u*6)+.2*np.sin(2*np.pi*3*f*u)*np.exp(-u*10))*np.exp(-u*4)
        elif forme=="basse": x=np.tanh(1.6*np.sin(2*np.pi*f*u))*np.exp(-u*3)
        else: x=(np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*f*1.004*u))*np.exp(-u*5)
        y[i:i+L]+=x*v*np.minimum(1,u*300)*np.minimum(1,(d-u)*80)
    t=0; k=0
    while t<n/SR:
        a=acc[(k//4)%4]
        note(t,a[0]-24,b*.9,.28,"basse"); note(t+b/2,a[0]-12,b*.4,.14,"basse")
        for q in (.5,) if genre=="album" else (.25,.5,.75):
            for m in a: note(t+q*b,m,.3,.07,"pince")
        if k%8<7: note(t,mel[(k*3)%8],.7,.10,"cloche")
        if k%2==0: note(t+b*.75,mel[(k*3+2)%8],.5,.07,"cloche")
        i=int(t*SR); L=int(.16*SR); u=np.arange(L)/SR
        y[i:i+L]+=np.sin(2*np.pi*(50*u+60*(1-np.exp(-u*30))/30*2))*np.exp(-u*18)*.4
        if k%2:
            L=int(.12*SR);u=np.arange(L)/SR; x=r.standard_normal(L); y[i:i+L]+=np.diff(x,prepend=0)*np.exp(-u*32)*.09
        for q in (0,.5):
            j=int((t+q*b)*SR); L=int(.04*SR); x=np.diff(r.standard_normal(L),prepend=0); y[j:j+L]+=x*np.exp(-np.arange(L)/SR*110)*.045
        t+=b; k+=1
    return (y[:n]/np.abs(y[:n]).max()*.8).astype(np.float32)

def prep(W, slug):
    story=slug.startswith("story:"); pub=story or slug.startswith("pub:"); slug=slug.split(":")[-1]; A=dict(APPS[slug]); dur=DUREE; tenue=FIN
    R="/home/user/"+A.get("depot",slug)+"/"; D=f"{W}/{slug}"+("-story" if story else "-pub" if pub else ""); os.makedirs(D+"/i",exist_ok=True)
    for x in glob.glob(D+"/i/*"): os.remove(x)
    ou=lambda x: "/home/user/"+x[2:] if x.startswith("@@") else R+x
    base_voix=f"{VOIX}/{slug}"+("-pub" if pub else "")
    T=json.load(open(base_voix+".json")); mots=T["mots"]; v=audio(base_voix+".mp3")
    if pub: P0=PUBS[slug]; A["clips"]={**A["clips"],**P0.get("clips",{})}; A["scenes"]=[(x[0],x[1]) for x in P0["scenes"]]; tenue=2.4
    sc_def=list(PUBS[slug]["scenes"]) if pub else None
    # --- scènes : repérer le premier mot de chaque scène, puis le nom + prix pour la carte de fin
    txt=[m[0] for m in mots]
    def cherche(deb,apres):
        d=deb.split()
        for i in range(apres,len(txt)):
            if [x.strip(",.") for x in txt[i:i+len(d)]]==[x.strip(",.") for x in d]: return i
        raise SystemExit(f"{slug}: « {deb} » introuvable")
    idx=[];p=0
    if pub:
        assert " ".join(txt)==" ".join(x[0] for x in A["scenes"]),slug
        for x,_ in A["scenes"]: idx.append(p); p+=len(x.split())
    for deb,_ in A["scenes"] if not pub else []: idx.append(cherche(deb,p)); p=idx[-1]+1
    if not pub:
        prix=next(i for i in range(len(txt)-1,0,-1) if txt[i].startswith("euros"))  # nombre + euros
        idx.append(max(i for i in range(prix) if txt[i][-1] in ".!?")+1)
    assert idx==sorted(idx) and idx[0]==0,(slug,idx)
    nfin=len(idx)-(2 if pub else 1)  # scène de la carte de prix
    # --- pauses : on coupe la voix au point le plus calme entre deux phrases
    bornes=[0]
    for i in idx[1:]:
        z=i-1
        while mots[z][0] in "?!:;": z-=1
        deb=max(mots[z][2]-.02 if z<i-1 else mots[z][1]+.12, mots[i][1]-.40); a,b=int(deb*SR),int((mots[i][1]+.05)*SR); w=int(.05*SR)
        e=np.convolve(np.abs(v[a:b]),np.ones(w)/w,"same"); bornes.append(a+int(e.argmin()))
    bornes.append(len(v)); lim=idx+[len(mots)]; morceaux=[(bornes[k],bornes[k+1],lim[k],lim[k+1]) for k in range(len(idx))]
    if story:  # accroche, scènes fêtées (la carte et la punchline ferment toujours)
        garde=[0]+[k for k in range(1,len(idx)-2) if sc_def[k][3]][:1]+[len(idx)-2,len(idx)-1]
        morceaux=[morceaux[k] for k in garde]; sc_def=[sc_def[k] for k in garde]; A["scenes"]=[A["scenes"][k] for k in garde]; idx=[m[2] for m in morceaux]; nfin=len(idx)-2
    parole=sum(b-a for a,b,_,_ in morceaux)/SR; pause=(dur-tenue-parole-.15)/(len(idx)-1); pause=max(.35,min(2.3,pause))
    poids=[1]*(len(idx)-1)
    if pub:  # respirations de gameplay, courtes après le hook, avant le prix et avant la punchline
        poids[0]=.5; poids[-2]=.6; poids[-1]=.45; cible=P0.get("cible",59.6) if not story else 17; pause=max(.3,min(2.2,(cible-tenue-parole-.15)/sum(poids))); dur=round((.15+parole+pause*sum(poids)+tenue)*FPS)/FPS
    n=int(dur*SR); piste=np.zeros(n+SR,np.float32); t=.15; dec=[]
    for k,(ba,bb,_,_) in enumerate(morceaux):
        s=v[ba:bb].copy(); f=int(.006*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
        i=int(t*SR); piste[i:i+len(s)]+=s; dec.append(t-ba/SR); t+=len(s)/SR+pause*(poids[k] if k<len(poids) else 0)
    voix=piste[:n]
    sc=[]; groupes=[]
    for k,(_,_,ma,mb) in enumerate(morceaux):
        ws=[[m[0],m[1]+dec[k],m[2]+dec[k]] for m in mots[ma:mb]]; ws[-1][2]=min(ws[-1][2],dur)
        sc.append(dict(t0=0 if k==0 else ws[0][1]-.28,mots=ws))
        if k<nfin:
            for g in couper(fusion(ws)): groupes.append(dict(s=k,mots=g))
    for a,b in zip(sc,sc[1:]+[dict(t0=dur)]): a["t1"]=b["t0"]
    for i,g in enumerate(groupes): g["t0"]=g["mots"][0][1] if i else 0
    for i,g in enumerate(groupes):
        g["t1"]=groupes[i+1]["t0"] if i+1<len(groupes) and groupes[i+1]["s"]==g["s"] else sc[g["s"]]["t1"]
    # --- plans
    plans=[]; cl=A["clips"]
    for k,(_,sh) in enumerate(A["scenes"]):
        if not sh: continue
        a,b=sc[k]["t0"],sc[k]["t1"]; d=(b-a)/len(sh)
        for j,s in enumerate(sh):
            t0,t1=a+j*d,a+(j+1)*d; nom=f"p{len(plans):02d}"; nf=int(np.ceil((t1-t0)*FPS))+4; P=dict(s=k,j=j,t0=t0,t1=t1,nom=nom)
            if s[0].startswith("img:"):
                im=Image.open(ou(s[0][4:])).convert("RGB"); im.thumbnail((900,1900)); im.save(f"{D}/i/{nom}.jpg",quality=93); P.update(fixe=True,n=1,l=im.width,h=im.height)
            else:
                f=sorted(glob.glob(R+cl[s[0]][0])); assert len(f)==1,(slug,s,f); f=f[0]; deb=s[1]; vit=s[2] if len(s)>2 else 1; utile=cl[s[0]][1]
                assert deb<utile,(slug,s)
                besoin=(t1-t0)*vit
                if deb+besoin>utile:
                    nd=max(0,min(deb,utile-besoin)) if s[0] not in("O",) else deb
                    if deb-nd>1.0 and nd>=0: vit=max(.5,(utile-deb+1.0)/(t1-t0)) if (utile-deb+1.0)>0 else vit; nd=max(0,utile-(t1-t0)*vit)
                    print(f"  {slug} {nom} {s[0]}@{deb} -> {nd:.2f} vit {vit:.2f} (besoin {besoin:.1f}s, fin {utile})"); deb=nd
                lon=min((t1-t0)*vit+.2,utile-deb)
                src_h=sorted(glob.glob(R+cl[s[0]][2])) if len(cl[s[0]])>2 else []
                for suf,cad in (("",s[3] if len(s)>3 else A["cadre"]),("h",(s[4] if len(s)>4 else (None if len(s)>3 else A.get("cadreH"))))):
                    if suf and src_h:  # vraie image horizontale du jeu
                        run("ffmpeg","-y","-v","error","-ss",f"{deb:.3f}","-t",f"{lon:.3f}","-i",src_h[0],"-an","-vf",f"setpts=(PTS-STARTPTS)/{vit},fps={FPS},scale=1200:676:flags=lanczos","-q:v","3","-start_number","0",f"{D}/i/{nom}h_%04d.jpg")
                        P["hh"]=True; P["lh"],P["haut_h"]=1200,676; continue
                    if cad is None: continue
                    x,y,l,h=cad; larg=1100 if A.get("paysage") else 780; haut=int(round(larg*h/l/2)*2)
                    base="scale=1080:1920," if not (A.get("paysage") and s[0]=="G") else ""
                    run("ffmpeg","-y","-v","error","-ss",f"{deb:.3f}","-t",f"{lon:.3f}","-i",f,"-an","-vf",f"{base}crop={l}:{h}:{x}:{y},setpts=(PTS-STARTPTS)/{vit},fps={FPS},scale={larg}:{haut}:flags=lanczos","-q:v","3","-start_number","0",f"{D}/i/{nom}{suf}_%04d.jpg")
                    if suf: P["hh"]=True; P["lh"],P["haut_h"]=larg,haut
                    else: P.update(l=larg,h=haut)
                P["n"]=len(glob.glob(f"{D}/i/{nom}_*.jpg")); nh=len(glob.glob(f"{D}/i/{nom}h_*.jpg")); P["n"]=min(P["n"],nh) if nh else P["n"]; assert P["n"]>20,(slug,s)
            plans.append(P)
    # --- images
    im=Image.open(ou(A["icone"])).convert("RGBA")
    if im.width!=im.height: im=im.crop((0,(im.height-im.width)//2,im.width,(im.height+im.width)//2))
    im.save(D+"/icone.png")
    ext=os.path.splitext(A["police"])[1]; run("cp",ou(A["police"]),D+"/police"+ext)
    run("cp",ICI+"/logo-braindcode.png",D+"/logo.png")
    masc=[];
    for i,m in enumerate(A["mascotte"]):
        if m.startswith("3d:"):
            q=sorted(glob.glob(f"{W}/../renard/{m[3:]}/*.png")); dst=f"{D}/{m[3:]}"; run("rm","-rf",dst); run("cp","-r",os.path.dirname(q[0]),dst)
            im=Image.open(q[0]); run("cp",q[0],f"{D}/m{i}.png"); masc.append([f"m{i}.png",im.width,im.height,[m[3:],len(q)]]); continue
        if m.startswith("planche:"):  # planche animée d'origine : cases 360x520, jouées en aller-retour
            im=Image.open(R+m[8:]).convert("RGBA"); c=im.width//360; cs=[im.crop((360*(z%c),520*(z//c),360*(z%c)+360,520*(z//c)+520)) for z in range(c*(im.height//520))]
            cs=[z for z in cs if z.getbbox()]; bb=[z.getbbox() for z in cs]; bb=(min(b[0] for b in bb),min(b[1] for b in bb),max(b[2] for b in bb),max(b[3] for b in bb))
            cs=[z.crop(bb).resize(((bb[2]-bb[0])*3//2,(bb[3]-bb[1])*3//2),Image.LANCZOS) for z in cs]; ordre=[z for z in cs+cs[-2:0:-1] for _ in range(2)]; os.makedirs(f"{D}/s{i}",exist_ok=True)
            for z,im in enumerate(ordre): im.save(f"{D}/s{i}/{z:04d}.png")
            cs[0].save(f"{D}/m{i}.png"); masc.append([f"m{i}.png",cs[0].width,cs[0].height,[f"s{i}",len(ordre)]]); continue
        im=Image.open(ou(m)).convert("RGBA"); im=im.crop(im.getbbox()); im.thumbnail((620,760)); im.save(f"{D}/m{i}.png"); masc.append([f"m{i}.png",im.width,im.height])
    dec_=[]
    for i,m in enumerate(A["decor"]):
        im=Image.open(R+m).convert("RGBA"); im=im.crop(im.getbbox()); im.thumbnail((210,210)); im.save(f"{D}/d{i}.png"); dec_.append([f"d{i}.png",im.width,im.height])
    if A["fond"]!="uni":
        im=Image.open(R+A["fond"]).convert("RGB")
        for nom,(W2,H2) in (("fv",(1200,2100)),("fh",(2100,1200))):
            r=max(W2/im.width,H2/im.height); q=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
            x=(q.width-W2)//2; y=(q.height-H2)//2; q.crop((x,y,x+W2,y+H2)).filter(ImageFilter.GaussianBlur(9)).save(f"{D}/{nom}.jpg",quality=90)
    # --- son
    ev=[(s["t0"]-.12,"souffle") for s in sc[1:]]+[(sc[nfin]["t0"]+x,c) for x,c in ((.25,"n1"),(.4,"n2"),(.55,"n3"))]
    if pub:  # étiquettes : au début de la scène, ou sur le dernier mot quand on fête quelque chose
        for s,x in zip(sc,sc_def):
            u=[w for w in s["mots"] if w[0] not in "?!:;"]; s["fete"]=x[3]; s["et"]=x[2]; s["te"]=(u[-1][1] if x[3] else s["t0"]+.35)
            if x[2] or x[3]: ev+=[(s["te"],"n2"),(s["te"]+.09,"n3")]+([(s["te"]+.2,"n1"),(s["te"]+.3,"n3")] if x[3] else [])
    mu=A["musique"]
    if mu[0]=="~": m=musique_calculee(mu[1:],n)
    else:
        m=audio(mu.replace("@voix",VOIX) if mu[0]=="@" and mu[1]!="@" else ou(mu)); m=m/ (np.sqrt(np.mean(m**2))*6+1e-9)
        k=int(.25*SR)
        while len(m)<n+k:  # boucle avec fondu enchaîné
            f=np.linspace(0,1,k,dtype=np.float32); q=m.copy(); m=np.concatenate([m[:-k],m[-k:]*(1-f)+q[:k]*f,q[k:]])
        m=m[:n]
    r=np.sqrt(np.mean(m**2)); m=m/(r+1e-9)*.10
    # musique ~20 % : plus basse sous la voix, plus présente dans les respirations
    w=int(.18*SR); env=np.convolve(np.abs(voix),np.ones(w)/w,"same"); env=np.convolve(np.minimum(1,env/.03),np.ones(w)/w,"same")
    voix=voix/(np.sqrt(np.mean(voix[np.abs(voix)>.02]**2))+1e-9)*.16
    m=m*(.62-.40*env); g=np.ones(n,np.float32); a=int(1.2*SR); g[-a:]=np.linspace(1,0,a)**1.5; m[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))
    mix=voix+(m+synth(ev,n)*.55)*g; ecrire(D+"/brut.wav",mix*.7)
    j=subprocess.run(["ffmpeg","-hide_banner","-i",D+"/brut.wav","-af","alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
    j=json.loads(j[j.rindex("{"):])
    run("ffmpeg","-y","-v","error","-i",D+"/brut.wav","-af",f"alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}","-ar","48000",D+"/son.wav")
    data=dict(slug=slug,duree=dur,fps=FPS,scenes=[{c:s[c] for c in ("t0","t1","et","fete","te") if c in s} for s in sc],pub=pub,nfin=nfin,large=any("lh" in p and p["lh"]>p["haut_h"] for p in plans) and not A.get("paysage"),punch=fusion(sc[-1]["mots"]) if pub else None,groupes=groupes,plans=plans,mascottes=masc,decor=dec_,police="police"+ext,fond=A["fond"]!="uni",
        cles=A["cles"].split(),**{k:A[k] for k in ("nom","sous","prix","hook","adulte","bandeau","sombre","accent","vif","fondcol","paysage","detail","grand") if k in A})
    json.dump(data,open(D+"/data.json","w"),ensure_ascii=False)
    # --- sous-titres SRT : toute la voix, carte de fin comprise
    def h(t): ms=int(round(t*1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
    blocs=[]
    for k,s in enumerate(sc):
        ws=[]
        for w in s["mots"]:
            if w[0] in "?!:;" and ws: ws[-1][0]+="\u00a0"+w[0]; ws[-1][2]=w[2]
            else: ws.append(list(w))
        cur=[]
        for w in ws:
            cur.append(w)
            if w[0][-1] in ".!?:" and not w[0].endswith("..") or sum(len(x[0])+1 for x in cur)>42: blocs.append(cur); cur=[]
        if cur: blocs.append(cur)
    with open(D+"/sous-titres-fr.srt","w") as f:
        for i,b in enumerate(blocs):
            a=b[0][1]; z=min(b[-1][2]+.35,blocs[i+1][0][1]-.02 if i+1<len(blocs) else dur)
            f.write(f"{i+1}\n{h(a)} --> {h(z)}\n{' '.join(x[0] for x in b)}\n\n")
    print(f"{slug}: {len(plans)} plans, pause {pause:.2f}s, dernier mot {sc[-1]['mots'][-1][2]:.1f}s, {j['input_i']} LUFS brut")
if __name__=="__main__":
    for s in (sys.argv[2:] or APPS): prep(sys.argv[1],s)
