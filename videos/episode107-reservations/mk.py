import sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='/tmp/claude-0/s/296347716082/scratchpad/ep107/'
CAP='/home/user/app-flutter-foodeatup-r-servation-/captures/'
MAS='/home/user/stockvisionai/public/images/mascottes/'
F='/usr/share/fonts/opentype/inter/'
W,H,FPS=1080,1920,30
def f(s,b='Bold'): return ImageFont.truetype(F+f'Inter-{b}.otf',s)
OR=(255,165,0); BL=(0,102,255); BLANC=(255,255,255); GRIS=(166,180,200); CARTE=(24,36,54); BORD=(52,72,100)
mots=[]
for l in open(D+'mots.txt',encoding='utf-8'):
    p=l.rsplit(' ',2); mots.append((p[0],float(p[1]),float(p[2])))
FIN=mots[-1][2]+1.4; N=int(FIN*FPS)
# fond
fond=Image.new('RGB',(W,H)); dd=ImageDraw.Draw(fond)
for y in range(H):
    t=1-abs(y-H*0.55)/(H*0.55); c=tuple(int(a+(b-a)*max(0,t)) for a,b in zip((13,23,33),(22,38,64)))
    dd.line([(0,y),(W,y)],fill=c)
def ouvrir(p,h=None,w=None):
    im=Image.open(p).convert('RGBA')
    if h: im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
    if w: im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    return im
chef=ouvrir(MAS+'foodeatup.webp',h=200); chefresa=ouvrir(MAS+'reservations.webp',h=260); chefsalle=ouvrir(MAS+'plan-salle.webp',h=200)
icone=ouvrir('/home/user/stockvisionai/public/images/store/icones/foodeatup-reservations.png',h=200)
def tel(nom):
    s=ouvrir(CAP+nom+'.png',h=1060); w,h=s.size; pad=16
    t=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0)); d=ImageDraw.Draw(t)
    d.rounded_rectangle([0,0,w+2*pad-1,h+2*pad-1],60,fill=(10,14,22,255),outline=(70,90,120,255),width=3)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w-1,h-1],46,fill=255)
    t.paste(s,(pad,pad),m); return t
def pill(txt,fill,col,font,padx=34,pady=16):
    b=font.getbbox(txt); w=b[2]-b[0]+2*padx; h=b[3]+2*pady-6
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,w-1,h-1],h//2,fill=fill); d.text((padx,pady-4),txt,font=font,fill=col); return im
def centre(d,y,txt,font,col):
    b=d.textbbox((0,0),txt,font=font); d.text(((W-b[2])//2,y),txt,font=font,fill=col)
# scènes : liste d'éléments (image, x, y, délai d'apparition relatif)
def sc_titre():
    L=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(L)
    p=pill('ÉPISODE 107 · MON JOURNAL',BL,BLANC,f(40,'ExtraBold'))
    els=[(p,(W-p.width)//2,330,0)]
    els.append((icone,(W-200)//2,520,0.25))
    t=Image.new('RGBA',(W,420)); dt=ImageDraw.Draw(t)
    centre(dt,0,'FoodEatUp',f(96,'ExtraBold'),BLANC); centre(dt,110,'Réservations',f(96,'ExtraBold'),OR); centre(dt,250,'ma nouvelle application',f(44,'Medium'),GRIS)
    els.append((t,0,800,0.5)); return els
def sc_texte(l1,l2,mas):
    t=Image.new('RGBA',(W,300)); dt=ImageDraw.Draw(t)
    centre(dt,0,l1,f(78,'ExtraBold'),BLANC); centre(dt,100,l2,f(78,'ExtraBold'),OR)
    return [(mas,(W-mas.width)//2,430,0),(t,0,820,0.2)]
def sc_tel(nom,badges):
    ph=tel(nom); x=(W-ph.width)//2; els=[(ph,x,200,0)]
    ps=[pill(txt,coul,(15,20,30) if coul==OR else BLANC,f(46,'ExtraBold'),30,16) for txt,coul,_,_ in badges]
    tot=sum(p.width for p in ps)+24*(len(ps)-1); bx=(W-tot)//2
    for i,p in enumerate(ps):
        els.append((p,bx,1340,0.35+0.35*i)); bx+=p.width+24
    els.append((chef,W-220,1110,0.3)); return els
def sc_etapes():
    p=pill("COMMENT JE L'AI CONSTRUITE",BL,BLANC,f(44,'ExtraBold'))
    els=[(p,(W-p.width)//2,240,0)]
    items=[('Les écrans','dessinés dans Figma',0),('Claude code',"l'application",3.3),('Branchée','sur FoodEatUp',5.0),('Chaque écran','testé ✓',7.0)]
    for i,(a,b,dl) in enumerate(items):
        c=Image.new('RGBA',(860,190)); d=ImageDraw.Draw(c)
        d.rounded_rectangle([0,0,859,189],44,fill=CARTE,outline=BORD,width=3)
        d.ellipse([40,45,140,145],fill=OR); bb=d.textbbox((0,0),str(i+1),font=f(50,'ExtraBold'))
        d.text((90-bb[2]//2,62),str(i+1),font=f(50,'ExtraBold'),fill=(15,20,30))
        d.text((180,38),a,font=f(58,'ExtraBold'),fill=BLANC); d.text((180,108),b,font=f(42,'Medium'),fill=GRIS)
        els.append((c,110,430+i*230,dl))
    els.append((chef,W-240,1300,0.5)); return els
def sc_store():
    els=[(icone,(W-200)//2,360,0)]
    t=Image.new('RGBA',(W,200)); dt=ImageDraw.Draw(t); centre(dt,0,'Déjà sur le',f(64,'Bold'),BLANC); centre(dt,85,'Store FoodEatUp',f(78,'ExtraBold'),OR)
    els.append((t,0,620,0.2))
    p=pill('Bientôt sur Google Play',CARTE,BLANC,f(50,'Bold'),40,22); els.append((p,(W-p.width)//2,930,1.8))
    els.append((chef,(W-chef.width)//2,1130,0.4)); return els
def sc_fin():
    t=Image.new('RGBA',(W,640)); dt=ImageDraw.Draw(t)
    centre(dt,0,'Les réservations de',f(66,'ExtraBold'),BLANC); centre(dt,84,'votre restaurant ?',f(66,'ExtraBold'),BLANC)
    centre(dt,220,'Tapez',f(52,'Medium'),GRIS)
    p=pill('RÉSERVATION',OR,(15,20,30),f(76,'ExtraBold'),40,20); t.alpha_composite(p,((W-p.width)//2,310))
    centre(dt,470,'en commentaire',f(52,'Medium'),GRIS)
    return [(chefresa,(W-chefresa.width)//2,260,0),(t,0,600,0.25)]
SC=[(0,sc_titre()),
    (5.95,sc_texte('Le carnet','qui déborde…',chefresa)),
    (12.0,sc_tel('02-service',[('Tout au même endroit',OR,60,300)])),
    (15.05,sc_tel('03-nouvelle-reservation',[('Nouvelle réservation !',OR,-40,420)])),
    (18.1,sc_tel('06-salle',[('Plan de salle',BL,60,330)])),
    (20.0,sc_tel('07-attente',[("Liste d'attente",BL,-40,380)])),
    (21.45,sc_tel('08-lien',[('Copier-coller',OR,60,360),('Partout',BL,-60,560)])),
    (25.0,sc_etapes()),
    (37.38,sc_store()),
    (40.74,sc_fin())]
# sous-titres : groupes de ~3 mots
groupes=[];g=[]
for m in mots:
    g.append(m)
    if len(g)>=3 or m[0][-1] in '.!?,…' and len(g)>=2: groupes.append(g); g=[]
if g: groupes.append(g)
CLES={'Réservations','FoodEatUp','Claude','Claude.','Figma,','RÉSERVATION','copier-coller.','salle,',"d'attente,",'Play.','déborde…','gâchée.'}
def sous(gr):
    ft=f(64,'ExtraBold'); esp=ft.getlength(' ')
    ws=[ft.getlength(m[0]) for m in gr]; tw=sum(ws)+esp*(len(gr)-1)
    im=Image.new('RGBA',(int(tw)+80,120)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,im.width-1,119],30,fill=(8,12,20,240)); x=40
    for (txt,_,_),w in zip(gr,ws):
        col=OR if (txt in CLES or txt in '!?:«»') else BLANC
        d.text((x,14),txt,font=ft,fill=col); x+=w+esp
    return im
SUB=[(gr[0][1],sous(gr)) for gr in groupes]
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',D+'voix.mp3',
  '-c:v','libx264','-preset','medium','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-af','apad','-t',f'{FIN:.2f}','-movflags','+faststart',D+'episode107.mp4'],stdin=subprocess.PIPE)
fc=f(44,'Bold')
for i in range(N):
    t=i/FPS; fr=fond.copy().convert('RGBA')
    k=max(j for j,(d0,_) in enumerate(SC) if d0<=t); d0,els=SC[k]
    for im,x,y,dl in els:
        a=ease((t-d0-dl)/0.4)
        if a<=0: continue
        lay=im if a>=1 else im.copy()
        if a<1: lay.putalpha(lay.getchannel('A').point(lambda v:int(v*a)))
        fr.alpha_composite(lay,(int(x),int(y+(1-a)*60)))
    dr=ImageDraw.Draw(fr); rest=max(0,math.ceil(FIN-t)); s=f'{rest}s'
    dr.text((W-80-fc.getlength(s),70),s,font=fc,fill=GRIS)
    cur=[s for s in SUB if s[0]<=t]
    if cur and t<mots[-1][2]+0.3:
        im=cur[-1][1]; fr.alpha_composite(im,((W-im.width)//2,1620))
    pr.stdin.write(fr.convert('RGB').tobytes())
    if i==int(2.5*FPS): fr.convert('RGB').save(D+'miniature.jpg',quality=88)
pr.stdin.close(); pr.wait()
# srt
def ts(x): ms=int(round(x*1000)); return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
grp=[];g=[]
for m in mots:
    g.append(m)
    if len(g)>=6: grp.append(g); g=[]
if g: grp.append(g)
with open(D+'episode107.srt','w',encoding='utf-8') as o:
    for n,g in enumerate(grp,1): o.write(f"{n}\n{ts(g[0][1])} --> {ts(g[-1][2])}\n{' '.join(m[0] for m in g)}\n\n")
print('ok',N)
