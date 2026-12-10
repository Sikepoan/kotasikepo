# BGM chiptune + SFX dibangkitkan lewat kode (tanpa aset berhak cipta), lalu dicampur dengan VO.
# Pakai: python3 mix.py day16  -> hasil/day16_mix.wav
import sys, os, json, wave, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); SR = 44100
def nada(f, d, kind='sq', v=.3):
    t = np.arange(int(SR * d)) / SR
    w = np.sign(np.sin(2 * np.pi * f * t)) if kind == 'sq' else (2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * t)) if kind == 'tri' else np.random.uniform(-1, 1, len(t)))
    env = np.minimum(1, t * 200) * np.exp(-t * (3 if kind != 'noise' else 25)); return w * env * v
def put(buf, x, t):
    i = int(t * SR); j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i]
def bgm(dur, bpm=124):
    b = np.zeros(int(dur * SR)); beat = 60 / bpm
    prog = [(261.6, 329.6, 392), (220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7)]
    n = int(dur / beat)
    for i in range(n):
        ch = prog[(i // 8) % 4]; t = i * beat
        put(b, nada(ch[0] / 2, beat * .9, 'tri', .35), t)
        for k in range(2): put(b, nada(ch[(i * 2 + k) % 3] * 2, beat / 2 * .8, 'sq', .07), t + k * beat / 2)
        if i % 2 == 1: put(b, nada(0, .05, 'noise', .12), t)
    return b
def sfx(kind):
    if kind == 'pop': t = np.arange(int(SR * .12)) / SR; return np.sign(np.sin(2 * np.pi * (500 + 2500 * t) * t)) * np.exp(-t * 30) * .25
    if kind == 'ding': return nada(1318, .5, 'sq', .15) + np.pad(nada(1760, .42, 'sq', .15), (int(SR * .08), 0))[:int(SR * .5)]
    if kind == 'palu': return nada(0, .08, 'noise', .5) + nada(180, .08, 'sq', .2)
    if kind == 'tik': return nada(2000, .03, 'sq', .08)
    if kind == 'buzz': return nada(110, .5, 'sq', .2)
    if kind == 'fanfare':
        o = np.zeros(int(SR * 1.4))
        for k, f in enumerate([523, 659, 784, 1046]): put(o, nada(f, .5 if k < 3 else .9, 'sq', .15), k * .15)
        return o
def mix(name, events, dur):
    vo = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(D, 'audio', f'{name}_vo.mp3'), '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    vo = np.frombuffer(vo, np.int16).astype(float) / 32768
    out = np.zeros(int(dur * SR)); out[:len(vo)] += vo[:len(out)] * 1.0
    out += bgm(dur) * .32
    for t, k in events: put(out, sfx(k), t)
    fade = int(SR * 1.2); out[-fade:] *= np.linspace(1, 0, fade)
    out = np.clip(out / max(1, np.abs(out).max() / .95), -1, 1)
    p = os.path.join(D, 'hasil', f'{name}_mix.wav')
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    print(p)
EV = {'day16': (44.2, [(i / 10, 'tik') for i in range(13, 45, 2)] + [(5.6, 'pop'), (5.85, 'pop'), (6.1, 'pop'), (7.9, 'ding')]
               + [(11.4 + i * .28, 'palu') for i in range(10)] + [(14.1, 'fanfare'), (17.95, 'pop')]
               + [(t, 'pop') for t in (20.04, 21.16, 22.36, 23.48, 25.72, 29.6, 30.12, 36.88, 38.68, 40.2)] + [(33.4, 'buzz'), (41.6, 'ding')])}
if __name__ == '__main__':
    n = sys.argv[1]; dur, ev = EV[n]; mix(n, ev, dur)
