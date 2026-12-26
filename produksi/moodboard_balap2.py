# Moodboard v2 "Kota Sikepo: Balap Kota" — gaya kota berdebu pasca-kiamat (desain orisinal), BUKAN piksel.
# Digambar 2x lalu diperhalus (anti-alias).
import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(D, 'font')
S2 = 2; W, H = 1080 * S2, 1920 * S2
def F(n, f='BlackOpsOne'): return ImageFont.truetype(os.path.join(FD, f + '.ttf'), int(n * S2))
def B(n): return F(n, 'BebasNeue')
INK = (24, 16, 12); RUST = (176, 74, 30); SAND = (232, 168, 92); DUST = (214, 140, 70)
def s(*v): return tuple(int(x * S2) for x in v)

def langit(d, hz, malam=False):
    for y in range(hz):
        k = y / hz
        c = (int(40 + 90 * k), int(24 + 40 * k), int(40 + 30 * k)) if malam else (int(200 + 50 * k), int(110 + 70 * k), int(50 + 40 * k))
        d.line((0, y, W, y), fill=c)

def kota(im, hz, seed=3, malam=False):
    d = ImageDraw.Draw(im); r = random.Random(seed)
    # matahari berkabut
    g = Image.new('RGBA', im.size); gd = ImageDraw.Draw(g)
    gd.ellipse(s(600, 330, 900, 630), fill=(255, 230, 170, 255) if not malam else (240, 220, 190, 255)); g = g.filter(ImageFilter.GaussianBlur(40 * S2)); im.alpha_composite(g)
    d.ellipse(s(680, 410, 820, 550), fill=(255, 240, 200))
    for layer, (col, base) in enumerate([((150, 80, 50), 0), ((105, 52, 32), 60), ((62, 32, 22), 130)]):
        x = -40
        while x < 1100:
            bw = 70 + r.random() * 110; bh = 140 + r.random() * (260 - layer * 40) + base * .3
            top = hz / S2 - bh
            poly = [(x, hz / S2), (x, top), (x + bw * .3, top - r.random() * 30), (x + bw * .7, top + r.random() * 20), (x + bw, top), (x + bw, hz / S2)]
            d.polygon([s(*p) for p in poly], fill=col)
            if layer == 2:
                for wy in range(int(top + 20), int(hz / S2) - 20, 34):
                    for wx in range(int(x + 12), int(x + bw - 16), 26):
                        if r.random() < .55: d.rectangle(s(wx, wy, wx + 12, wy + 16), fill=(255, 190, 90) if (malam and r.random() < .5) else (40, 20, 14))
                d.line(s(x + bw * .5, top - 10, x + bw * .5, top - 50), fill=col, width=s(4)[0])  # antena
            x += bw + r.random() * 14
    # Menara Udin rusak berkarat di tengah
    d.polygon([s(510, hz / S2), s(520, hz / S2 - 470), s(560, hz / S2 - 500), s(600, hz / S2 - 470), s(610, hz / S2)], fill=(80, 40, 28))
    d.rectangle(s(535, hz / S2 - 440, 585, hz / S2 - 400), fill=(255, 170, 60)); d.text(s(560, hz / S2 - 420), 'U', font=F(30), fill=INK, anchor='mm')
    # papan reklame miring
    d.polygon([s(60, hz / S2 - 120), s(330, hz / S2 - 160), s(330, hz / S2 - 60), s(60, hz / S2 - 30)], fill=(220, 196, 150), outline=INK, width=s(5)[0])
    d.text(s(195, hz / S2 - 95), 'KOTA SIKEPO', font=B(44), fill=RUST, anchor='mm')
    d.line(s(110, hz / S2 - 40, 110, hz / S2 + 40), fill=INK, width=s(8)[0]); d.line(s(280, hz / S2 - 70, 280, hz / S2 + 40), fill=INK, width=s(8)[0])

def jalan(im, hz, curve=0.0):
    d = ImageDraw.Draw(im)
    for y in range(hz, H):
        k = (y - hz) / (H - hz)
        d.line((0, y, W, y), fill=(int(196 + 30 * k), int(128 + 30 * k), int(68 + 20 * k)))
        cx = W / 2 + math.sin(k * 2.4) * curve * (1 - k) * W
        half = (50 + k * 640) * S2; band = int((1 / (k + .03)) * 1.6) % 2
        d.line((cx - half, y, cx + half, y), fill=(int(70 + 20 * k), int(62 + 16 * k), int(58 + 14 * k)))
        d.line((cx - half - 22 * k * S2, y, cx - half, y), fill=(230, 200, 60) if band else INK)
        d.line((cx + half, y, cx + half + 22 * k * S2, y), fill=(230, 200, 60) if band else INK)
        if band and k > .02: d.line((cx - 5 * k * S2 - 2, y, cx + 5 * k * S2 + 2, y), fill=(225, 210, 170))
    r = random.Random(9)
    # pasir menutupi jalan & retakan
    for i in range(40):
        k = r.random() ** 1.5; y = hz + k * (H - hz); x = W / 2 + (r.random() - .5) * (100 + k * 1300) * S2
        d.ellipse((x - 60 * k * S2, y - 8 * k * S2, x + 60 * k * S2, y + 8 * k * S2), fill=(222, 160, 90))
    # tong & rongsokan di pinggir
    for side in (-1, 1):
        for j, k in enumerate([.12, .3, .55, .85]):
            y = hz + k * (H - hz); x = W / 2 + side * (120 + k * 760) * S2; sz = (12 + k * 60) * S2
            if j % 2 == 0:
                d.rounded_rectangle((x - sz * .5, y - sz * 1.3, x + sz * .5, y), radius=sz * .12, fill=RUST if j else (60, 90, 120), outline=INK, width=max(2, int(sz * .08)))
                d.line((x - sz * .5, y - sz * .9, x + sz * .5, y - sz * .9), fill=INK, width=max(2, int(sz * .06)))
            else:
                d.polygon([(x - sz, y), (x - sz * .6, y - sz * .7), (x + sz * .7, y - sz * .9), (x + sz, y)], fill=(90, 70, 60), outline=INK)

def mobil(col, w, beban='buggy'):
    """Kendaraan balap kasar tampak belakang: rangka besi, knalpot ganda, ban besar. (Tanpa senjata.)"""
    w2 = int(w * S2); h2 = int(w2 * .72); im = Image.new('RGBA', (w2, h2)); d = ImageDraw.Draw(im)
    P = lambda *v: [(a * w2, b * h2) for a, b in zip(v[::2], v[1::2])]
    for x0 in (.02, .74):  # ban
        d.rounded_rectangle((x0 * w2, .5 * h2, (x0 + .24) * w2, .99 * h2), radius=w2 * .04, fill=(30, 26, 24))
        for k in range(5): d.line(((x0 + .02) * w2, (.55 + k * .09) * h2, (x0 + .22) * w2, (.55 + k * .09) * h2), fill=(58, 52, 48), width=max(2, w2 // 90))
    d.polygon(P(.18, .86, .82, .86, .86, .5, .74, .36, .26, .36, .14, .5), fill=col, outline=INK, width=max(3, w2 // 80))
    d.polygon(P(.3, .5, .7, .5, .64, .4, .36, .4), fill=(60, 44, 36))
    # rangka pelindung
    for a, b in ((.24, .62), (.76, .38)): d.line((a * w2, .36 * h2, b * w2, .08 * h2), fill=(70, 66, 64), width=max(4, w2 // 40))
    d.line((.36 * w2, .08 * h2, .64 * w2, .08 * h2), fill=(70, 66, 64), width=max(4, w2 // 40))
    # karat & penyok
    r = random.Random(w)
    for _ in range(18):
        x, y = .2 + r.random() * .6, .55 + r.random() * .28; rr = .01 + r.random() * .025
        d.ellipse(((x - rr) * w2, (y - rr * .6) * h2, (x + rr) * w2, (y + rr * .6) * h2), fill=(120, 60, 26))
    d.rectangle((.2 * w2, .6 * h2, .32 * w2, .68 * h2), fill=(255, 70, 40)); d.rectangle((.68 * w2, .6 * h2, .8 * w2, .68 * h2), fill=(255, 70, 40))
    d.rectangle((.4 * w2, .66 * h2, .6 * w2, .78 * h2), fill=(220, 205, 160), outline=INK, width=max(2, w2 // 120))
    d.text((.5 * w2, .72 * h2), 'SKP', font=B(w * .07), fill=INK, anchor='mm')
    for x0 in (.36, .58): d.ellipse((x0 * w2, .82 * h2, (x0 + .07) * w2, .92 * h2), fill=(90, 90, 96), outline=INK, width=max(2, w2 // 120))
    return im

def debu(im, x, y, w, n=14, seed=1, a=150):
    g = Image.new('RGBA', im.size); d = ImageDraw.Draw(g); r = random.Random(seed)
    for _ in range(n):
        rx, ry = x + (r.random() - .5) * w * S2, y + r.random() * 60 * S2; rad = (30 + r.random() * 80) * S2
        d.ellipse((rx - rad, ry - rad * .6, rx + rad, ry + rad * .6), fill=(225, 170, 110, a))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14 * S2)))

def plat(d, x, y, w, h, fill=(46, 38, 34, 235)):
    """Panel HUD pelat besi berbaut."""
    d.rounded_rectangle(s(x, y, x + w, y + h), radius=s(10)[0], fill=fill, outline=(150, 120, 90), width=s(4)[0])
    for bx, by in ((x + 14, y + 14), (x + w - 14, y + 14), (x + 14, y + h - 14), (x + w - 14, y + h - 14)): d.ellipse(s(bx - 5, by - 5, bx + 5, by + 5), fill=(170, 150, 120))

def judul(d, txt, y, size, col=SAND):
    d.text(s(540, y), txt, font=F(size), fill=col, anchor='mm', stroke_width=s(8)[0], stroke_fill=INK)

def layar_judul():
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); hz = int(H * .44)
    langit(d, hz); kota(im, hz); jalan(im, hz, .08); d = ImageDraw.Draw(im)
    debu(im, W / 2, H * .66, 900, 20)
    im.alpha_composite(mobil((196, 120, 40), 640), (int(W / 2 - 320 * S2), int(H * .6)))
    debu(im, W / 2, H * .83, 700, 14, 2, 120); d = ImageDraw.Draw(im)
    judul(d, 'KOTA', 200, 140); judul(d, 'SIKEPO', 340, 150, (230, 110, 40))
    d.text(s(540, 440), 'BALAP KOTA  ·  6 PEMBALAP', font=B(46), fill=(250, 230, 200), anchor='mm', stroke_width=s(4)[0], stroke_fill=INK)
    plat(d, 230, 1500, 620, 130, (176, 74, 30, 255)); d.text(s(540, 1565), 'MULAI BALAP', font=F(58), fill=(255, 236, 200), anchor='mm')
    for i, t in enumerate(['GARASI', 'SIRKUIT', 'REKOR']):
        plat(d, 50 + i * 335, 1680, 310, 110); d.text(s(205 + i * 335, 1735), t, font=F(34), fill=SAND, anchor='mm')
    return im

def layar_balap():
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); hz = int(H * .36)
    langit(d, hz); kota(im, hz, 5); jalan(im, hz, .12)
    for col, x, y, w in [((120, 130, 120), 560, 820, 120), ((60, 90, 120), 380, 780, 80), ((150, 40, 30), 300, 920, 190), ((200, 180, 140), 640, 760, 60), ((90, 70, 50), 470, 740, 50)]:
        im.alpha_composite(mobil(col, w), s(x, y)); debu(im, (x + w / 2) * S2, (y + w * .7) * S2, w * 1.2, 4, x, 90)
    debu(im, W / 2, H * .82, 800, 18, 7, 140)
    im.alpha_composite(mobil((196, 120, 40), 480), (int(W / 2 - 240 * S2), int(H * .68)))
    d = ImageDraw.Draw(im)
    # api knalpot (nitro)
    for i, xx in enumerate((440, 600)):
        for k, (c, ln) in enumerate([((255, 120, 30), 120), ((255, 210, 90), 80), ((255, 250, 220), 40)]):
            d.polygon(s(xx - 18 + k * 6, 1620, xx + 18 - k * 6, 1620, xx, 1620 + ln), fill=c)
    plat(d, 30, 140, 300, 170); d.text(s(60, 180), 'POSISI', font=B(36), fill=(220, 190, 150)); d.text(s(60, 210), '2/6', font=F(78), fill=SAND)
    plat(d, 750, 140, 300, 170); d.text(s(780, 180), 'PUTARAN', font=B(36), fill=(220, 190, 150)); d.text(s(780, 210), '2/3', font=F(78), fill=(250, 236, 210))
    plat(d, 360, 140, 360, 80); d.text(s(540, 180), '01:24.36', font=F(42), fill=(250, 236, 210), anchor='mm')
    plat(d, 360, 235, 360, 150); d.ellipse(s(400, 260, 680, 365), outline=SAND, width=s(6)[0])
    for i, c in enumerate([(230, 110, 40), (150, 40, 30), (120, 130, 120), (60, 90, 120), (200, 180, 140), (90, 70, 50)]):
        a = 1.2 + i * .45; d.ellipse(s(540 + 140 * math.cos(a) - 9, 312 + 52 * math.sin(a) - 9, 540 + 140 * math.cos(a) + 9, 312 + 52 * math.sin(a) + 9), fill=c, outline=INK)
    # spidometer jarum
    d.ellipse(s(770, 1340, 1050, 1620), fill=(46, 38, 34, 240), outline=(150, 120, 90), width=s(6)[0])
    for k in range(9):
        a = math.radians(140 + k * 32.5); d.line(s(910 + 110 * math.cos(a), 1480 + 110 * math.sin(a), 910 + 126 * math.cos(a), 1480 + 126 * math.sin(a)), fill=SAND, width=s(5)[0])
    a = math.radians(140 + 190); d.line(s(910, 1480, 910 + 100 * math.cos(a), 1480 + 100 * math.sin(a)), fill=(230, 70, 40), width=s(8)[0])
    d.text(s(910, 1545), '187 KM/J', font=B(40), fill=(250, 236, 210), anchor='mm')
    plat(d, 30, 1520, 340, 90); d.text(s(60, 1550), 'NITRO KOPI', font=B(30), fill=(220, 190, 150)); d.rounded_rectangle(s(60, 1578, 280, 1596), radius=s(8)[0], fill=(255, 150, 40))
    for x, t, w in [(40, '<', 160), (220, '>', 160), (670, 'REM', 170), (860, 'NOS', 180)]:
        plat(d, x, 1680, w, 150, (176, 74, 30, 230) if t in ('REM', 'NOS') else (46, 38, 34, 220)); d.text(s(x + w / 2, 1755), t, font=F(44) if len(t) > 1 else B(80), fill=(255, 236, 200), anchor='mm')
    return im

def layar_garasi():
    im = Image.new('RGBA', (W, H), (52, 40, 34)); d = ImageDraw.Draw(im)
    for x in range(0, 1080, 120): d.rectangle(s(x, 0, x + 110, 1150), fill=(64, 50, 42)); d.line(s(x + 55, 0, x + 55, 1150), fill=(46, 36, 30), width=s(3)[0])  # pintu besi bergelombang
    d.rectangle(s(0, 1150, 1080, 1920), fill=(70, 58, 50)); d.ellipse(s(140, 1080, 940, 1240), fill=(40, 32, 28))
    g = Image.new('RGBA', im.size); gd = ImageDraw.Draw(g); gd.polygon(s(540, 300, 160, 1200, 920, 1200), fill=(255, 210, 140, 70)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(30 * S2)))
    d = ImageDraw.Draw(im); d.ellipse(s(510, 270, 570, 330), fill=(255, 230, 170))
    im.alpha_composite(mobil((196, 120, 40), 620), s(230, 690))
    judul(d, 'GARASI', 140, 90)
    plat(d, 40, 210, 1000, 80); d.ellipse(s(70, 228, 114, 272), fill=(240, 180, 60), outline=INK, width=s(3)[0]); d.text(s(135, 250), '12.480 UDINAR', font=F(36), fill=(250, 236, 210), anchor='lm')
    d.text(s(540, 360), '<  SI KARAT 07  >', font=F(44), fill=SAND, anchor='mm', stroke_width=s(4)[0], stroke_fill=INK)
    for i, (n, v, c) in enumerate([('MESIN', 4, '1.200'), ('BAN', 3, '800'), ('NITRO KOPI', 2, '1.500'), ('BODI BAJA', 5, 'MAKS')]):
        y = 1300 + i * 140; plat(d, 40, y, 1000, 120)
        d.text(s(80, y + 60), n, font=F(36), fill=(250, 236, 210), anchor='lm')
        for k in range(6): d.polygon(s(440 + k * 52, y + 85, 470 + k * 52, y + 35, 488 + k * 52, y + 35, 458 + k * 52, y + 85), fill=(240, 150, 50) if k < v else (90, 76, 66))
        plat(d, 780, y + 20, 230, 80, (176, 74, 30, 255) if c != 'MAKS' else (90, 76, 66, 255)); d.text(s(895, y + 60), c, font=F(34), fill=(255, 236, 200), anchor='mm')
    return im

def layar_finis():
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); hz = int(H * .5)
    langit(d, hz, malam=True); kota(im, hz, 8, malam=True); jalan(im, hz, 0); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, H), fill=None)
    ov = Image.new('RGBA', im.size, (20, 12, 10, 120)); im.alpha_composite(ov); d = ImageDraw.Draw(im)
    judul(d, 'FINIS!', 170, 130)
    for x, h, c, p in [(380, 300, (230, 170, 60), '1'), (110, 230, (170, 160, 150), '2'), (650, 180, (170, 100, 60), '3')]:
        d.polygon(s(x, 900, x, 900 - h, x + 280, 900 - h + 12, x + 280, 900), fill=c, outline=INK); d.text(s(x + 140, 900 - h + 70), p, font=F(80), fill=INK, anchor='mm')
        im.alpha_composite(mobil([(196, 120, 40), (150, 40, 30), (120, 130, 120)][int(p) - 1], 200), s(x + 40, 900 - h - 150)); d = ImageDraw.Draw(im)
    plat(d, 40, 960, 1000, 600)
    d.text(s(540, 1010), 'HASIL BALAPAN', font=F(40), fill=SAND, anchor='mm')
    for i, (n, t) in enumerate([('KAMU', '1:58.21'), ('CPU UDIN', '2:01.04'), ('CPU POLISI', '2:03.77'), ('CPU DAMKAR', '2:05.90'), ('CPU KASIR', '2:09.12'), ('CPU PETANI', '2:12.40')]):
        y = 1050 + i * 82; d.rounded_rectangle(s(70, y, 1010, y + 70), radius=s(10)[0], fill=(176, 74, 30) if n == 'KAMU' else (70, 58, 50))
        d.text(s(100, y + 35), f'{i + 1}. {n}', font=F(32), fill=(255, 236, 200), anchor='lm'); d.text(s(980, y + 35), t, font=F(32), fill=SAND, anchor='rm')
    d.text(s(540, 1630), '+350 UDINAR', font=F(56), fill=(240, 180, 60), anchor='mm', stroke_width=s(5)[0], stroke_fill=INK)
    for i, t in enumerate(['ULANGI', 'LANJUT']):
        plat(d, 80 + i * 480, 1700, 440, 120, (176, 74, 30, 255) if i else (46, 38, 34, 240)); d.text(s(300 + i * 480, 1760), t, font=F(48), fill=(255, 236, 200), anchor='mm')
    return im

def layar_desktop():
    global W, H
    ow, oh = W, H; W, H = 1920 * S2, 1080 * S2
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); hz = int(H * .42)
    langit(d, hz)
    sc = Image.new('RGBA', (W, H)); kota(sc, hz, 5); im.alpha_composite(sc); jalan(im, hz, .1)
    for col, x, y, w in [((150, 40, 30), 700, 560, 200), ((120, 130, 120), 1080, 520, 140), ((60, 90, 120), 860, 480, 90)]:
        im.alpha_composite(mobil(col, w), s(x, y))
    debu(im, W / 2, H * .85, 1400, 20, 3, 140)
    im.alpha_composite(mobil((196, 120, 40), 520), s(700, 690)); d = ImageDraw.Draw(im)
    plat(d, 40, 40, 360, 170); d.text(s(70, 75), 'POSISI', font=B(38), fill=(220, 190, 150)); d.text(s(70, 110), '2/6', font=F(76), fill=SAND)
    plat(d, 1520, 40, 360, 170); d.text(s(1550, 75), 'PUTARAN', font=B(38), fill=(220, 190, 150)); d.text(s(1550, 110), '2/3', font=F(76), fill=(250, 236, 210))
    plat(d, 760, 40, 400, 80); d.text(s(960, 80), '01:24.36', font=F(44), fill=(250, 236, 210), anchor='mm')
    plat(d, 40, 900, 760, 140); d.text(s(75, 940), 'PANAH: SETIR · GAS · REM', font=B(40), fill=(250, 236, 210)); d.text(s(75, 985), 'SPASI: NITRO KOPI    P: JEDA', font=B(40), fill=SAND)
    out = im; W, H = ow, oh; return out

if __name__ == '__main__':
    L = [layar_judul(), layar_balap(), layar_garasi(), layar_finis()]
    sc = .42; pw, ph = int(1080 * sc), int(1920 * sc); dw = pw * 4 + 90
    dk = layar_desktop().resize((int(dw * .62), int(dw * .62 * 1080 / 1920)), Image.LANCZOS)
    o = Image.new('RGB', (dw + 60, 110 + ph + 70 + dk.height + 60), (28, 20, 16)); d = ImageDraw.Draw(o)
    d.text((30, 55), 'MOODBOARD v2 - KOTA SIKEPO: BALAP KOTA  (gaya kota berdebu, bukan piksel)', font=ImageFont.truetype(os.path.join(FD, 'BlackOpsOne.ttf'), 34), fill=SAND, anchor='lm')
    cf = ImageFont.truetype(os.path.join(FD, 'BebasNeue.ttf'), 34)
    for i, (im, cap) in enumerate(zip(L, ['1. LAYAR JUDUL', '2. BALAPAN (HP)', '3. GARASI & UPGRADE', '4. FINIS & HASIL'])):
        x = 30 + i * (pw + 30); o.paste(im.convert('RGB').resize((pw, ph), Image.LANCZOS), (x, 110)); d.text((x + pw / 2, 110 + ph + 32), cap, font=cf, fill=(250, 236, 210), anchor='mm')
    y0 = 110 + ph + 70; o.paste(dk.convert('RGB'), (30, y0)); d.text((60 + dk.width, y0 + 30), '5. VERSI DESKTOP', font=ImageFont.truetype(os.path.join(FD, 'BlackOpsOne.ttf'), 30), fill=SAND)
    for j, t in enumerate(['Kota Sikepo berdebu & berkarat, langit oranye', 'Mobil rakitan: rangka besi, knalpot, ban besar', '6 pembalap: kamu + 5 komputer, tanpa senjata', 'Main sendiri, gratis, tanpa login', 'Udinar untuk upgrade, tanpa uang asli', 'Desain orisinal, bukan tiruan film/game lain']):
        d.text((60 + dk.width, y0 + 100 + j * 50), '- ' + t, font=cf, fill=(230, 210, 180))
    out = os.path.join(D, '..', 'desain', 'moodboard_balap_kota_v2.png'); o.save(out); print(os.path.abspath(out))
