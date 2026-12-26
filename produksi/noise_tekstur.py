# Tekstur prosedural (fBm value-noise) untuk Balap Kota: pasir, karat, aspal retak, kabut debu.
# Versi game: Babylon.js NoiseProceduralTexture / shader dengan rumus yang sama.
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
D=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(D,'font')
def vnoise(n, cell, seed):
    r=np.random.default_rng(seed); g=r.random((n//cell+2, n//cell+2))
    y,x=np.mgrid[0:n,0:n]/cell; xi,yi=x.astype(int),y.astype(int); xf,yf=x-xi,y-yi
    u,v=xf*xf*(3-2*xf),yf*yf*(3-2*yf)
    a,b,c,d=g[yi,xi],g[yi,xi+1],g[yi+1,xi],g[yi+1,xi+1]
    return a*(1-u)*(1-v)+b*u*(1-v)+c*(1-u)*v+d*u*v
def fbm(n, base, oct, seed):
    t=np.zeros((n,n)); amp=1; s=0
    for o in range(oct): t+=vnoise(n,max(1,base>>o),seed+o)*amp; s+=amp; amp*=.5
    return t/s
def warna(t, stops):
    t=np.clip(t,0,1); out=np.zeros(t.shape+(3,))
    for i in range(len(stops)-1):
        p0,c0=stops[i]; p1,c1=stops[i+1]; m=(t>=p0)&(t<=p1); k=((t-p0)/(p1-p0))[m][:,None]
        out[m]=np.array(c0)*(1-k)+np.array(c1)*k
    return Image.fromarray(out.astype('uint8'))
N=420
pasir=warna(fbm(N,64,5,1)*.7+fbm(N,6,2,2)*.3,[(0,(170,100,50)),(.5,(220,160,92)),(1,(245,205,140))])
k=fbm(N,48,5,3); spot=fbm(N,20,3,4)
karat=warna(np.where(spot>.55,k*.5,k*.4+.5),[(0,(90,36,16)),(.35,(170,70,28)),(.55,(120,110,104)),(1,(170,165,158))])
a=fbm(N,4,2,5)*.5+.25; crack=np.abs(fbm(N,40,4,6)-.5)<.012
asp=np.where(crack,0.05,a); aspal=warna(asp,[(0,(20,16,14)),(.3,(60,56,54)),(1,(110,104,100))])
f=fbm(N,96,5,7); kabut=warna(f,[(0,(120,60,30)),(.5,(205,130,70)),(1,(250,215,170))])
o=Image.new('RGB',(4*(N+30)+30,N+150),(28,20,16)); d=ImageDraw.Draw(o)
d.text((30,45),'PROSEDURAL NOISE - tekstur dibuat kode, tanpa file gambar besar',font=ImageFont.truetype(os.path.join(FD,'BlackOpsOne.ttf'),30),fill=(232,168,92),anchor='lm')
cf=ImageFont.truetype(os.path.join(FD,'BebasNeue.ttf'),34)
for i,(im,c) in enumerate([(pasir,'PASIR JALAN & GURUN'),(karat,'KARAT MOBIL & BANGUNAN'),(aspal,'ASPAL RETAK'),(kabut,'KABUT DEBU (BERGERAK)')]):
    x=30+i*(N+30); o.paste(im,(x,90)); d.text((x+N/2,90+N+30),c,font=cf,fill=(250,236,210),anchor='mm')
p=os.path.join(D,'..','desain','noise_prosedural.png'); o.save(p); print(os.path.abspath(p))
