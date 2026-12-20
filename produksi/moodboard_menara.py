# Moodboard game "Menara Udin" — semua digambar lewat kode (gaya piksel Sikepo).
import os, random
from PIL import Image, ImageDraw, ImageFont
from warga_sprite import sprite
D = os.path.dirname(os.path.abspath(__file__)); FONT = os.path.join(D, 'font', 'Silkscreen-Regular.ttf')
def F(n): return ImageFont.truetype(FONT, n)
W, H = 1080, 1920; INK = '#1c1624'

ROOMS = {  # nama, warna dinding, job, warna aksen
    'warung': ('WARUNG MADURA', '#f3e3b8', 'kasir', '#2fae5f'),
    'kopdes': ('KOPDES', '#e8f0d8', 'warga', '#c8302a'),
    'polisi': ('POS POLISI', '#d8e2f2', 'polisi', '#2a3a6e'),
    'damkar': ('DAMKAR', '#f6dcd2', 'damkar', '#d8302a'),
    'tni': ('MARKAS TNI AL', '#e4ecf6', 'tni_al', '#1f2f6e'),
    'kelas': ('RUANG KELAS', '#f2ead6', 'guru', '#2a6fd8'),
    'klinik': ('KLINIK', '#eef6f6', 'dokter', '#2fae5f'),
    'mart': ('SIKEPO MART', '#f6eede', 'kasir', '#ff7a1a'),
    'genset': ('GENSET', '#5a5f6e', 'pekerja', '#ffc020'),
    'pompa': ('POMPA AIR', '#4e6070', 'pekerja', '#2f9de1'),
}

def ruang(d, im, x, y, w, h, key, lv, seed, income):
    nm, wall, job, acc = ROOMS[key]; r = random.Random(seed)
    d.rectangle((x, y, x + w, y + h), fill=wall)
    d.rectangle((x, y + h - 18, x + w, y + h), fill='#b89a72')  # lantai kayu
    for i in range(x, x + w, 40): d.line((i, y + h - 18, i, y + h), fill='#a08460', width=2)
    # perabot
    if key in ('warung', 'mart', 'kopdes'):
        for i in range(3):
            sx = x + 20 + i * (w - 40) // 3; d.rectangle((sx, y + 40, sx + (w - 80) // 3, y + h - 50), fill='#9a6a3a')
            for j in range(3):
                for k in range(4): d.rectangle((sx + 6 + k * 18, y + 48 + j * 26, sx + 18 + k * 18, y + 64 + j * 26), fill=r.choice(['#d8302a', '#ffd84a', '#2f7de1', '#2fae5f', '#ff7a1a']))
    elif key in ('genset', 'pompa'):
        for i in range(2):
            sx = x + 30 + i * (w // 2); d.rectangle((sx, y + 60, sx + w // 2 - 60, y + h - 20), fill='#ffc020' if key == 'genset' else '#2f9de1')
            d.rectangle((sx + 10, y + 75, sx + 50, y + 100), fill=INK)
    else:
        for i in range(max(1, w // 200)):
            sx = x + 40 + i * 200; d.rectangle((sx, y + h - 70, sx + 110, y + h - 52), fill='#8a5a30'); d.rectangle((sx + 20, y + h - 105, sx + 70, y + h - 72), fill='#3a4258')
        d.rectangle((x + w - 90, y + 30, x + w - 30, y + 80), fill='#88c8f0')  # jendela
    d.rectangle((x + 10, y + 8, x + 10 + F(18).getlength(nm) + 20, y + 34), fill=acc)
    d.text((x + 20, y + 11), nm, font=F(18), fill='#ffffff')
    d.rounded_rectangle((x + w - 66, y + 8, x + w - 10, y + 34), 6, fill=INK); d.text((x + w - 38, y + 21), f'LV{lv}', font=F(16), fill='#ffe14a', anchor='mm')
    for i in range(lv + 1):
        im.alpha_composite(sprite(job, seed + i, 96, i, ['idle', 'jalan', 'bicara', 'palu'][i % 4] if job == 'pekerja' else ['idle', 'jalan', 'bicara'][i % 3], flip=i % 2 == 1), (x + 30 + i * (w - 80) // (lv + 1), y + h - 112))
    t = f'+{income}/m'; tw = F(18).getlength(t) + 36
    d.rounded_rectangle((x + w - tw - 10, y + 40, x + w - 10, y + 68), 14, fill='#ffffff', outline=INK, width=3)
    d.ellipse((x + w - tw - 4, y + 45, x + w - tw + 14, y + 63), fill='#ffc020', outline=INK, width=2); d.text((x + w - tw + 20, y + 54), t, font=F(18), fill=INK, anchor='lm')

def hud(d):
    d.rectangle((0, 0, W, 150), fill='#1f2f6e')
    for i, (ico, val, col) in enumerate([('U', '12.480', '#ffc020'), ('W', '38', '#2fae5f'), ('L', '9', '#88c8f0')]):
        x = 30 + i * 345; d.rounded_rectangle((x, 60, x + 320, 130), 18, fill='#141e48')
        d.ellipse((x + 10, 70, x + 60, 120), fill=col, outline=INK, width=3); d.text((x + 35, 95), ico, font=F(28), fill=INK, anchor='mm')
        d.text((x + 80, 95), val, font=F(36), fill='#ffffff', anchor='lm')
    d.text((W / 2, 30), 'MENARA UDIN', font=F(30), fill='#ffe14a', anchor='mm')

def nav(d, aktif=0):
    d.rectangle((0, H - 190, W, H), fill='#141e48')
    for i, nm in enumerate(['BANGUN', 'RUANGAN', 'RISET', 'TUGAS']):
        x = 40 + i * 255; c = '#2f7de1' if i == aktif else '#24306a'
        d.rounded_rectangle((x, H - 175, x + 235, H - 40), 22, fill=c)
        ic = ['#ffc020', '#e8453c', '#2fae5f', '#f4f4f4'][i]; d.rectangle((x + 92, H - 160, x + 142, H - 110), fill=ic, outline=INK, width=4)
        d.text((x + 117, H - 75), nm, font=F(26), fill='#ffffff', anchor='mm')
    d.ellipse((W - 90, H - 185, W - 50, H - 145), fill='#e8453c'); d.text((W - 70, H - 165), '2', font=F(22), fill='#fff', anchor='mm')

def layar_menara():
    im = Image.new('RGBA', (W, H), '#8fd0f4'); d = ImageDraw.Draw(im)
    for i in range(6): d.rectangle((i * 190, 380 + (i % 3) * 60, i * 190 + 150, 1500), fill='#a8dcf6')  # gedung jauh
    X0, X1, FH = 90, 990, 190
    # derek & lantai sedang dibangun
    d.rectangle((X0, 300, X1, 490), outline='#d86a2a', width=8)
    for i in range(X0, X1, 90): d.line((i, 300, i + 90, 490), fill='#d86a2a', width=5)
    d.rectangle((760, 170, 776, 300), fill='#ffc020'); d.rectangle((560, 170, 990, 186), fill='#ffc020'); d.line((620, 186, 620, 250), fill=INK, width=3)
    d.rectangle((600, 250, 640, 275), fill='#8a8a92')
    d.rounded_rectangle((330, 365, 750, 425), 30, fill='#ffffff', outline=INK, width=4); d.text((540, 395), 'LANTAI 10 - 0:42', font=F(26), fill=INK, anchor='mm')
    lay = [[('tni', 2, 900, 48)], [('kelas', 1, 450, 22), ('klinik', 2, 450, 30)], [('warung', 3, 600, 64), ('polisi', 1, 300, 18)],
           [('kopdes', 2, 450, 36), ('mart', 1, 450, 26)], [('damkar', 2, 900, 40)], [('genset', 1, 450, 0), ('pompa', 1, 450, 0)]]
    y = 490
    for f, row in enumerate(lay):
        x = X0
        for k, (key, lv, w, inc) in enumerate(row):
            ruang(d, im, x, y, w, FH - 10, key, lv, f * 10 + k, inc if inc else 0) if inc else ruang(d, im, x, y, w, FH - 10, key, lv, f * 10 + k, '5 PWR')
            x += w
        d.rectangle((X0 - 12, y + FH - 10, X1 + 12, y + FH), fill='#3a3a48')
        d.text((X0 - 50, y + FH / 2), str(9 - f) if f < 5 else 'B', font=F(26), fill=INK, anchor='mm')
        y += FH
    d.rectangle((X0 - 12, 490, X0, y), fill='#3a3a48'); d.rectangle((X1, 490, X1 + 12, y), fill='#3a3a48')
    hud(d)
    # tombol + lantai
    d.ellipse((W - 150, 1480, W - 50, 1580), fill='#2fae5f', outline=INK, width=6); d.text((W - 100, 1530), '+', font=F(60), fill='#fff', anchor='mm')
    nav(d, 0); return im

def layar_katalog():
    im = Image.new('RGBA', (W, H), '#24306a'); d = ImageDraw.Draw(im); hud(d)
    d.text((W / 2, 205), 'PILIH RUANGAN', font=F(44), fill='#ffffff', anchor='mm')
    for i, t in enumerate(['SEMUA', 'USAHA', 'KOTA', 'BASEMENT']):
        d.rounded_rectangle((40 + i * 252, 250, 270 + i * 252, 310), 20, fill='#2f7de1' if i == 0 else '#141e48'); d.text((155 + i * 252, 280), t, font=F(24), fill='#fff', anchor='mm')
    items = [('warung', 'WARUNG MADURA', '+20/m', '350', 'kasir'), ('kopdes', 'KOPDES', '+16/m', '300', 'warga'), ('polisi', 'POS POLISI', 'AMAN +10%', '800', 'polisi'),
             ('damkar', 'DAMKAR', 'AMAN +10%', '900', 'damkar'), ('tni', 'MARKAS TNI AL', '+40/m', '1.500', 'tni_al'), ('klinik', 'KLINIK', 'WARGA +2', '1.100', 'dokter')]
    for i, (k, nm, ef, hr, job) in enumerate(items):
        x = 40 + (i % 2) * 510; y = 340 + (i // 2) * 420
        d.rounded_rectangle((x, y, x + 490, y + 400), 24, fill='#f6eede', outline=INK, width=5)
        d.rounded_rectangle((x + 15, y + 15, x + 475, y + 200), 16, fill=ROOMS[k][1])
        im.alpha_composite(sprite(job, i + 3, 170, 0, 'melambai'), (x + 190, y + 25))
        d.text((x + 245, y + 235), nm, font=F(30), fill=INK, anchor='mm'); d.text((x + 245, y + 280), ef, font=F(26), fill='#2a6fd8', anchor='mm')
        d.rounded_rectangle((x + 60, y + 315, x + 430, y + 380), 20, fill='#2fae5f', outline=INK, width=4)
        d.ellipse((x + 100, y + 328, x + 140, y + 368), fill='#ffc020', outline=INK, width=3); d.text((x + 265, y + 348), hr, font=F(34), fill='#fff', anchor='mm')
    nav(d, 1); return im

def layar_upgrade():
    im = layar_menara(); ov = Image.new('RGBA', (W, H), (10, 10, 30, 150)); im.alpha_composite(ov); d = ImageDraw.Draw(im)
    d.rounded_rectangle((80, 620, 1000, 1360), 30, fill='#f6eede', outline=INK, width=6)
    d.text((W / 2, 690), 'WARUNG MADURA', font=F(46), fill=INK, anchor='mm'); d.text((W / 2, 745), 'LV 3  ->  LV 4', font=F(32), fill='#2a6fd8', anchor='mm')
    d.rounded_rectangle((130, 780, 950, 1010), 20, fill='#f3e3b8')
    for i in range(4): im.alpha_composite(sprite('kasir', 50 + i, 170, i, 'melambai' if i == 3 else 'idle'), (200 + i * 180, 810))
    for j, (a, b) in enumerate([('PENGHASILAN', '+64/m  ->  +90/m'), ('PEKERJA', '3  ->  4 WARGA'), ('WAKTU', '1:15 MENIT')]):
        d.text((150, 1055 + j * 55), a, font=F(28), fill=INK, anchor='lm'); d.text((930, 1055 + j * 55), b, font=F(28), fill='#2fae5f', anchor='rm')
    d.rounded_rectangle((170, 1230, 910, 1320), 28, fill='#2f7de1', outline=INK, width=5)
    d.ellipse((330, 1250, 380, 1300), fill='#ffc020', outline=INK, width=3); d.text((560, 1275), 'UPGRADE  2.400', font=F(38), fill='#fff', anchor='mm')
    return im

def layar_tugas():
    im = Image.new('RGBA', (W, H), '#24306a'); d = ImageDraw.Draw(im); hud(d)
    d.text((W / 2, 215), 'TUGAS HARIAN', font=F(44), fill='#ffffff', anchor='mm')
    im.alpha_composite(sprite('udin', 1, 300, 1, 'bicara'), (60, 270))
    d.rounded_rectangle((290, 300, 1030, 500), 24, fill='#fff', outline=INK, width=5)
    d.text((320, 350), 'WARGA! HARI INI KITA', font=F(30), fill=INK, anchor='lm'); d.text((320, 400), 'BANGUN 2 LANTAI LAGI!', font=F(30), fill=INK, anchor='lm'); d.text((320, 455), '- WALI KOTA UDIN', font=F(24), fill='#2a6fd8', anchor='lm')
    for i, (t, p, tot, hd) in enumerate([('BANGUN 2 LANTAI', 1, 2, '500'), ('UPGRADE 1 WARUNG', 1, 1, '300'), ('KUMPULKAN 5.000 UDINAR', 3200, 5000, '800'), ('UNDANG 1 TEMAN', 0, 1, '1.000')]):
        y = 620 + i * 230; done = p >= tot
        d.rounded_rectangle((40, y, 1040, y + 200), 24, fill='#f6eede', outline=INK, width=5)
        d.text((80, y + 50), t, font=F(34), fill=INK, anchor='lm')
        d.rounded_rectangle((80, y + 100, 700, y + 150), 16, fill='#d8d0c0'); d.rounded_rectangle((80, y + 100, 80 + int(620 * p / tot), y + 150), 16, fill='#2fae5f')
        d.text((390, y + 125), f'{p:,}/{tot:,}'.replace(',', '.'), font=F(24), fill=INK, anchor='mm')
        d.rounded_rectangle((740, y + 70, 1010, y + 160), 22, fill='#ffc020' if done else '#9a9aa8', outline=INK, width=4)
        d.text((875, y + 115), ('AMBIL ' if done else '') + hd, font=F(30), fill=INK, anchor='mm')
    nav(d, 3); return im

if __name__ == '__main__':
    L = [layar_menara(), layar_katalog(), layar_upgrade(), layar_tugas()]
    S = .5; o = Image.new('RGB', (int(W * S) * 4 + 150, int(H * S) + 200), '#101428'); d = ImageDraw.Draw(o)
    d.text((40, 60), 'MOODBOARD - MENARA UDIN (game kotasikepo.com)', font=F(44), fill='#ffe14a', anchor='lm')
    for i, (im, cap) in enumerate(zip(L, ['1. MENARA (tampak potong)', '2. PILIH RUANGAN', '3. UPGRADE RUANGAN', '4. TUGAS HARIAN'])):
        x = 30 + i * (int(W * S) + 30); o.paste(im.convert('RGB').resize((int(W * S), int(H * S))), (x, 130))
        d.text((x + W * S / 2, 130 + H * S + 35), cap, font=F(26), fill='#ffffff', anchor='mm')
    out = os.path.join(D, '..', 'desain', 'moodboard_menara_udin.png'); o.save(out); print(os.path.abspath(out))
