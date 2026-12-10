# Renderer video Day (1080x1920, 30fps) — latar dari screenshot website, karakter & gedung dari kode.
# Pakai: python3 render_day.py day16   -> hasil/day16_raw.mp4 (tanpa audio), lalu mix.py & export_reels.sh
import sys, json, math, random, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from warga_sprite import sprite
import gedung

D = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1080, 1920, 30
FONT = os.path.join(D, 'font', 'Silkscreen-Regular.ttf')
def F(n): return ImageFont.truetype(FONT, n)
SAFE_TOP, SUB_Y = 230, 1390   # judul mulai di bawah 230, subtitle di 1390 (di atas area tombol TikTok)

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def pop(t, t0, d=.25):
    x = (t - t0) / d
    return 0 if x <= 0 else ease(x) * 1.15 if x < 1 else 1.15 - .15 * min(1, (x - 1) * 2)

_bg = {}
def latar(n, t, z0=1.0, z1=1.08, gelap=0, blur=0):
    if n not in _bg: _bg[n] = Image.open(os.path.join(D, 'bg', f'bg_{n}.png')).convert('RGB')
    im = _bg[n]; z = z0 + (z1 - z0) * t
    w, h = int(W / z), int(H / z); x = (im.width - w) // 2; y = (im.height - h) // 2
    f = im.crop((x, y, x + w, y + h)).resize((W, H), Image.BILINEAR)
    if blur: f = f.filter(ImageFilter.GaussianBlur(blur))
    if gelap: f = ImageEnhance.Brightness(f).enhance(1 - gelap)
    return f.convert('RGBA')

def teks(im, s, xy, size, fill='#ffffff', stroke=8, anchor='mm', sc=1.0, stroke_fill='#1c1624'):
    if sc <= 0.01: return
    f = F(max(8, int(size * sc))); ImageDraw.Draw(im).text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=max(2, int(stroke * sc)), stroke_fill=stroke_fill)

def kartu(im, x, y, w, h, fill=(255, 255, 255, 235), border='#1c1624', r=18):
    ImageDraw.Draw(im).rounded_rectangle((x, y, x + w, y + h), r, fill=fill, outline=border, width=6)

def tempel(im, spr, cx, by, a=1.0):
    if a < 1: spr = spr.copy(); spr.putalpha(spr.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(spr, (int(cx - spr.width / 2), int(by - spr.height)))

def subtitle(im, t, words):
    # potong per 3-4 kata, tampil di SUB_Y
    grp = []; cur = []
    for w_ in words:
        if w_['text'].startswith('['): continue
        cur.append(w_)
        if len(cur) >= 4 or w_['text'][-1] in '.!?,:': grp.append(cur); cur = []
    if cur: grp.append(cur)
    for g in grp:
        if g[0]['start'] - .05 <= t <= g[-1]['end'] + .25:
            s = ' '.join(w_['text'] for w_ in g).upper().replace('...', '…')
            f = F(54); y = SUB_Y
            while f.getlength(s) > 900 and f.size > 34: f = F(f.size - 2)
            d = ImageDraw.Draw(im); x = W / 2 - f.getlength(s) / 2
            for w_ in g:
                ww = w_['text'].upper().replace('...', '…') + ' '
                on = w_['start'] <= t
                d.text((x, y), ww, font=f, fill='#ffe14a' if on else '#ffffff', anchor='lm', stroke_width=7, stroke_fill='#1c1624'); x += f.getlength(ww)
            return

def debu(im, t, cx, cy, n=14, seed=1):
    r = random.Random(seed + int(t * 8)); d = ImageDraw.Draw(im)
    for i in range(n):
        a = r.random() * 6.28; rr = 40 + r.random() * 220; s = 10 + r.random() * 26
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr * .45
        d.rectangle((x, y, x + s, y + s), fill=(214, 200, 170, 170))

def konfeti(im, t, t0, seed=3):
    if t < t0: return
    r = random.Random(seed); d = ImageDraw.Draw(im); k = t - t0
    for i in range(90):
        x = r.random() * W; v = 300 + r.random() * 500; y = -60 + v * k + 60 * math.sin(k * 3 + i)
        if y > H: continue
        c = r.choice(['#d8302a', '#f4f4f4', '#ffd84a', '#2f7de1', '#2fae5f'])
        d.rectangle((x, y, x + 16, y + 10), fill=c)

# ---------------------------------------------------------------- DAY 16
def day16(t, words):
    T = lambda s: next(w_['start'] for w_ in words if w_['text'].startswith(s))
    im = None
    if t < 5.2:  # HOOK
        im = latar('d', t / 5.2, 1.0, 1.12)
        sc = ease(t / .35); teks(im, 'DAY 16', (W / 2, 330), 150, '#ffe14a', 12, sc=sc)
        n = int(3890 * ease((t - 1.3) / 3.2)) if t > 1.3 else 0
        if t > 1.2:
            kartu(im, 190, 440, 700, 130); teks(im, f'{n:,}'.replace(',', '.') + ' WARGA', (W / 2, 505), 66, '#1c1624', 0)
        tempel(im, sprite('udin', 1, 560, int(t * 6), 'bicara' if t < 4 else 'sorak'), W / 2, 1330)
    elif t < 11.3:  # HASIL POLLING
        im = latar('c', (t - 5.2) / 6, 1.1, 1.0, gelap=.35, blur=3)
        teks(im, 'HASIL POLLING', (W / 2, 300), 84, '#ffffff', 10, sc=ease((t - 5.2) / .3))
        opsi = [('A', 'KANTOR KELURAHAN', 2), ('B', 'MARKAS TNI AL', 5), ('C', 'LAPANGAN GOLF', 0)]
        for i, (k, nm, v) in enumerate(opsi):
            t0 = 5.6 + i * .25; a = ease((t - t0) / .3)
            if a <= 0: continue
            y = 420 + i * 190; win = k == 'B' and t > 7.8
            kartu(im, 90, y, 900, 150, fill=(255, 225, 74, 245) if win else (255, 255, 255, 235))
            teks(im, f'{k}. {nm}', (130, y + 50), 46, '#1c1624', 0, 'lm')
            bw = int(720 * v / 5 * ease((t - 6.2) / 1.6)); ImageDraw.Draw(im).rectangle((130, y + 92, 130 + max(bw, 8), y + 124), fill='#2f7de1' if not win else '#d8302a')
            teks(im, f'{int(v * ease((t - 6.2) / 1.6))}', (900, y + 108), 44, '#1c1624', 0)
        if t > 7.9: teks(im, 'MENANG!', (W / 2, 1080), 110, '#ffe14a', 12, sc=pop(t, 7.9))
        tempel(im, sprite('udin', 1, 300, int(t * 6), 'sorak' if t > 7.9 else 'bicara'), 200, 1340)
    elif t < 14.1:  # GOTONG ROYONG BANGUN
        k = (t - 11.3) / 2.8
        im = latar('b', k, 1.0, 1.05)
        g = gedung.markas_tni_al(.15 + .75 * ease(k)); g = g.resize((int(g.width * 1.45), int(g.height * 1.45)), Image.NEAREST)
        tempel(im, g, W / 2, 1180)
        debu(im, t, W / 2, 1050)
        for i, (x, y) in enumerate([(170, 1250), (390, 1320), (690, 1320), (910, 1250), (540, 1360)]):
            tempel(im, sprite('pekerja', 10 + i, 230, int(t * 8) + i, 'palu', flip=x > W / 2), x, y)
        teks(im, 'GOTONG ROYONG!', (W / 2, 300), 80, '#ffe14a', 10)
        teks(im, f'{int(k * 100)}%', (W / 2, 400), 60, '#ffffff', 8)
    elif t < 18.6:  # REVEAL
        k = (t - 14.1) / 4.5
        im = latar('b', k, 1.05, 1.0)
        g = gedung.markas_tni_al(1); g = g.resize((int(g.width * 1.45), int(g.height * 1.45)), Image.NEAREST)
        tempel(im, g, W / 2, 1180)
        if t < 14.45: ov = Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (1 - (t - 14.1) / .35)))); im.alpha_composite(ov)
        konfeti(im, t, 14.2)
        teks(im, 'MARKAS TNI AL', (W / 2, 300), 92, '#ffffff', 12, sc=pop(t, 14.5), stroke_fill='#1f2f6e')
        teks(im, 'SIKEPO', (W / 2, 410), 92, '#ffe14a', 12, sc=pop(t, 15.8), stroke_fill='#1f2f6e')
        hp = 'hormat' if t > 16.9 else 'sorak'
        tempel(im, sprite('udin', 1, 300, int(t * 6), hp), 170, 1350)
        for i, x in enumerate([780, 930]): tempel(im, sprite('tni_al', 20 + i, 280, int(t * 6), 'hormat' if t > 17.9 else 'idle', flip=True), x, 1350)
        if t > 17.95: teks(im, 'GRAK!', (W / 2, 1250), 90, '#d8302a', 10, sc=pop(t, 17.95))
    elif t < 25.0:  # PELANTIKAN
        im = latar('b', (t - 18.6) / 6.4, 1.15, 1.2, gelap=.15)
        g = gedung.markas_tni_al(1); g = g.resize((int(g.width * 1.1), int(g.height * 1.1)), Image.NEAREST)
        tempel(im, g, W / 2, 900, .9)
        teks(im, 'PELANTIKAN ANGGOTA', (W / 2, 290), 70, '#ffffff', 10, stroke_fill='#1f2f6e')
        org = [('KAPTEN', '@fanzzyek', T('kapten')), ('ANGGOTA', '@dull7280', T('dull')), ('ANGGOTA', '@pett_stecu1', T('pett')), ('ANGGOTA', '@user28782455163', T('user'))]
        for i, (jb, nm, t0) in enumerate(org):
            x = 160 + i * 220; a = ease((t - t0 + .2) / .3)
            if a <= 0: continue
            tempel(im, sprite('tni_al', 30 + i, 300, int(t * 6), 'hormat' if t > t0 + .4 else 'jalan'), x, 1330 - (1 - a) * 60, a)
            kartu(im, x - 125, 840 if i % 2 == 0 else 700, 250, 110, fill=(255, 225, 74, 240) if i == 0 else (255, 255, 255, 235))
            yy = 840 if i % 2 == 0 else 700
            teks(im, jb, (x, yy + 32), 30, '#1f2f6e', 0)
            f = 26 if len(nm) < 13 else 18
            teks(im, nm, (x, yy + 76), f, '#1c1624', 0)
    elif t < 31.4:  # WARGA BARU
        im = latar('a', (t - 25) / 6.4, 1.0, 1.08, gelap=.25, blur=2)
        teks(im, 'WARGA RESMI BARU', (W / 2, 290), 70, '#ffe14a', 10)
        ls = [('@zlfdhli.zein7', '"kaga dimasukin" -> MASUK!', T('Zul')), ('@wilonasandrinaputri', 'warga baru', T('Wilona')), ('@branzzz109', 'nama: GIBRAN', T('Gibran'))]
        for i, (nm, ket, t0) in enumerate(ls):
            a = ease((t - t0) / .3)
            if a <= 0: continue
            y = 400 + i * 170; x = 90 - (1 - a) * 1000
            kartu(im, x, y, 900, 140); teks(im, nm, (x + 40, y + 48), 42, '#1c1624', 0, 'lm'); teks(im, ket, (x + 40, y + 104), 32, '#2a6fd8', 0, 'lm')
            ImageDraw.Draw(im).text((x + 830, y + 70), 'OK', font=F(44), fill='#2fae5f', anchor='mm')
        tempel(im, sprite('udin', 1, 340, int(t * 6), 'tertawa'), 230, 1340)
        for i, x in enumerate([560, 740, 920]):
            if t > ls[i][2]: tempel(im, sprite('warga', 41 + i * 7, 280, int(t * 6) + i, 'melambai', flip=True), x, 1340)
    elif t < 35.9:  # IMZ MAU JADI LURAH
        im = latar('c', (t - 31.4) / 4.5, 1.2, 1.25, gelap=.1)
        kartu(im, 90, 300, 900, 200); teks(im, '@imzzxc17', (W / 2, 360), 56, '#1c1624', 0); teks(im, 'MAU JADI LURAH (LAGI)', (W / 2, 440), 40, '#d8302a', 0)
        if t > 33.4:
            kartu(im, 210, 560, 660, 120, fill=(255, 240, 240, 240), border='#d8302a'); teks(im, 'KANTOR LURAH: BELUM ADA', (W / 2, 620), 34, '#d8302a', 0, sc=pop(t, 33.4))
        tempel(im, sprite('warga', 77, 360, int(t * 6), 'melambai'), 720, 1340)
        tempel(im, sprite('udin', 1, 360, int(t * 6), 'mikir' if t < 33.4 else 'facepalm'), 330, 1340)
    else:  # POLLING BESOK + CTA
        im = latar('d', (t - 35.9) / 8, 1.12, 1.0, gelap=.3, blur=2)
        teks(im, 'BESOK BANGUN APA?', (W / 2, 290), 72, '#ffe14a', 10, sc=pop(t, 35.95))
        for i, (k, nm, kw) in enumerate([('A', 'KANTOR KELURAHAN', 'A,'), ('B', 'LAPANGAN GOLF', 'B,'), ('C', 'PELABUHAN KAPAL', 'C,')]):
            t0 = T(kw); a = ease((t - t0) / .25)
            if a <= 0: continue
            y = 400 + i * 165; x = 90 + (1 - a) * 1000
            kartu(im, x, y, 900, 135, fill=(255, 225, 74, 245) if t0 <= t < t0 + 1.4 else (255, 255, 255, 235)); teks(im, f'{k}. {nm}', (x + 50, y + 68), 50, '#1c1624', 0, 'lm')
        if t > 41.6:
            teks(im, 'KOMEN DI BAWAH!', (W / 2, 1000), 76, '#ffffff', 10, sc=pop(t, 41.6))
            teks(im, 'kotasikepo.com', (W / 2, 1100), 48, '#ffe14a', 8)
        tempel(im, sprite('udin', 1, 300, int(t * 6), 'bicara' if t < 42.9 else 'melambai'), W / 2, 1340)
    subtitle(im, t, words)
    return im.convert('RGB')

SCENES = {'day16': (day16, 44.2)}

if __name__ == '__main__':
    name = sys.argv[1]; fn, dur = SCENES[name]
    words = json.load(open(os.path.join(D, 'audio', f'{name}_words.json')))
    os.makedirs(os.path.join(D, 'hasil'), exist_ok=True)
    if len(sys.argv) > 2:  # preview frame: python3 render_day.py day16 12.5 out.png
        fn(float(sys.argv[2]), words).save(sys.argv[3]); sys.exit()
    out = os.path.join(D, 'hasil', f'{name}_raw.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(fn(i / FPS, words).tobytes())
    p.stdin.close(); p.wait(); print(out)
