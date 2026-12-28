"""Nada dasar suara dengan metode YIN (Hz): 25% / median / 75%, dan warna suara dibanding acuan (1 = sama).
python nada.py [--acuan ref.wav] berkas..."""
import subprocess, sys, numpy as np
SR = 16000
def baca(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def yin(w, lo=40, hi=240):
    n = len(w) - hi; d = np.array([((w[:n] - w[t:t+n])**2).sum() for t in range(hi)]); c = np.ones(hi); c[1:] = d[1:]*np.arange(1, hi)/np.maximum(np.cumsum(d[1:]), 1e-9)
    k = np.where(c[lo:] < .15)[0]
    if not len(k): return None
    k = k[0] + lo
    while k + 1 < hi and c[k+1] < c[k]: k += 1
    return SR/k
def ukur(f):
    x = baca(f); P, S = [], []; mel = np.linspace(80, 2840, 41); hz = 700*(10**(mel/2595) - 1); q = np.fft.rfftfreq(1024, 1/SR)
    B = np.array([np.clip(np.minimum((q - a)/(b - a), (c - q)/(c - b)), 0, None) for a, b, c in zip(hz, hz[1:], hz[2:])])
    for i in range(0, len(x) - 1024, 320):
        w = x[i:i+1024]
        if np.sqrt((w**2).mean()) < .02: continue
        p = yin(w)
        if p: P.append(p); S.append(np.log(B @ np.abs(np.fft.rfft(w*np.hanning(1024)))**2 + 1e-6))
    m = np.mean(S, 0) if S else np.zeros(39); return len(x)/SR, np.percentile(P, [25, 50, 75]).round() if P else None, m - m.mean()
if __name__ == "__main__":
    a = sys.argv[1:]; ref = None
    if a[0] == "--acuan": ref = ukur(a[1])[2]; a = a[2:]
    for f in a: d, p, m = ukur(f); print(f.split("/")[-1], round(d, 1), "dtk, nada", p, "" if ref is None else f"mirip {np.corrcoef(ref, m)[0, 1]:.2f}")
