import sys
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0])
from compose import *
B,O,W,H=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
sc=min(W,H)/1080
def base(src,fy=0.45,dark=0.35):
    im=cover(red(Image.open(B+'/'+src)),W,H,fy)
    return Image.blend(im,Image.new('RGB',(W,H),(10,0,0)),dark)
def center_lines(im,lines):
    d=ImageDraw.Draw(im); tot=sum(s*1.25 for _,s,_,_ in lines); y=H/2-tot/2
    for t,s,w,spr in lines:
        f,sp,s2=fit(d,t,w,int(s*sc),W-140*sc,spr); spaced(d,(W/2,y),t,f,sp); y+=s2*1.25
    return im
# 1 vendredi
center_lines(base('p03-danseuse-sequins.jpg',0.3),[('VENDREDI',120,600,0.06),('04.12.2026',80,500,0.06)]).save(O+'/sc1.png')
# 2 s'enflamme
center_lines(base('s01-foule-mains-levees.jpg',0.5),[('LA VILLA BEACH',80,600,0.06),("S'ENFLAMME",110,600,0.06)]).save(O+'/sc2.png')
# 3 title block
im=base('p05-couple-bachata.jpg',0.6,0.3); d=ImageDraw.Draw(im); block(d,W,W/2,H/2-int(260*sc),sc*1.05,W-120*sc); im.save(O+'/sc3.png')
# 4 hours pill big
im=base('p11-percussionniste.jpg',0.5,0.4); d=ImageDraw.Draw(im)
f4=font(600,int(88*sc)); t='22:00 – 02:00'; tw=text_w(d,t,f4,4*sc); ph=int(160*sc); pw=int(tw+ph*1.5+60*sc); x0=W/2-pw/2; y=H/2-ph/2
d.rounded_rectangle((x0,y,x0+pw,y+ph),radius=ph*0.28,outline=(255,90,80),width=int(7*sc),fill=(120,0,0))
clock(d,x0+ph*0.62,y+ph/2,int(ph*0.24),wd=int(8*sc)); spaced(d,(x0+ph*1.1+tw/2+20*sc,y+ph/2-88*sc*0.62),t,f4,4*sc)
f,sp,s=fit(d,'TOUTE LA NUIT',500,int(56*sc),W-140*sc,0.12); spaced(d,(W/2,y+ph+50*sc),'TOUTE LA NUIT',f,sp)
im.save(O+'/sc4.png')
# 5 venue
center_lines(base('s05-jets-co2.jpg',0.55),[('VILLA BEACH',120,600,0.08),('LISSES',70,500,0.3)]).save(O+'/sc5.png')
