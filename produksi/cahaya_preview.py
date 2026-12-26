# Preview pencahayaan: soft directional light (matahari sore) + bayangan lembut di atas tekstur prosedural.
# Di game: Babylon DirectionalLight + ShadowGenerator (PCSS / blur) + PBR (normal, roughness, AO).
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import noise_tekstur as T
D=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(D,'font')
W,H=1400,820
def tile(im,w,h): o=Image.new('RGB',(w,h)); [o.paste(im,(x,y)) for x in range(0,w,im.width) for y in range(0,h,im.height)]; return o
def scene(lit_dir, soft, label):
    base=tile(T.lit(T.pasir,T.H_pasir,6,np.full((T.N,T.N),.95)),W,H).convert('RGBA')
    road=tile(T.lit(T.aspal,T.H_aspal,14,np.where(T.crack,1.,.8)),W,H).convert('RGBA')
    m=Image.new('L',(W,H)); ImageDraw.Draw(m).polygon([(560,0),(840,0),(1250,H),(150,H)],fill=255); base.paste(road,(0,0),m)
    # objek: gedung (kotak) & mobil (kotak rendah) ; bayangan diproyeksikan searah cahaya
    obj=[(60,120,260,330,260),(1080,80,1300,300,300),(620,470,780,640,70),(900,300,1010,400,60)]
    sh=Image.new('L',(W,H)); sd=ImageDraw.Draw(sh); dx,dy=lit_dir
    for x0,y0,x1,y1,hgt in obj:
        ox,oy=dx*hgt,dy*hgt
        sd.polygon([(x0,y1),(x1,y1),(x1+ox,y1+oy),(x0+ox,y1+oy)],fill=200); sd.polygon([(x1,y0),(x1,y1),(x1+ox,y1+oy),(x1+ox,y0+oy)],fill=200)
        sd.rectangle((x0+ox,y0+oy,x1+ox,y1+oy),fill=200)
    sh=sh.filter(ImageFilter.GaussianBlur(soft))
    dark=Image.new('RGBA',(W,H),(60,30,20,0)); dark.putalpha(sh.point(lambda v:int(v*.65))); base.alpha_composite(dark)
    d=ImageDraw.Draw(base)
    for x0,y0,x1,y1,hgt in obj:  # badan objek: sisi terang & gelap
        kar=T.lit(T.karat,T.H_karat,10,np.where(T.spot>.55,.9,.4)).resize((x1-x0,y1-y0)).convert('RGBA')
        base.alpha_composite(kar,(x0,y0)); d.rectangle((x1-max(8,(x1-x0)//5),y0,x1,y1),fill=(40,20,14,110)); d.rectangle((x0,y0,x1,y0+8),fill=(255,220,160,140))
    # cahaya hangat sore (glow)
    g=Image.new('RGBA',(W,H)); ImageDraw.Draw(g).ellipse((-300,-400,700,400),fill=(255,190,110,90)); base.alpha_composite(g.filter(ImageFilter.GaussianBlur(120)))
    d.rounded_rectangle((20,20,600,90),12,fill=(36,26,20,230)); d.text((40,55),label,font=ImageFont.truetype(os.path.join(FD,'BebasNeue.ttf'),40),fill=(250,230,200),anchor='lm')
    return base
a=scene((.9,.45),2,'TANPA SOFT: BAYANGAN KERAS'); b=scene((.9,.45),16,'SOFT DIRECTIONAL LIGHT + SOFT SHADOW')
o=Image.new('RGB',(W+60,2*H+150),(28,20,16)); d=ImageDraw.Draw(o)
d.text((30,50),'PENCAHAYAAN: MATAHARI SORE + BAYANGAN LEMBUT',font=ImageFont.truetype(os.path.join(FD,'BlackOpsOne.ttf'),36),fill=(232,168,92),anchor='lm')
o.paste(a.convert('RGB'),(30,100)); o.paste(b.convert('RGB'),(30,120+H))
p=os.path.join(D,'..','desain','cahaya_bayangan.png'); o.save(p); print(os.path.abspath(p))
