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
# tinggi permukaan (height) per material -> normal map & roughness map (format PBR Babylon.js)
H_pasir=fbm(N,64,5,1)*.7+fbm(N,6,2,2)*.3
H_karat=np.where(spot>.55,k*.3,k*.3+.6)
H_aspal=np.where(crack,0.0,a*.6+.4)
H_kabut=f
def normal(h,kuat):
    gy,gx=np.gradient(h*kuat); n=np.dstack((-gx,-gy,np.ones_like(h))); n/=np.linalg.norm(n,axis=2,keepdims=True)
    return Image.fromarray(((n*.5+.5)*255).astype('uint8'))
def rough(r): return Image.fromarray((np.clip(r,0,1)*255).astype('uint8')).convert('RGB')
from PIL import ImageFilter
def ao_arr(h,kuat):
    b=np.asarray(Image.fromarray((h*255).astype('uint8')).filter(ImageFilter.GaussianBlur(6))).astype(float)/255
    return np.clip(1-(b-h)*kuat*.6,0.25,1)
def ao(h,kuat): return Image.fromarray((ao_arr(h,kuat)*255).astype('uint8')).convert('RGB')
def lit(alb,h,kuat,r):
    gy,gx=np.gradient(h*kuat); n=np.dstack((-gx,-gy,np.ones_like(h))); n/=np.linalg.norm(n,axis=2,keepdims=True)
    L=np.array([-.5,-.6,.62]); L/=np.linalg.norm(L); dif=np.clip((n*L).sum(2),0,1)
    Hh=L+np.array([0,0,1]); Hh/=np.linalg.norm(Hh); spec=np.clip((n*Hh).sum(2),0,1)**(4+60*(1-r))*(1-r)*1.2
    c=np.asarray(alb).astype(float)*(.25+.85*dif[...,None])*ao_arr(h,kuat)[...,None]+255*spec[...,None]
    return Image.fromarray(np.clip(c,0,255).astype('uint8'))
M=[('PASIR',pasir,H_pasir,6,np.full((N,N),.95)),
   ('KARAT',karat,H_karat,10,np.where(spot>.55,.9,.35+.2*k)),
   ('ASPAL',aspal,H_aspal,14,np.where(crack,1.,.7+.2*a)),
   ('DEBU',kabut,H_kabut,3,np.full((N,N),1.))]
if __name__=='__main__':
    T=180
    o=Image.new('RGB',(30+5*(T+20)+120,140+len(M)*(T+20)),(28,20,16)); d=ImageDraw.Draw(o)
    d.text((30,45),'NOISE PROSEDURAL + NORMAL + ROUGHNESS + AMBIENT OCCLUSION',font=ImageFont.truetype(os.path.join(FD,'BlackOpsOne.ttf'),30),fill=(232,168,92),anchor='lm')
    cf=ImageFont.truetype(os.path.join(FD,'BebasNeue.ttf'),30)
    for j,c in enumerate(['WARNA','NORMAL MAP','ROUGHNESS','AMBIENT OCCL.','HASIL DISINARI']): d.text((150+j*(T+20)+T/2,100),c,font=cf,fill=(250,236,210),anchor='mm')
    for i,(n_,alb,hh,kuat,r) in enumerate(M):
        y=125+i*(T+20); d.text((30,y+T/2),n_,font=cf,fill=(232,168,92),anchor='lm')
        for j,im in enumerate([alb,normal(hh,kuat),rough(r),ao(hh,kuat),lit(alb,hh,kuat,r)]):
            o.paste(im.resize((T,T)),(150+j*(T+20),y))
    p=os.path.join(D,'..','desain','noise_prosedural.png'); o.save(p); print(os.path.abspath(p))
