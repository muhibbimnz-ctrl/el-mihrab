# Kısa bildirim nağmeleri (ney benzeri ses, 53 komalı Türk makam perdeleri). Kullanım: python3 tools/ses/ney.py  → ses/ney-hicaz.mp3, ses/ney-saba.mp3
# Hazır kayıt kullanılmaz; ses burada üretilir. (numpy ve ffmpeg gerekir)
import numpy as np, subprocess, pathlib
SR = 44100; KOK = pathlib.Path(__file__).resolve().parents[2]; DUGAH = 329.6
R = np.random.default_rng(7)
# (koma, süre sn, ses şiddeti); koma: dügâh = 0, yegâh = -22, nevâ = 22
NAGME = {
  'ney-hicaz': [(0, .42, .75), (22, 1.05, 1), (31, .26, .9), (22, .24, .85), (17, .50, .9), (5, .42, .8), (0, 1.75, .85)],
  'ney-saba': [(0, .38, .7), (8, .30, .8), (13, 1.05, 1), (18, .40, .95), (13, .34, .85), (8, .46, .85), (0, 1.80, .8)],
}
def suz(x, f0, f1):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * np.exp(-.5 * ((f - (f0 + f1) / 2) / ((f1 - f0) / 2)) ** 2), len(x))
def cal(N):
    n = int(sum(s for _, s, _ in N) * SR); koma = np.zeros(n); g = np.zeros(n); vib = np.zeros(n); i = 0
    for j, (k, s, v) in enumerate(N):
        m = int(s * SR); m = min(m, n - i); t = np.arange(m) / SR; koma[i:i + m] = k; son = j == len(N) - 1
        a = np.minimum(1, t / (.09 if j == 0 else .035)) * .25 + .75 if j else np.minimum(1, t / .11)
        g[i:i + m] = v * a * (np.clip((s - t) / 1.1, 0, 1) ** 1.3 if son else 1)
        vib[i:i + m] = np.clip((t - .32) / .45, 0, 1) if s > .7 else 0; i += m
    def yumusat(x, ms):
        w = np.hanning(int(SR * ms / 1000) | 1); w /= w.sum(); p = len(w) // 2
        return np.convolve(np.pad(x, p, mode='edge'), w, 'valid')
    koma = yumusat(koma, 62); g = yumusat(np.pad(g, 0), 34); tt = np.arange(n) / SR
    koma += vib * .55 * np.sin(2 * np.pi * 4.9 * tt)
    f = DUGAH * 2 ** (koma / 53); faz = 2 * np.pi * np.cumsum(f) / SR
    y = sum(a * np.sin(h * faz + h) * g ** (1 + .35 * (h - 1)) for h, a in ((1, 1), (2, .42), (3, .30), (4, .10), (5, .07), (6, .03)))
    nef = suz(R.standard_normal(n), 500, 2600); nef /= np.abs(nef).max()   # nefes
    y = y * (1 + .05 * vib * np.sin(2 * np.pi * 4.9 * tt + 1)) + nef * .16 * yumusat(g, 60)
    # kubbe yankısı
    k = int(2.0 * SR); tk = np.arange(k) / SR; yan = suz(R.standard_normal(k), 200, 2400) * np.exp(-tk * 3.1) * np.minimum(1, tk / .02)
    yan /= np.sqrt((yan ** 2).sum()); L = n + int(1.3 * SR); F = 1 << int(np.ceil(np.log2(n + k)))
    w = np.fft.irfft(np.fft.rfft(y, F) * np.fft.rfft(yan, F), F)[:L]; o = np.pad(y, (0, L - n)) + .42 * w
    o[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR)) ** 2
    return .8 * o / np.abs(o).max()
if __name__ == '__main__':
    for ad, N in NAGME.items():
        pcm = (cal(N) * 32767).astype('<i2').tobytes()
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-map_metadata', '-1', '-b:a', '64k', str(KOK / 'ses' / (ad + '.mp3'))], input=pcm, check=True)
        print(ad)
