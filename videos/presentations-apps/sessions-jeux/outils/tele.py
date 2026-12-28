import re,sys,subprocess,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
P={"course-des-quais":"b2b2ec27-e221-430a-8bb9-77557d1a371c","cerveau-en-fete":"5d6b6479-466d-4e5b-98f4-bfeb48841a86","etincelle-quotidienne":"3a5d4b81-6e1b-4973-8f92-01d01e9e4219","croix-des-nombres":"e1136bf4-b922-4f53-9751-6a802f234484","fleches-des-etoiles":"caca9132-d29e-42e7-9f95-91a0d401e71a","tri-des-saisons":"c6de7297-93b0-46a8-8c99-98d626a88b56"}
T=open("/root/.claude/projects/-home-user-Video/6d0cd65d-da94-58e2-8a39-969e6d156841.jsonl",errors="ignore").read()
for s in sys.argv[1:]:
    u={}
    for m in re.finditer(r'https://lovable-assets\.[^"\\ ]+/'+P[s]+r'/([\w-]+\.png)\?[^"\\ ]+',T): u[m[1]]=m[0]
    d=f"/home/user/{s}/sources/lovable/images";os.makedirs(d,exist_ok=True)
    def f(k): return subprocess.run(["curl","-sf","-m","50","-o",f"{d}/{k}",u[k]]).returncode
    with ThreadPoolExecutor(6) as e: print(s,len(u),list(e.map(f,u)))
    fs=sorted(os.listdir(d))
    for x in fs:
        i=Image.open(f"{d}/{x}");i.load();a=i.getchannel("A").getextrema() if i.mode=="RGBA" else None;print(x,i.size,i.mode,a)
    W=Image.new("RGB",(1800,1120),(150,150,150))
    X=0;xs=[x for x in fs if x[:2] in("ic","ma")]
    for n,x in enumerate(xs):
        i=Image.open(f"{d}/{x}").convert("RGBA").resize((440,440));W.paste(i,(n%4*450,n//4*450) if n<4 else ((n-4)*450,450),i)
    for n,x in enumerate(x for x in fs if x[0]=="d"):
        W.paste(Image.open(f"{d}/{x}").convert("RGB").resize((124,220)),(n*135,898))
    if "presentation.png" in fs: W.paste(Image.open(d+"/presentation.png").convert("RGB").resize((390,220)),(560,898))
    for n,x in enumerate(x for x in fs if x[:2]=="ic"):
        W.paste(Image.open(f"{d}/{x}").convert("RGB").resize((96,96)),(980+n*110,898));W.paste(Image.open(f"{d}/{x}").convert("RGB").resize((48,48)),(980+n*110,1010))
    W.save(f"/tmp/claude-0/s/330947852493/scratchpad/dl/{s}.jpg",quality=88)
