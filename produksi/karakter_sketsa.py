# Sketsa 9 karakter pembalap (untuk di-ACC sebelum dibuat di ElevenLabs). Gaya halus, kota berdebu.
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(D,'font')
def F(n,f='BlackOpsOne'): return ImageFont.truetype(os.path.join(FD,f+'.ttf'),n)
INK=(24,16,12); S=2
K=[ # nama, peran, kulit, rambut, baju, aksen, topi, ciri
 ('BIMO BADAK','Satpam Kota','#d9a070','#1c1c24','#f2f2f2','#1c2440','helmsatpam','kumis'),
 ('BAYU SIRENE','Polisi Kota','#c88a58','#1c1c24','#2a3a6e','#ffd84a','helm','rompi'),
 ('RINA BARA','Damkar','#e8b088','#3a2418','#22305a','#f2e030','helmmerah','masker'),
 ('NENG PETIR','Juragan Warung','#e8a878','#2a1c14','#2fae5f','#ffffff','kerudung','kacamata'),
 ('TOPAN SAWAH','Petani','#a8704a','#4a3020','#7a5a3a','#d8b46a','caping','syal'),
 ('JOKO KARAT','Mekanik','#c88a58','#2a1c14','#3a5a8a','#ff7a1a','bandana','oli'),
 ('OJAN KILAT','Kurir Kota','#e8a878','#1c1c24','#2fae5f','#1c1c24','helmhijau','tas'),
 ('SARI SERIGALA','Guru','#f0c090','#2a1c14','#b8955a','#2a6fd8','rambut','kacamata'),
 ('LAUT HIU','Pelaut TNI AL','#c88a58','#1c1c24','#f4f4f4','#1f2f6e','pelaut','kerah'),
]
def h(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def kartu(n,peran,skin,hair,baju,acc,topi,ciri):
  w,hh=360*S,480*S; im=Image.new('RGBA',(w,hh)); d=ImageDraw.Draw(im)
  for y in range(hh): k=y/hh; d.line((0,y,w,y),fill=(int(210-60*k),int(120-50*k),int(60-20*k)))
  # siluet kota
  for i,(x,bh) in enumerate([(0,120),(50,180),(110,140),(170,210),(240,150),(300,190)]):
    d.rectangle((x*S,(300-bh)*S,(x+56)*S,300*S),fill=(120,60,36))
  sx=lambda *v:[q*S for q in v]
  # badan
  d.rounded_rectangle(sx(80,300,280,480),radius=60*S,fill=h(baju),outline=INK,width=5*S)
  if ciri=='rompi': d.rectangle(sx(120,320,240,480),fill=(220,230,60),outline=INK,width=3*S)
  if ciri=='kerah': d.polygon(sx(120,300,240,300,180,370),fill=h(acc),outline=INK)
  if ciri=='oli': d.ellipse(sx(110,360,150,390),fill=(40,32,28))
  if ciri=='tas': d.rounded_rectangle(sx(230,320,300,420),radius=10*S,fill=(40,140,70),outline=INK,width=3*S)
  d.rectangle(sx(160,300,200,330),fill=h(skin))
  # kepala
  d.ellipse(sx(110,140,250,310),fill=h(skin),outline=INK,width=5*S)
  if topi in('rambut','kerudung') or topi=='bandana':
    pass
  d.chord(sx(108,130,252,250),180,360,fill=h(hair),outline=INK,width=4*S)
  if topi=='kerudung': d.chord(sx(100,125,260,330),160,380,fill=h(baju),outline=INK,width=4*S); d.ellipse(sx(125,165,235,300),fill=h(skin),outline=INK,width=3*S)
  if topi=='rambut': d.rectangle(sx(108,190,128,300),fill=h(hair)); d.rectangle(sx(232,190,252,300),fill=h(hair))
  # mata & kacamata debu (goggles) di dahi
  d.ellipse(sx(145,215,160,232),fill=INK); d.ellipse(sx(200,215,215,232),fill=INK)
  d.arc(sx(160,245,200,275),20,160,fill=INK,width=4*S)
  if ciri=='kumis': d.rectangle(sx(150,248,210,258),fill=INK)
  if ciri=='masker': d.rounded_rectangle(sx(135,240,225,290),radius=14*S,fill=(200,190,170),outline=INK,width=3*S)
  if ciri=='syal': d.rounded_rectangle(sx(120,285,240,320),radius=12*S,fill=(170,60,40),outline=INK,width=3*S)
  if ciri=='kacamata': d.rectangle(sx(138,212,168,236),outline=INK,width=4*S); d.rectangle(sx(192,212,222,236),outline=INK,width=4*S)
  # goggles semua pembalap
  d.rounded_rectangle(sx(130,180,230,205),radius=10*S,fill=(60,50,44),outline=INK,width=3*S); d.ellipse(sx(140,182,170,204),fill=(120,200,220)); d.ellipse(sx(190,182,220,204),fill=(120,200,220))
  T={'helmsatpam':lambda:(d.chord(sx(104,118,256,226),180,360,fill=(28,36,64),outline=INK,width=4*S),d.rectangle(sx(96,166,200,180),fill=(28,36,64),outline=INK)),
     'helm':lambda:d.chord(sx(100,110,260,230),180,360,fill=(240,240,240),outline=INK,width=4*S),
     'helmmerah':lambda:(d.chord(sx(100,110,260,230),180,360,fill=(216,48,42),outline=INK,width=4*S),d.rectangle(sx(90,165,270,180),fill=(216,48,42),outline=INK)),
     'caping':lambda:d.polygon(sx(60,175,180,90,300,175),fill=(216,180,106),outline=INK),
     'bandana':lambda:d.chord(sx(106,128,254,230),180,360,fill=h(acc),outline=INK,width=4*S),
     'helmhijau':lambda:d.chord(sx(100,110,260,230),180,360,fill=(47,174,95),outline=INK,width=4*S),
     'pelaut':lambda:(d.rectangle(sx(125,110,235,150),fill=(244,244,244),outline=INK,width=3*S),d.rectangle(sx(125,140,235,150),fill=h(acc)))}
  if topi in T: T[topi]()
  d.rectangle((0,400*S,w,hh),fill=(36,26,20,235))
  d.text((w/2,428*S),n,font=F((34 if len(n)<11 else 27)*S),fill=(232,168,92),anchor='mm'); d.text((w/2,462*S),peran.upper(),font=F(20*S,'BebasNeue'),fill=(240,225,200),anchor='mm')
  return im.resize((360,480),Image.LANCZOS)
o=Image.new('RGB',(3*380+40,3*500+140),(28,20,16)); d=ImageDraw.Draw(o)
d.text((30,55),'SKETSA 9 PEMBALAP - pilih yang oke sebelum dibuat di ElevenLabs',font=F(30),fill=(232,168,92),anchor='lm')
for i,k in enumerate(K): o.paste(kartu(*k),(30+(i%3)*380,110+(i//3)*500))
p=os.path.join(D,'..','desain','sketsa_9_pembalap.png'); o.save(p); print(os.path.abspath(p))
