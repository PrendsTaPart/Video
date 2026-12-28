#!/usr/bin/env python3
"""prep.py <travail> <slug>... : voix + musique + bruitages calculés -> son.wav, data.json, sous-titres .srt"""
import sys,os,json,importlib.util,re
import numpy as np
ICI=os.path.dirname(os.path.abspath(__file__)); M=ICI+"/../presentations-apps/moteur"; sys.path.insert(0,M)
import prep as P
SR=P.SR; BOUCLES="/home/user/riko-payant/assets/musique/boucles/"
MUS={"bouge":("accords-guitare","basse-2","batterie-1"),"ville":("accords-piano","basse-3","batterie-3"),"style":("accords-guitare","basse-1","batterie-2"),"chef":("melodie-accordeon","basse-1","batterie-1"),
     "equipe":("accords-piano","basse-2","batterie-2"),"monde":("accords-harpe","melodie-flute","basse-1"),"libre":("melodie-xylophone","basse-3","batterie-1")}
REMP=[(["trois","D"],"3D"),(["trois","D."],"3D."),(["trois","D,"],"3D,"),(["P","B","R."],"PBR."),(["Three","point","J","S."],"Three.js."),(["vingt-cinq","dollars,"],"25 dollars,")]
def remplace(m):
    out=[];i=0
    while i<len(m):
        for a,b in REMP:
            if [x[0] for x in m[i:i+len(a)]]==a: out.append([b,m[i][1],m[i+len(a)-1][2]]);i+=len(a);break
        else: out.append(m[i]);i+=1
    return out
def boum(L=.5):
    u=np.arange(int(L*SR))/SR; return np.sin(2*np.pi*(48*u+70*(1-np.exp(-u*28))/28))*np.exp(-u*9)
def clic(f=1800,L=.03):
    u=np.arange(int(L*SR))/SR; return np.sin(2*np.pi*f*u)*np.exp(-u*160)
def bip(f=440,L=.09):
    u=np.arange(int(L*SR))/SR; return np.sign(np.sin(2*np.pi*f*u))*np.minimum(1,(L-u)*90)*.5
def pouf(L=.22):
    u=np.arange(int(L*SR))/SR; return np.sin(2*np.pi*(300*u+900*u*u))*np.exp(-u*16)
def souffle(L=.4,c=10.4):
    n=int(L*SR); r=np.random.default_rng(3); f=np.fft.rfft(r.standard_normal(n)); fr=np.fft.rfftfreq(n,1/SR); x=np.fft.irfft(f*np.exp(-((np.log2(np.maximum(fr,1))-c)/.8)**2),n); return x/np.abs(x).max()*np.sin(np.pi*np.linspace(0,1,n))**2
def cloche(f,L=.9):
    u=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u)*np.exp(-u*5))*np.exp(-u*5)
def moy(x,w):
    w=max(1,int(w*SR)); c=np.cumsum(np.pad(x,(w//2+1,w-w//2-1),mode="edge")); return np.concatenate([[c[w-1]],c[w:]-c[:-w]])[:len(x)]/w
def prep(W,s):
    T=json.load(open(f"{ICI}/voix/{s}.json")); mots=remplace(T["mots"]); v=P.audio(f"{ICI}/voix/{s}.mp3"); D=f"{W}/{s}"; os.makedirs(D,exist_ok=True)
    DEC=.12; mots=[[a,b+DEC,c+DEC] for a,b,c in mots]; fv=max(c for a,b,c in mots if a not in "?!:;"); fv=max(fv,DEC+len(v)/SR-.25); dur=round((fv+3.3)*30)/30; n=int(dur*SR)
    vo=np.zeros(n+SR); i=int(DEC*SR); vo[i:i+len(v)]=v[:n-i]; act=np.sqrt(np.mean(v[np.abs(v)>.02]**2)); vo=vo[:n]*(.16/act)
    net=lambda x:re.sub(r"[.,!?:…]","",x.lower()).strip(); tx=[net(m[0]) for m in mots]
    def at(p,k=0):
        q=[net(x) for x in p.split()]
        for i in range(len(tx)):
            if tx[i:i+len(q)]==q:
                if k==0: return mots[i][1]
                k-=1
        raise SystemExit(f"{s} : « {p} » introuvable")
    fx=np.zeros(n+4*SR)
    def pose(t,x,g):
        i=int(max(0,t)*SR)
        if i<n: fx[i:i+len(x)]+=x*g
    C=json.load(open(f"{ICI}/etapes.json"))[s]
    for e in C["etapes"]: pose(at(e)-.22,souffle(),.16); pose(at(e),clic(1200,.05),.12)
    for p in C.get("pop",[]): pose(at(*p) if isinstance(p,list) else at(p),pouf(),.13)
    c=at("Commente")
    for k in range(C["lettres"]): pose(c+.3+.45*k/C["lettres"],clic(1500+90*(k%3)),.12)
    pose(c+.95,pouf(),.16); pose(c+1.15,cloche(1319,.5),.09)
    # fin : le logo tombe, puis G A M E
    f=fv+.12; pose(f-.05,souffle(.45,9.8),.22); pose(f+.36,boum(),.42)
    for k,h in enumerate((523,659,784,1047)): pose(f+.72+k*.13,cloche(h),.15); pose(f+.72+k*.13,boum(.2),.12)
    pose(f+1.6,souffle(.6,12),.05)
    if s=="bouge":
        P0=1.2; t0=at("Quatre,"); t1=at("Même lapin")
        for k in range(200):
            a=k*P0/2
            if a>dur: break
            if a<at("Dirige plutôt"): pose(a,bip(330 if k%2 else 262),.035)
        for k in range(60):
            a=k*P0
            if at("Un, le mouvement")<=a<t1 or at("Mais là")<=a<c: g=1 if a>=t0 else .45; pose(a+.70*P0,boum(.35),.34*g); pose(a+.14*P0,souffle(.3,10),.1*g)
    # musique : boucles d'origine, baissées sous la voix
    B=[P.audio(BOUCLES+x+".ogg") for x in MUS[s]]; L=min(len(b) for b in B); m=sum(np.tile(b[:L]/max(1e-6,np.abs(b[:L]).max()),n//L+2)[:n]*g for b,g in zip(B,(.8,.7,.6))); m=m/np.abs(m).max()
    e=moy(np.abs(vo),.25); g=moy(np.where(e>.012,.10,.24),.3)
    if s=="bouge": a,b=int((at("puis le silence")+.25)*SR),int(at("Même lapin")*SR); g[a:b]*=.12
    g[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR)); y=vo+fx[:n]+m*g; pk=np.abs(y).max(); y=y*min(1,.93/pk) if pk>.93 else y
    P.ecrire(D+"/son.wav",y.astype(np.float32)); G=P.couper(P.fusion([list(x) for x in mots]))
    json.dump(dict(slug=s,duree=dur,finVoix=fv,mots=mots,groupes=G),open(D+"/data.json","w"),ensure_ascii=False)
    h=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
    open(D+"/sous-titres-fr.srt","w").write("\n".join(f"{i+1}\n{h(g[0][1])} --> {h(max(g[-1][2],g[0][1]+.4) if i+1==len(G) else min(max(g[-1][2],g[0][1]+.4),G[i+1][0][1]))}\n{' '.join(w[0] for w in g)}\n" for i,g in enumerate(G))); print(s,dur)
if __name__=="__main__":
    for s in sys.argv[2:]: prep(sys.argv[1],s)
