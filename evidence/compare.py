"""Compare two pairs of published photographs. No images are stored or issued.
Python 3.9+, numpy, Pillow and curl (online only). Run with --online for public source views, or
supply a directory containing the four views named below (same pixel sizes).
"""
import argparse, sys, io, csv
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageOps

BASE = 'https://iiif.duchamparchives.org/iiif/2/WLA_B061_F0'
# identifier, URL, expected width/height, manually read picture bounds (L,T,R,B)
FILES = [
 ('F059',BASE+'59_001_001/full/710,/0/default.jpg',(710,898),(16,18,693,878)),
 ('Yokohama','https://inventory.yokohama.art.museum/art_images/76/75576m.jpg',(143,180),(0,0,143,180)),
 ('F056',BASE+'56_001_001/full/630,/0/default.jpg',(630,651),(112,95,526,510)),
 ('APPH14266','https://cep.museepicassoparis.fr/sites/default/files/styles/image_liste_visionneuse_desktop/public/medias/image/import/navigart/6B27108.JPG?itok=BJKBwUmc',(585,600),(35,39,550,563))]
def read(entry,local):
    key,url,size,rect=entry
    if local:
        raw=(local/(key+'.jpg')).read_bytes()
    else:
        import subprocess
        raw=subprocess.check_output(['curl','-fsSL','--max-time','40',url])
    im=Image.open(io.BytesIO(raw))
    if im.size!=size: raise ValueError(f'{key} expected {size} got {im.size}. Check source and photo bounds.')
    return im.convert('L').crop(rect)

def signals(im,size):
    x=im.resize(size,Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    a=np.asarray(x,dtype=float)
    return a, np.stack(np.gradient(a),axis=-1)
def measure(a,b,size):
    w,h=size
    y,x=np.mgrid[:h,:w]
    mask=(x>=4)&(x<w-4)&(y>=4)&(y<h-4)&(abs(x-(w-1)/2)>3)
    (g1,d1),(g2,d2)=signals(a,size),signals(b,size)
    g=np.corrcoef(g1[mask],g2[mask])[0,1]
    def cos(m):
        u,v=d1[m],d2[m]
        return np.sum(u*v)/(np.linalg.norm(u)*np.linalg.norm(v))
    return g,cos(mask),[cos(mask&(x*4//w==i)&(y*4//h==j)) for j in range(4) for i in range(4)]
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    inp=ap.add_mutually_exclusive_group(required=True)
    inp.add_argument('--online',action='store_true',help='read four public views in memory for research')
    inp.add_argument('--local',type=Path,help='folder with F059.jpg, Yokohama.jpg, F056.jpg and APPH14266.jpg')
    args=ap.parse_args()
    ims=[read(f,args.local) for f in FILES]
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['comparison','orientation','gray_r','gradient_cosine']+[f'grid_{j+1}_{i+1}' for j in range(4) for i in range(4)])
    for i,size in [(0,(143,180)),(2,(160,160))]:
        a,b=ims[i:i+2]
        for label,b2 in [('original',b),('mirror',ImageOps.mirror(b)),('rot180',ImageOps.flip(ImageOps.mirror(b)))]:
            g,e,grid=measure(a,b2,size)
            out.writerow([FILES[i][0]+' vs '+FILES[i+1][0],label]+[f'{v:.4f}' for v in [g,e]+grid])
if __name__=='__main__': main()
