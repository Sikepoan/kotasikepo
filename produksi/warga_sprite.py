# Sprite warga & Udin digambar lewat kode (44x64), kostum sesuai pekerjaan, pose sederhana.
import random
from PIL import Image, ImageDraw, ImageFilter, ImageChops

COST = {
    'warga': dict(shirt=None, pants=None),
    'udin': dict(shirt='#e6d3a3', pants='#7a5c3e', hat=('peci', '#1c1c24'), badge='#c8302a'),
    'polisi': dict(shirt='#2a3a6e', pants='#1c2440', hat=('cap', '#1c2440'), badge='#ffd84a'),
    'brimob': dict(shirt='#2a2e36', pants='#1c1c24', hat=('baret', '#3a2a5a'), badge='#ffd84a'),
    'damkar': dict(shirt='#22305a', pants='#22305a', hat=('helm', '#d8302a'), stripe='#f2e030'),
    'dokter': dict(shirt='#f4f4f4', pants='#5a8ac8', coat=1),
    'guru': dict(shirt='#b8955a', pants='#6a5030', badge='#2a6fd8'),
    'satpam': dict(shirt='#f2f2f2', pants='#1c2440', hat=('cap', '#1c2440'), badge='#c8302a'),
    'pekerja': dict(shirt='#2a6fd8', pants='#3a4258', hat=('helm', '#ffc020'), vest='#ff7a1a'),
    'petani': dict(shirt='#7a5a3a', pants='#3a3020', hat=('caping', '#d8b46a')),
    'kasir': dict(shirt='#d8302a', pants='#2a2a3a', hat=('cap', '#d8302a')),
    'bola_merah': dict(shirt='#d8302a', pants='#f4f4f4', stripe='#f4f4f4'),
    'bola_biru': dict(shirt='#2a5fc8', pants='#1c2440', stripe='#ffd84a'),
    'bola_kiper': dict(shirt='#f08a20', pants='#1c1c24'),
    'tni_al': dict(shirt='#f4f4f4', pants='#f4f4f4', hat=('pelaut', '#f4f4f4'), kerah='#1f2f6e', badge='#ffd84a'),
    'pelatih': dict(shirt='#1f2f6e', pants='#1f2f6e', hat=('cap', '#1f2f6e'), stripe='#f4f4f4'),
}
CIV = ['#e8453c', '#2f7de1', '#f2c230', '#2fae5f', '#9b59d0', '#ff8a2a', '#1fb5b0', '#e85ab0', '#8ac83a']
SKIN = ['#f0c090', '#e8a878', '#c88a58', '#a8704a']; HAIR = ['#2a1c14', '#4a3020', '#1c1c24', '#6a4a2a']

def sh(c, k):
    c = c.lstrip('#'); r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return (max(0, min(255, int(r * k))), max(0, min(255, int(g * k))), max(0, min(255, int(b * k))), 255)

def outline(im):
    a = im.getchannel('A'); ring = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(3)), a)
    o = Image.new('RGBA', im.size, (28, 22, 30, 255)); o.putalpha(ring); return Image.alpha_composite(o, im)

def warga(job='warga', seed=1, ph=0, pose='idle'):
    """pose: idle, jalan, sorak, melambai, facepalm, mikir, palu, bicara, tertawa, belakang"""
    r = random.Random(seed); c = COST.get(job, COST['warga'])
    female = r.random() < 0.45 and job != 'udin'
    shirt = c.get('shirt') or r.choice(CIV); pants = c.get('pants') or r.choice(['#3a4258', '#2a2a3a', '#5a3a1a', '#4a6a9a'])
    skin = '#e8a878' if job == 'udin' else r.choice(SKIN); hair = '#1c1c24' if job == 'udin' else r.choice(HAIR)
    hijab = female and job in ('warga', 'guru', 'dokter', 'kasir') and r.random() < 0.5
    im = Image.new('RGBA', (44, 64)); d = ImageDraw.Draw(im)
    def R(x, y, w, h, col): d.rectangle((x, y, x + w - 1, y + h - 1), fill=col if isinstance(col, tuple) else sh(col, 1))
    def box(x, y, w, h, col): R(x, y, w, h, sh(col, 1)); R(x, y, max(1, w // 4), h, sh(col, 1.15)); R(x + w - max(1, w // 4), y, max(1, w // 4), h, sh(col, .74))
    bob = [0, 1, 0, 1][ph & 3]; lk = [(0, 3), (1, 1), (3, 0), (1, 1)][ph & 3] if pose == 'jalan' else (0, 0)
    box(15, 44 - lk[0], 6, 13 + lk[0], pants); box(23, 44 - lk[1], 6, 13 + lk[1], pants)
    for x in (14, 22): R(x, 56, 8, 3, sh('#1c1c24', 1))
    box(13, 28 + bob, 18, 17, shirt)
    if c.get('coat'): R(13, 28 + bob, 18, 17, sh('#f4f4f4', 1)); R(19, 29 + bob, 6, 8, sh('#5a8ac8', 1))
    if c.get('vest'): R(16, 28 + bob, 12, 16, sh(c['vest'], 1)); R(16, 36 + bob, 12, 2, (235, 235, 235, 255))
    if c.get('stripe'): R(13, 36 + bob, 18, 2, sh(c['stripe'], 1))
    if c.get('kerah'): R(13, 28 + bob, 18, 4, sh(c['kerah'], 1)); R(20, 31 + bob, 4, 3, sh(c['kerah'], 1))
    if c.get('badge'): R(17, 31 + bob, 3, 3, sh(c['badge'], 1))
    sw = [3, 0, -3, 0][ph & 3] if pose == 'jalan' else 0
    def arms(front):
        for x0, s_ in ((14, 1), (29, -1)):
            right = s_ < 0; tgt = None
            if pose == 'sorak' or (pose == 'melambai' and right): tgt = (x0 - 4 * s_ + ([0, 2, 0, -2][ph & 3] if pose == 'melambai' else 0), 14 + bob - (ph % 2) * 2)
            elif pose == 'facepalm' and right: tgt = (24, 20 + bob)
            elif pose == 'hormat' and right: tgt = (27, 13 + bob)
            elif pose == 'mikir' and right: tgt = (23, 26 + bob)
            elif pose == 'palu' and right: tgt = (34, 22 + bob) if ph % 2 == 0 else (35, 38 + bob)
            if (tgt is not None and pose in ('facepalm', 'mikir', 'hormat') and right) != front: continue
            if tgt:
                x1, y1 = tgt; d.line((x0, 31 + bob, x1, y1 + 2), fill=sh(shirt, .85), width=4); R(x1 - 2, y1 - 1, 4, 4, sh(skin, 1))
                if pose == 'palu': R(x1 - 1, y1 - 7, 2, 8, sh('#7a5030', 1)); R(x1 - 4, y1 - 9, 8, 3, sh('#8a8a92', 1))
            else:
                x1 = x0 - 3 * s_; y1 = 40 + bob + (sw if s_ > 0 else -sw)
                d.line((x0, 31 + bob, x1, y1), fill=sh(shirt, .85), width=4); d.line((x1, y1, x1, y1 + 3), fill=sh(skin, 1), width=4)
    arms(False)
    R(16, 14 + bob, 12, 13, sh(skin, 1)); R(26, 14 + bob, 2, 13, sh(skin, .82))
    if pose != 'belakang':
        R(19, 19 + bob, 2, 2, (30, 24, 28, 255)); R(24, 19 + bob, 2, 2, (30, 24, 28, 255)); R(20, 24 + bob, 4, 1, (150, 70, 60, 255))
    if hijab:
        hc = r.choice(['#c86b8a', '#5a8ac8', '#8a6ac8', '#2fae5f']); R(14, 11 + bob, 16, 5, sh(hc, 1)); R(14, 11 + bob, 3, 20, sh(hc, 1.05)); R(27, 11 + bob, 3, 20, sh(hc, .8))
    else:
        R(15, 11 + bob, 14, 4, sh(hair, 1)); R(15, 14 + bob, 2, 5, sh(hair, 1)); R(27, 14 + bob, 2, 5, sh(hair, 1))
        if female: R(14, 14 + bob, 3, 13, sh(hair, 1)); R(27, 14 + bob, 3, 13, sh(hair, .85))
    if pose == 'belakang': R(15, 11 + bob, 14, 15, sh(hair, 1))
    if job == 'udin' and pose != 'belakang':
        R(18, 22 + bob, 8, 2, (28, 22, 24, 255))
        if pose in ('bicara', 'tertawa', 'sorak') and ph % 2: R(20, 24 + bob, 4, 2, (120, 40, 40, 255))
    arms(True)
    hat = c.get('hat')
    if hat:
        k, hc = hat
        if k == 'cap': R(15, 9 + bob, 14, 5, sh(hc, 1)); R(13, 13 + bob, 10, 2, sh(hc, .75))
        elif k == 'helm': R(14, 9 + bob, 16, 6, sh(hc, 1)); R(12, 14 + bob, 20, 2, sh(hc, .8))
        elif k == 'baret': R(15, 9 + bob, 14, 4, sh(hc, 1))
        elif k == 'caping': d.polygon([(8, 15 + bob), (22, 5 + bob), (36, 15 + bob)], fill=sh(hc, 1))
        elif k == 'pelaut': R(15, 8 + bob, 14, 6, sh(hc, 1)); R(15, 12 + bob, 14, 2, sh('#1f2f6e', 1)); R(13, 13 + bob, 18, 1, sh('#1c1c24', 1))
        elif k == 'peci': R(16, 9 + bob, 12, 4, sh(hc, 1))
    return outline(im)

def sprite(job, seed, h, ph=0, pose='idle', flip=False):
    im = warga(job, seed, ph, pose); im = im.resize((int(im.width * h / im.height), h), Image.NEAREST)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

if __name__ == '__main__':
    o = Image.new('RGBA', (9 * 130, 200), '#88aa66')
    for i, (j, p) in enumerate([('udin','hormat'), ('tni_al','hormat'), ('tni_al','idle'), ('tni_al','jalan'), ('udin','bicara'), ('pekerja','palu'), ('warga','sorak'), ('warga','melambai'), ('udin','tertawa')]):
        o.alpha_composite(sprite(j, i, 176, 1, p), (i * 130, 10))
    o.save('/tmp/claude-0/s/191777670686/scratchpad/udin_test.png')
