# Moodboard "Sikepo Racing": kotasikepo.com dirombak jadi game balap. Semua digambar lewat kode.
import os, math, random
from PIL import Image, ImageDraw, ImageFont
from warga_sprite import sprite
D = os.path.dirname(os.path.abspath(__file__)); FONT = os.path.join(D, 'font', 'Silkscreen-Regular.ttf')
def F(n): return ImageFont.truetype(FONT, n)
W, H = 1080, 1920; INK = '#1c1624'

def mobil(col, w=300, belakang=True):
    """Mobil balap piksel tampak belakang (untuk layar balap) atau samping."""
    h = int(w * .55); im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im)
    if belakang:
        d.rectangle((w*.08, h*.62, w*.28, h*.98), fill=INK); d.rectangle((w*.72, h*.62, w*.92, h*.98), fill=INK)  # ban
        d.polygon([(w*.12, h*.9), (w*.88, h*.9), (w*.82, h*.42), (w*.18, h*.42)], fill=col)
        d.polygon([(w*.26, h*.42), (w*.74, h*.42), (w*.66, h*.12), (w*.34, h*.12)], fill=col)
        d.polygon([(w*.31, h*.4), (w*.69, h*.4), (w*.63, h*.17), (w*.37, h*.17)], fill='#5aa8d8')
        d.rectangle((w*.04, h*.3, w*.96, h*.4), fill=INK); d.rectangle((w*.07, h*.31, w*.93, h*.37), fill=col)  # sayap
        d.rectangle((w*.18, h*.6, w*.3, h*.7), fill='#ff4040'); d.rectangle((w*.7, h*.6, w*.82, h*.7), fill='#ff4040')
        d.rectangle((w*.4, h*.72, w*.6, h*.82), fill='#f4f4f4'); d.text((w*.5, h*.77), 'SKP', font=F(int(w*.05)), fill=INK, anchor='mm')
        d.rectangle((w*.4, h*.9, w*.48, h*.98), fill='#6a6a72'); d.rectangle((w*.52, h*.9, w*.6, h*.98), fill='#6a6a72')
    else:
        d.polygon([(w*.04, h*.75), (w*.98, h*.75), (w*.96, h*.5), (w*.7, h*.42), (w*.55, h*.16), (w*.3, h*.16), (w*.18, h*.42), (w*.04, h*.5)], fill=col)
        d.polygon([(w*.33, h*.22), (w*.52, h*.22), (w*.64, h*.42), (w*.24, h*.42)], fill='#5aa8d8')
        for cx in (w*.24, w*.8): d.ellipse((cx-h*.2, h*.58, cx+h*.2, h*.98), fill=INK); d.ellipse((cx-h*.09, h*.69, cx+h*.09, h*.87), fill='#b0b0b8')
        d.rectangle((w*.4, h*.5, w*.58, h*.66), fill='#f4f4f4'); d.text((w*.49, h*.58), '07', font=F(int(w*.06)), fill=INK, anchor='mm')
    # outline
    a = im.getchannel('A'); from PIL import ImageFilter, ImageChops
    ring = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(5)), a); o = Image.new('RGBA', im.size, (28, 22, 30, 255)); o.putalpha(ring)
    return Image.alpha_composite(o, im)

def jalan(im, malam=False):
    """Jalan pseudo-3D menembus Kota Sikepo."""
    d = ImageDraw.Draw(im); hz = 760
    for y in range(0, hz):  # langit
        k = y / hz; c = (int(40 + 60*k), int(60 + 90*k), int(140 + 90*k)) if malam else (int(95 + 90*k), int(180 + 50*k), int(240 + 10*k))
        d.line((0, y, W, y), fill=c)
    if malam:
        r = random.Random(4)
        for _ in range(60): x, y = r.random()*W, r.random()*hz*.7; d.rectangle((x, y, x+4, y+4), fill='#fff8c0')
    # siluet kota & Menara Udin
    r = random.Random(2)
    for i in range(14):
        bw = 60 + r.random()*90; bh = 80 + r.random()*240; x = i*80 - 40
        d.rectangle((x, hz-bh, x+bw, hz), fill='#2a3360' if malam else '#7fb0d8')
        for wy in range(int(hz-bh+14), hz-10, 26):
            for wx in range(int(x+10), int(x+bw-10), 22): d.rectangle((wx, wy, wx+10, wy+12), fill=('#ffd84a' if r.random() < .5 else '#3a4478') if malam else '#a8d0ec')
    d.rectangle((500, hz-420, 580, hz), fill='#1f6fd8'); d.polygon([(500, hz-420), (580, hz-420), (540, hz-480)], fill='#ffc020')
    d.text((540, hz-300), 'U', font=F(40), fill='#ffc020', anchor='mm')
    # rumput & jalan bergaris
    for y in range(hz, H):
        k = (y - hz) / (H - hz); z = 1 / (k + .02); band = int(z * 2) % 2
        d.line((0, y, W, y), fill=('#2f7d3a' if band else '#3a9447') if not malam else ('#1e4a2a' if band else '#245a32'))
        half = 60 + k * 620; cx = W/2 + math.sin(k*2.2) * 80 * (1-k)
        d.line((cx-half-28*k-6, y, cx-half, y), fill='#e8453c' if band else '#f4f4f4')
        d.line((cx+half, y, cx+half+28*k+6, y), fill='#e8453c' if band else '#f4f4f4')
        d.line((cx-half, y, cx+half, y), fill='#55586a' if band else '#5e6174')
        if band: d.line((cx-6*k-2, y, cx+6*k+2, y), fill='#f4f4f4')
    # bangunan Sikepo di pinggir jalan (pakai aset kode yang sudah ada)
    for f, x, y, s in [('warung_madura.png', -60, 640, .55), ('polisi.png', 760, 650, 1.2), ('mart.png', 30, 520, .38), ('stasiun.png', 790, 560, .6)]:
        p = os.path.join(D, '..', 'img', 'k', f)
        if os.path.exists(p):
            b = Image.open(p).convert('RGBA'); b = b.resize((int(b.width*s), int(b.height*s)), Image.NEAREST); im.alpha_composite(b, (x, y + 220 - b.height))
    return hz

def hud_balap(im, d):
    d.rounded_rectangle((30, 150, 330, 330), 20, fill=(20, 24, 50, 220), outline=INK, width=5)
    d.text((60, 190), 'POSISI', font=F(26), fill='#9fb0ff'); d.text((60, 225), '2/6', font=F(80), fill='#ffe14a')
    d.rounded_rectangle((750, 150, 1050, 330), 20, fill=(20, 24, 50, 220), outline=INK, width=5)
    d.text((780, 190), 'PUTARAN', font=F(26), fill='#9fb0ff'); d.text((780, 225), '2/3', font=F(80), fill='#ffffff')
    d.rounded_rectangle((360, 150, 720, 230), 20, fill=(20, 24, 50, 220), outline=INK, width=5); d.text((540, 190), '01:24.36', font=F(44), fill='#ffffff', anchor='mm')
    # minimap
    d.rounded_rectangle((360, 245, 720, 400), 18, fill=(20, 24, 50, 200), outline=INK, width=4)
    d.ellipse((400, 265, 680, 380), outline='#f4f4f4', width=6)
    for i, c in enumerate(['#e8453c', '#2f7de1', '#ffc020', '#2fae5f', '#9b59d0', '#f4f4f4']):
        a = 1.2 + i*.45; d.ellipse((540 + 140*math.cos(a) - 9, 322 + 57*math.sin(a) - 9, 540 + 140*math.cos(a) + 9, 322 + 57*math.sin(a) + 9), fill=c, outline=INK, width=2)
    # speedometer
    d.ellipse((760, 1360, 1050, 1650), fill=(20, 24, 50, 230), outline=INK, width=6)
    d.arc((790, 1390, 1020, 1620), 140, 400, fill='#3a4478', width=18); d.arc((790, 1390, 1020, 1620), 140, 330, fill='#ffc020', width=18)
    d.text((905, 1500), '187', font=F(64), fill='#ffffff', anchor='mm'); d.text((905, 1565), 'KM/J', font=F(24), fill='#9fb0ff', anchor='mm')
    # nitro
    d.rounded_rectangle((40, 1560, 360, 1610), 16, fill=(20, 24, 50, 230), outline=INK, width=4); d.rounded_rectangle((48, 1568, 260, 1602), 12, fill='#2fd8f0')
    d.text((200, 1530), 'NITRO KOPI', font=F(24), fill='#ffffff', anchor='mm')

def layar_judul():
    im = Image.new('RGBA', (W, H)); jalan(im, malam=True); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, H), fill=None)
    d.text((W/2, 260), 'KOTA', font=F(150), fill='#ffe14a', anchor='mm', stroke_width=12, stroke_fill=INK)
    d.text((W/2, 400), 'SIKEPO', font=F(150), fill='#e8453c', anchor='mm', stroke_width=12, stroke_fill=INK)
    d.text((W/2, 500), 'BALAP KELILING KOTA - 6 PEMBALAP', font=F(30), fill='#ffffff', anchor='mm', stroke_width=5, stroke_fill=INK)
    m = mobil('#e8453c', 560); im.alpha_composite(m, (W//2 - 280, 1150))
    im.alpha_composite(sprite('udin', 1, 260, 1, 'melambai'), (60, 1180))
    d.rounded_rectangle((240, 1520, 840, 1640), 30, fill='#2fae5f', outline=INK, width=7); d.text((W/2, 1580), 'MULAI BALAP', font=F(56), fill='#fff', anchor='mm')
    for i, t in enumerate(['GARASI', 'SIRKUIT', 'REKOR']):
        x = 60 + i * 330; d.rounded_rectangle((x, 1680, x + 300, 1780), 24, fill='#24306a', outline=INK, width=5); d.text((x + 150, 1730), t, font=F(32), fill='#fff', anchor='mm')
    return im

def layar_balap():
    im = Image.new('RGBA', (W, H)); jalan(im); d = ImageDraw.Draw(im)
    for col, x, y, s in [('#2f7de1', 600, 900, 140), ('#ffc020', 330, 960, 190), ('#2fae5f', 520, 820, 90), ('#9b59d0', 420, 790, 70), ('#f4f4f4', 640, 770, 60)]: im.alpha_composite(mobil(col, s), (x, y))
    im.alpha_composite(mobil('#e8453c', 440), (W//2 - 220, 1290))
    # api nitro
    for i in range(6): d.polygon([(470 + i*20, 1530), (480 + i*20, 1600 + (i % 3)*20), (490 + i*20, 1530)], fill='#2fd8f0' if i % 2 else '#ffffff')
    hud_balap(im, d)
    # kontrol HP
    for x, t in [(60, '<'), (230, '>')]:
        d.rounded_rectangle((x, 1680, x + 150, 1830), 30, fill=(20, 24, 50, 200), outline=INK, width=5); d.text((x + 75, 1755), t, font=F(70), fill='#fff', anchor='mm')
    d.rounded_rectangle((680, 1680, 840, 1830), 30, fill=(232, 69, 60, 200), outline=INK, width=5); d.text((760, 1755), 'REM', font=F(34), fill='#fff', anchor='mm')
    d.rounded_rectangle((860, 1680, 1030, 1830), 30, fill=(47, 216, 240, 220), outline=INK, width=5); d.text((945, 1755), 'NOS', font=F(38), fill=INK, anchor='mm')
    return im

def layar_garasi():
    im = Image.new('RGBA', (W, H), '#24306a'); d = ImageDraw.Draw(im)
    for y in range(900, 1300, 40): d.line((0, y, W, y), fill='#2c3878', width=2)
    d.rectangle((0, 1180, W, 1300), fill='#3a3f58')
    d.text((W/2, 150), 'GARASI', font=F(80), fill='#ffe14a', anchor='mm', stroke_width=8, stroke_fill=INK)
    d.rounded_rectangle((40, 220, 1040, 300), 20, fill='#141e48'); d.ellipse((60, 235, 110, 285), fill='#ffc020', outline=INK, width=3)
    d.text((130, 260), '12.480 UDINAR', font=F(36), fill='#fff', anchor='lm')
    im.alpha_composite(mobil('#e8453c', 760, belakang=False), (160, 800))
    d.text((W/2, 400), '< KANCIL MERAH 07 >', font=F(46), fill='#ffffff', anchor='mm')
    im.alpha_composite(sprite('pekerja', 3, 260, 1, 'palu', flip=True), (840, 950))
    for i, (n, v, c) in enumerate([('MESIN', 4, '1.200'), ('BAN', 3, '800'), ('NITRO KOPI', 2, '1.500'), ('BODI', 5, 'MAKS')]):
        y = 1340 + i * 130; d.rounded_rectangle((40, y, 1040, y + 110), 22, fill='#f6eede', outline=INK, width=5)
        d.text((80, y + 55), n, font=F(34), fill=INK, anchor='lm')
        for k in range(6): d.rectangle((420 + k * 54, y + 35, 462 + k * 54, y + 75), fill='#2fae5f' if k < v else '#d0c8b8', outline=INK, width=3)
        d.rounded_rectangle((780, y + 20, 1010, y + 90), 18, fill='#2f7de1' if c != 'MAKS' else '#9a9aa8', outline=INK, width=4); d.text((895, y + 55), c, font=F(32), fill='#fff', anchor='mm')
    return im

def layar_finis():
    im = Image.new('RGBA', (W, H), '#141e48'); d = ImageDraw.Draw(im)
    r = random.Random(5)
    for _ in range(120): x, y = r.random()*W, r.random()*900; d.rectangle((x, y, x+16, y+10), fill=r.choice(['#e8453c', '#ffc020', '#2f7de1', '#2fae5f', '#fff']))
    d.text((W/2, 170), 'FINIS!', font=F(130), fill='#ffe14a', anchor='mm', stroke_width=12, stroke_fill=INK)
    for x, h, c, p, j in [(380, 330, '#ffc020', '1', 'warga'), (110, 250, '#c8ccd2', '2', 'udin'), (650, 190, '#d88a4a', '3', 'polisi')]:
        d.rectangle((x, 900 - h, x + 280, 900), fill=c, outline=INK, width=6); d.text((x + 140, 900 - h + 60), p, font=F(80), fill=INK, anchor='mm')
        im.alpha_composite(sprite(j, int(p) + 4, 220, 1, 'sorak'), (x + 75, 900 - h - 225))
    d.rounded_rectangle((40, 960, 1040, 1580), 26, fill='#f6eede', outline=INK, width=6)
    d.text((W/2, 1010), 'HASIL BALAPAN (6 PEMBALAP)', font=F(36), fill=INK, anchor='mm')
    for i, (n, t) in enumerate([('KAMU', '1:58.21'), ('CPU UDIN', '2:01.04'), ('CPU POLISI', '2:03.77'), ('CPU DAMKAR', '2:05.90'), ('CPU KASIR', '2:09.12'), ('CPU PETANI', '2:12.40')]):
        y = 1050 + i * 86; d.rounded_rectangle((70, y, 1010, y + 74), 18, fill='#ffe14a' if n == 'KAMU' else '#ffffff', outline=INK, width=3)
        d.text((110, y + 37), f'{i+1}. {n}', font=F(32), fill=INK, anchor='lm'); d.text((970, y + 37), t, font=F(32), fill='#2a6fd8', anchor='rm')
    d.text((W/2, 1630), '+350 UDINAR', font=F(56), fill='#ffc020', anchor='mm', stroke_width=6, stroke_fill=INK)
    for i, t in enumerate(['ULANGI', 'LANJUT']):
        x = 80 + i * 480; d.rounded_rectangle((x, 1700, x + 440, 1820), 30, fill=['#24306a', '#2fae5f'][i], outline=INK, width=6); d.text((x + 220, 1760), t, font=F(48), fill='#fff', anchor='mm')
    return im

def layar_desktop():
    w, h = 1920, 1080; im = Image.new('RGBA', (w, h)); b = layar_balap().crop((0, 600, 1080, 1220)).resize((1920, 1102), Image.NEAREST)
    im.alpha_composite(b.crop((0, 0, w, h))); d = ImageDraw.Draw(im)
    im.alpha_composite(mobil('#e8453c', 520), (700, 720))
    d.rounded_rectangle((40, 40, 420, 210), 22, fill=(20, 24, 50, 220), outline=INK, width=5); d.text((70, 80), 'POSISI', font=F(28), fill='#9fb0ff'); d.text((70, 115), '2/6', font=F(76), fill='#ffe14a')
    d.rounded_rectangle((1500, 40, 1880, 210), 22, fill=(20, 24, 50, 220), outline=INK, width=5); d.text((1530, 80), 'PUTARAN', font=F(28), fill='#9fb0ff'); d.text((1530, 115), '2/3', font=F(76), fill='#fff')
    d.rounded_rectangle((760, 40, 1160, 120), 20, fill=(20, 24, 50, 220), outline=INK, width=5); d.text((960, 80), '01:24.36', font=F(44), fill='#fff', anchor='mm')
    d.rounded_rectangle((40, 900, 760, 1040), 22, fill=(20, 24, 50, 210), outline=INK, width=4)
    d.text((70, 940), 'KEYBOARD:  < >  BELOK   ^  GAS   v  REM', font=F(26), fill='#fff'); d.text((70, 990), 'SPASI  NITRO KOPI     P  JEDA', font=F(26), fill='#ffe14a')
    d.ellipse((1620, 780, 1880, 1040), fill=(20, 24, 50, 230), outline=INK, width=6); d.text((1750, 900), '187', font=F(60), fill='#fff', anchor='mm'); d.text((1750, 960), 'KM/J', font=F(22), fill='#9fb0ff', anchor='mm')
    return im

if __name__ == '__main__':
    L = [layar_judul(), layar_balap(), layar_garasi(), layar_finis()]
    S = .42; pw, ph = int(W*S), int(H*S); dw = pw*4 + 30*3
    o = Image.new('RGB', (dw + 60, 120 + ph + 70 + int(1080*dw/1920*.62) + 110), '#101428'); d = ImageDraw.Draw(o)
    d.text((30, 60), 'MOODBOARD - KOTA SIKEPO: BALAP KOTA (kotasikepo.com)', font=F(36), fill='#ffe14a', anchor='lm')
    for i, (im, cap) in enumerate(zip(L, ['1. LAYAR JUDUL', '2. BALAPAN (HP)', '3. GARASI & UPGRADE', '4. FINIS & PERINGKAT'])):
        x = 30 + i*(pw + 30); o.paste(im.convert('RGB').resize((pw, ph)), (x, 110)); d.text((x + pw/2, 110 + ph + 30), cap, font=F(24), fill='#fff', anchor='mm')
    dk = layar_desktop().convert('RGB'); dh = int(1080*dw/1920*.62); dk = dk.resize((int(dw*.62), dh))
    y0 = 110 + ph + 70; o.paste(dk, (30, y0)); d.text((30 + dk.width + 40, y0 + 40), '5. VERSI DESKTOP', font=F(30), fill='#fff')
    for j, t in enumerate(['Layar lebar, main pakai keyboard', 'Sirkuit lewat jalan Kota Sikepo', '6 pembalap: kamu + 5 komputer', 'Main sendiri, gratis, tanpa login', 'Udinar untuk upgrade, tanpa uang asli', 'Mobil & kota digambar lewat kode']):
        d.text((30 + dk.width + 40, y0 + 110 + j*52), '- ' + t, font=F(22), fill='#cfd6ff')
    out = os.path.join(D, '..', 'desain', 'moodboard_balap_kota.png'); o.save(out); print(os.path.abspath(out))
