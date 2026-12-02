import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0]); from duotone import red
F=sys.argv[0].rsplit('/',2)[0]+'/fonts/Montserrat-'
def font(w,s): return ImageFont.truetype(F+f'{w}.ttf', s)
def cover(im,W,H,fy=0.5):
    r=max(W/im.width,H/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-W)//2; y=int((im.height-H)*fy); return im.crop((x,y,x+W,y+H))
def shade(im, top=0.55, bottom=0.6):
    W,H=im.size; a=np.zeros((H,),np.float32); y=np.linspace(0,1,H)
    a=np.maximum(top*np.clip(1-y/0.45,0,1), bottom*np.clip((y-0.6)/0.4,0,1))
    m=Image.fromarray((a[:,None].repeat(W,1)*255).astype(np.uint8)); blk=Image.new('RGB',im.size,(10,0,0))
    return Image.composite(blk,im,m)
def spaced(d,xy,text,f,sp,fill='white',anchor='center'):
    # draw text with letter spacing sp (px), centered at x
    ws=[d.textlength(c,font=f) for c in text]; tw=sum(ws)+sp*(len(text)-1)
    x,y=xy; x0 = x-tw/2 if anchor=='center' else x
    for c,w in zip(text,ws): d.text((x0,y),c,font=f,fill=fill); x0+=w+sp
    return tw
def text_w(d,text,f,sp): return sum(d.textlength(c,font=f) for c in text)+sp*(len(text)-1)
def fit(d,text,w,s,maxw,sp_ratio):
    while True:
        f=font(w,s); sp=s*sp_ratio
        if text_w(d,text,f,sp)<=maxw or s<10: return f,sp,s
        s-=2
def clock(d,cx,cy,r,col='white',wd=3):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=col,width=wd)
    d.line((cx,cy,cx,cy-r*0.6),fill=col,width=wd); d.line((cx,cy,cx+r*0.45,cy+r*0.3),fill=col,width=wd)
def block(d,W,cx,y,scale,maxw):
    # title
    f,sp,s=fit(d,'LĀ NOCHE',500,int(150*scale),maxw,0.02)
    spaced(d,(cx,y),'LĀ NOCHE',f,sp); y+=int(s*1.12)
    # date with lines
    f2=font(500,int(62*scale)); sp2=int(4*scale); tw=text_w(d,'04.12.2026',f2,sp2)
    spaced(d,(cx,y),'04.12.2026',f2,sp2)
    ly=y+int(62*scale*0.62); L=int(110*scale); g=int(36*scale)
    d.line((cx-tw/2-g-L,ly,cx-tw/2-g,ly),fill='white',width=max(2,int(3*scale)))
    d.line((cx+tw/2+g,ly,cx+tw/2+g+L,ly),fill='white',width=max(2,int(3*scale)))
    y+=int(62*scale*1.6)
    f3,sp3,s3=fit(d,'LATINO VIBES – REGGAETON – BRAZILIAN',500,int(34*scale),maxw,0.04)
    spaced(d,(cx,y),'LATINO VIBES – REGGAETON – BRAZILIAN',f3,sp3); y+=int(s3*1.9)
    # pill
    f4=font(600,int(46*scale)); t='22:00 – 02:00'; tw4=text_w(d,t,f4,int(2*scale))
    ph=int(80*scale); pw=int(tw4+ph*1.6+40*scale); x0=cx-pw/2
    d.rounded_rectangle((x0,y,x0+pw,y+ph),radius=ph*0.28,outline=(255,90,80),width=max(2,int(4*scale)),fill=(120,0,0))
    r=int(ph*0.24); clock(d,x0+ph*0.62,y+ph/2,r,wd=max(2,int(4*scale)))
    spaced(d,(x0+ph*1.05+tw4/2+10*scale,y+ph/2-int(46*scale*0.62)),t,f4,int(2*scale))
    return y+ph
def footer(d,cx,yb,scale,maxw,resa=True):
    f,sp,s=fit(d,'VILLA BEACH',600,int(64*scale),maxw,0.08)
    f2,sp2,s2=fit(d,'23 RUE DES PYRÉNÉES, 91090 LISSES',500,int(30*scale),maxw,0.1)
    f3,sp3,s3=fit(d,'RÉSERVATIONS 01 84 60 20 46',600,int(30*scale),maxw,0.08)
    y=yb-(s2*1.0)-(s3*1.9 if resa else 0)
    if resa: spaced(d,(cx,yb-s3*1.15),'RÉSERVATIONS 01 84 60 20 46',f3,sp3,fill=(255,200,195))
    spaced(d,(cx,y),'23 RUE DES PYRÉNÉES, 91090 LISSES',f2,sp2)
    spaced(d,(cx,y-s*1.25),'VILLA BEACH',f,sp)
def make(src,out,W,H,layout='vertical',fy=0.35,scale=1.0):
    im=cover(red(Image.open(src)),W,H,fy)
    if layout=='horizontal':
        # darken left half
        a=np.clip(1.15-np.linspace(0,1,W)*1.6,0,0.85); m=Image.fromarray((np.tile(a,(H,1))*255).astype(np.uint8))
        im=Image.composite(Image.new('RGB',(W,H),(10,0,0)),im,m)
        d=ImageDraw.Draw(im); cx=int(W*0.29); mw=W*0.5
        top=int(H*0.5-(scale*440)/2)-int(60*scale)
        block(d,W,cx,top,scale,mw)
        footer(d,cx,H-int(70*scale),scale,mw)
    else:
        im=shade(im); d=ImageDraw.Draw(im); cx=W//2
        block(d,W,cx,int(H*{'s':0.16,'p':0.10,'c':0.07}[layout]),scale,W-120)
        footer(d,cx,H-int(60*scale),scale,W-120)
    im.save(out,quality=92) if out.endswith('.jpg') else im.save(out)
if __name__=='__main__':
    B=sys.argv[1]; O=sys.argv[2]
    make(B+'/p03-danseuse-sequins.jpg',O+'/la-noche-story.png',1080,1920,'s',fy=0.55,scale=1.0)
    make(B+'/p05-couple-bachata.jpg',O+'/la-noche-post.png',1080,1350,'p',fy=0.6,scale=0.9)
    make(B+'/p02-dj-femme.jpg',O+'/la-noche-carre.png',1080,1080,'c',fy=0.55,scale=0.78)
    make(B+'/s05-jets-co2.jpg',O+'/la-noche-banniere.png',1920,1080,'horizontal',fy=0.6,scale=1.0)
    make(B+'/s01-foule-mains-levees.jpg',O+'/la-noche-email-header.png',1200,600,'horizontal',fy=0.55,scale=0.6)
