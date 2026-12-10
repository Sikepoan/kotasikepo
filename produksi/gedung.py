# Generator bangunan isometrik "Model B" (piksel tebal + outline gelap), digambar lewat kode.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os
FONT = os.path.join(os.path.dirname(__file__), 'font', 'Silkscreen-Regular.ttf')

def hx(c, k=1.0):
    c = c.lstrip('#'); r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(max(0, min(255, int(v * k))) for v in (r, g, b)) + (255,)

class Iso:
    """Kanvas resolusi rendah. Koordinat dunia (x ke kanan-bawah, y ke kiri-bawah, z ke atas)."""
    def __init__(s, W, H, ox, oy):
        s.im = Image.new('RGBA', (W, H)); s.d = ImageDraw.Draw(s.im); s.ox, s.oy = ox, oy
    def p(s, x, y, z=0): return (s.ox + x - y, s.oy + (x + y) / 2 - z)
    def poly(s, pts, col): s.d.polygon([s.p(*q) for q in pts], fill=col)
    def lantai(s, x, y, w, d, col, z=0):
        s.poly([(x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z)], hx(col))
    def kotak(s, x, y, z, w, d, h, col, top=None):
        s.poly([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], hx(col, .92))  # kiri (menghadap kamera kiri)
        s.poly([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], hx(col, .72))  # kanan
        s.poly([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], hx(top or col, 1.08))
    def panel_kiri(s, x, y, z, w, h, col):  # persegi di muka kiri (bidang y = konstan)
        s.poly([(x, y, z), (x + w, y, z), (x + w, y, z + h), (x, y, z + h)], hx(col))
    def panel_kanan(s, x, y, z, d, h, col):  # di muka kanan (bidang x = konstan)
        s.poly([(x, y, z), (x, y + d, z), (x, y + d, z + h), (x, y, z + h)], hx(col))
    def teks_kiri(s, txt, x, y, z, w, h, col, bg=None):
        """Teks miring di muka kiri; digambar resolusi penuh saat jadi()."""
        if bg: s.panel_kiri(x, y, z, w, h, bg)
        s.__dict__.setdefault('teks', []).append((txt, x, y, z, w, h, col))
    def jadi(s, skala=4):
        a = s.im.getchannel('A'); ring = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(3)), a)
        o = Image.new('RGBA', s.im.size, (28, 22, 30, 255)); o.putalpha(ring); im = Image.alpha_composite(o, s.im)
        im = im.resize((im.width * skala, im.height * skala), Image.NEAREST)
        for txt, x, y, z, w, h, col in getattr(s, 'teks', []):
            W, Hh = int(w * skala * .9), int(h * skala * .7)
            f = ImageFont.truetype(FONT, Hh); tw = int(f.getlength(txt))
            if tw > W: f = ImageFont.truetype(FONT, max(6, int(Hh * W / tw))); tw = int(f.getlength(txt))
            t = Image.new('RGBA', (tw + 4, Hh + 6)); ImageDraw.Draw(t).text((2, 0), txt, font=f, fill=hx(col))
            t = t.crop(t.getbbox()); u0 = x + (w - t.width / skala) / 2
            a, b = s.p(u0, y, z + h / 2); a, b = a * skala, b * skala - t.height / 2
            for u in range(t.width):
                im.alpha_composite(t.crop((u, 0, u + 1, t.height)), (int(a + u), int(b + u / 2)))
        return im.crop(im.getbbox())

def markas_tni_al(tahap=1.0):
    """tahap 0..1 = proses pembangunan (dipakai untuk animasi)."""
    g = Iso(200, 170, 100, 40)
    g.lantai(0, 0, 90, 70, '#9aa4ae')  # pelataran apel
    for i in range(0, 90, 10): g.lantai(i, 66, 5, 4, '#f4f4f4')
    H = int(44 * tahap)
    if H > 0:
        g.kotak(8, 6, 0, 62, 30, H, '#eef0f2', top='#2a3f7a')
        if tahap >= .5:
            for i in range(5): g.panel_kiri(13 + i * 11, 36, 8, 6, 8, '#6fa8dc')
            if tahap >= .75:
                for i in range(5): g.panel_kiri(13 + i * 11, 36, 24, 6, 8, '#6fa8dc')
            for j in range(2): g.panel_kanan(70, 11 + j * 13, 12, 7, 10, '#6fa8dc')
            g.kotak(8, 36, 0, 62, 1, 4, '#1f2f6e')  # list biru bawah
        if tahap >= 1:
            g.kotak(30, 36, 0, 18, 8, 18, '#e3e6ea', top='#1f2f6e'); g.panel_kiri(35, 44, 0, 8, 12, '#3a4a6a')  # teras pintu
            g.teks_kiri('MARKAS TNI AL', 10, 36, 34, 58, 8, '#ffffff', bg='#1f2f6e')
            g.kotak(8, 6, H, 62, 30, 3, '#1f2f6e')
            # tiang bendera + bendera merah putih
            g.kotak(84, 8, 0, 2, 2, 62, '#c8ccd2')
            g.poly([(86, 9, 62), (86, 23, 62), (86, 23, 57), (86, 9, 57)], hx('#d8302a'))
            g.poly([(86, 9, 57), (86, 23, 57), (86, 23, 52), (86, 9, 52)], hx('#f4f4f4'))
            # jangkar di lantai dekat pintu
            g.kotak(56, 50, 0, 10, 4, 2, '#5a6470'); g.kotak(60, 51, 2, 2, 2, 12, '#3a4250'); g.kotak(56, 51, 10, 10, 2, 2, '#3a4250')
            # meriam hias & pagar
            g.kotak(2, 50, 0, 12, 6, 6, '#4a5a3a'); g.kotak(14, 52, 4, 10, 2, 2, '#3a4430')
    return g.jadi()

if __name__ == '__main__':
    o = Image.new('RGBA', (4 * 380, 640), '#88aa66')
    for i, t in enumerate([.25, .5, .75, 1]):
        im = markas_tni_al(t).resize((380, 320), Image.NEAREST); o.alpha_composite(im, (i * 380, 160))
    o.alpha_composite(markas_tni_al(1).resize((570, 480), Image.NEAREST), (0, 0)) if False else None
    o.save('/tmp/claude-0/s/191777670686/scratchpad/markas_test.png'); markas_tni_al(1).save('/tmp/claude-0/s/191777670686/scratchpad/markas.png')
