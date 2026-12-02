import sys
from PIL import Image, ImageOps, ImageFilter, ImageEnhance
import numpy as np
def red(im, contrast=1.35):
    g = ImageOps.grayscale(im.convert('RGB'))
    g = ImageEnhance.Contrast(g).enhance(contrast)
    a = np.asarray(g).astype(np.float32)/255.0
    # gradient: black-red -> pure red -> light red/pink highlights
    stops=[(0.0,(18,0,0)),(0.45,(150,0,0)),(0.75,(235,10,0)),(1.0,(255,150,140))]
    out=np.zeros(a.shape+(3,),np.float32)
    for (p0,c0),(p1,c1) in zip(stops,stops[1:]):
        m=(a>=p0)&(a<=p1); t=((a-p0)/(p1-p0))[m]
        for k in range(3): out[...,k][m]=c0[k]+(c1[k]-c0[k])*t
    rng=np.random.default_rng(1); out+=rng.normal(0,6,out.shape)
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
if __name__=='__main__':
    red(Image.open(sys.argv[1])).save(sys.argv[2], quality=92)
