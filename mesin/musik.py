"""Musik latar buatan sendiri (bebas hak cipta). musik.py DETIK OUT.wav SUASANA SEED [BPM]
SUASANA: jenaka | ceria | horor | tegang | elektro | santai | megah"""
import sys, numpy as np, soundfile as sf
D, out, mood, seed = float(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]); SR = 44100; rng = np.random.default_rng(seed)
P = dict(jenaka=(112, "min", "petik", 1), ceria=(126, "maj", "petik", 1), horor=(76, "dim", "pad", 0), tegang=(100, "min", "denyut", 1), elektro=(122, "min", "synth", 1), santai=(84, "maj7", "lembut", .5), megah=(92, "min", "pad", 1))[mood]
bpm = int(sys.argv[5]) if len(sys.argv) > 5 and int(sys.argv[5]) else P[0] + int(rng.integers(-4, 5)); B = 60/bpm; y = np.zeros(int((D + 4)*SR)); root = int(rng.integers(41, 48)); hz = lambda m: 440*2**((m - 69)/12); T = lambda d: np.arange(int(d*SR))/SR
def pluck(f, d, br=.5):
    n = int(SR/f); b = np.convolve(rng.uniform(-1, 1, n), np.ones(4)/4, "same"); L = int(d*SR); o = np.empty(L); i = 0
    while i < L: m = min(n, L - i); o[i:i+m] = b[:m]; b = .996*(br*b + (1 - br)*np.roll(b, 1)); i += n
    return o*np.exp(-T(d)*5)
def bell(f, d): t = T(d); return (np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*18))*np.exp(-t*7)
def pad(f, d): t = T(d); e = np.minimum(1, np.minimum(t/.5, (d - t)/.5)); return sum(np.sin(2*np.pi*f*k*(1 + .002*j)*t + j)/k for k in (1, 2, 3) for j in (-1, 1))*e*.35
def synth(f, d): t = T(d); x = sum(np.sin(2*np.pi*f*k*t)/k for k in (1, 3, 5, 7)); return x*np.exp(-t*9)
def lembut(f, d): t = T(d); return (np.sin(2*np.pi*f*t) + .3*np.sin(4*np.pi*f*t))*np.exp(-t*3)*np.minimum(1, t/.01)
def noise(d, k): n = int(d*SR); return np.diff(rng.normal(0, 1, n + 1))*np.exp(-np.arange(n)/SR*k)
def kick(): t = T(.2); return np.sin(2*np.pi*(50*t + 6*(1 - np.exp(-t*30))))*np.exp(-t*20)
def add(w, t, g): i = int(t*SR); w = w[:max(0, len(y) - i)]; y[i:i+len(w)] += w*g
Q = {"min": [(0, (0, 3, 7)), (-4, (0, 4, 7)), (5, (0, 3, 7)), (7, (0, 4, 7))], "maj": [(0, (0, 4, 7)), (5, (0, 4, 7)), (-3, (0, 3, 7)), (7, (0, 4, 7))], "dim": [(0, (0, 3, 6)), (1, (0, 4, 7)), (0, (0, 3, 6)), (-1, (0, 3, 6))], "maj7": [(0, (0, 4, 7, 11)), (-3, (0, 3, 7, 10)), (5, (0, 4, 7, 11)), (7, (0, 4, 7, 10))]}[P[1]]
Q = [Q[0]] + [Q[i] for i in rng.permutation([1, 2])] + [Q[3]]; pola = rng.random(8) < .55; pola[0] = True; mel = [[int(rng.integers(0, 3)) for _ in range(8)] for _ in range(4)]; inst = dict(petik=pluck, pad=pad, denyut=pluck, synth=synth, lembut=lembut)[P[2]]; bar = 0
while bar*4*B < D:
    r, c = Q[bar % 4]; r += root; t = bar*4*B; N = [r + 12 + n for n in c]
    if P[2] == "pad":
        for n in [r] + N: add(pad(hz(n), 4*B + .4), t, .12)
    for k in range(4):
        if P[2] == "denyut": [add(pluck(hz(r), .2), t + (k + h/2)*B, .4) for h in (0, 1)]
        elif P[2] != "pad":
            if k % 2 == 0: add(inst(hz(r + (7 if k == 2 and P[2] != "synth" else 0)), .5), t + k*B, .45 if P[2] != "synth" else .18)
            else: [add(inst(hz(n), .35), t + k*B, .16 if P[2] != "synth" else .07) for n in N]
        if P[3]: add(kick(), t + k*B, (.3 if k % 2 == 0 or P[2] == "synth" else 0)*P[3]); add(noise(.05, 70), t + (k + .5)*B, .05*P[3])
    if bar % 8 > 1:
        for k in range(8):
            if pola[k] and (P[2] != "pad" or k % 4 == 0): add((bell if P[2] != "lembut" else lembut)(hz(N[mel[bar % 4][k] % len(N)] + 12), .6), t + k*B/2, .1)
    bar += 1
y = y[:int(D*SR)]; y[-int(.6*SR):] *= np.linspace(1, 0, int(.6*SR)); sf.write(out, .8*y/np.abs(y).max(), SR); print("musik", mood, bpm, "bpm")
