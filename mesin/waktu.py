"""Suara -> waktu: durasi adegan, gerak mulut, teks, tanda kata. Dipanggil pabrik.py (tts/.venv)."""
import difflib, json, os, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
E = Path(sys.argv[1]); N = json.loads((E / "naskah.json").read_text(encoding="utf-8")); H = E / "video"; (H / "assets/suara").mkdir(parents=True, exist_ok=True); FPS, SR = 30, 48000; TARGET = float(N.get("target", 60)); KL = N["kalimat"]; AD = sorted({l["adegan"] for l in KL} | {int(k) for k in N.get("adegan", {})})
def ff(a, out): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(a[0]), "-af", a[1], "-ar", str(SR), "-ac", "1", str(out)], check=True, stdin=subprocess.DEVNULL); return sf.read(out, dtype="float32")[0]
PT = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.08,areverse"
P = {l["id"]: ff((E / f"suara/{l['id']}.wav", PT), E / f"suara/{l['id']}.rapi.wav") for l in KL}
C = E / "suara/kata.json"; kata = json.loads(C.read_text(encoding="utf-8")) if C.exists() else {}; m = None
for l in KL:
    k = l["id"]; sg = [len(P[k]), round(float(np.abs(P[k]).sum()), 1), l["teks"]]
    if kata.get(k, {}).get("sig") == sg: continue
    if m is None: from faster_whisper import WhisperModel; m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
    kata[k] = {"sig": sg, "w": [[w.word.strip(), w.start, w.end] for s in m.transcribe(str(E / f"suara/{k}.rapi.wav"), language="id", word_timestamps=True, beam_size=2)[0] for w in s.words]}; C.write_text(json.dumps(kata, ensure_ascii=False), encoding="utf-8")
nz = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def pasang(l):
    """Waktu tiap kata naskah: kata yang cocok dengan transkripsi jadi jangkar, sisanya dibagi menurut panjang huruf."""
    t, w = l["teks"].split(), kata[l["id"]]["w"]; d = len(P[l["id"]])/SR; b = [None]*(len(t) + 1); b[0] = w[0][1] if w else 0; b[-1] = min(d, w[-1][2] if w else d)
    for q in difflib.SequenceMatcher(None, [nz(x) for x in t], [nz(x[0]) for x in w], autojunk=False).get_matching_blocks():
        for i in range(q.size): b[q.a + i] = w[q.b + i][1]
    A = [i for i, x in enumerate(b) if x is not None]
    for i, j in zip(A, A[1:]):
        g = np.cumsum([0] + [len(x) + (4 if x[-1] in ".,!?" else 1.5) for x in t[i:j]]); 
        for k in range(i + 1, j): b[k] = b[i] + (b[j] - b[i])*g[k - i]/g[-1]
    return [(x, float(b[i]), float(max(b[i] + .05, min(b[i+1], b[i] + .12*len(x) + .35)))) for i, x in enumerate(t)]
AT = {n: N.get("adegan", {}).get(str(n), {}) for n in AD}; awal = lambda n: AT[n].get("awal", .2); akhir = lambda n: AT[n].get("akhir", .45); pertama = {}; [pertama.setdefault(l["adegan"], l["id"]) for l in KL]
jeda = lambda l: l.get("jeda", 0 if pertama[l["adegan"]] == l["id"] else .3)
diam = sum(awal(n) + akhir(n) for n in AD) + sum(jeda(l) for l in KL); ucap = sum(len(P[l["id"]])/SR/l.get("tempo", 1) for l in KL); f = float(np.clip(ucap/max(1, TARGET - diam), 1.0, 1.14)); sisa = TARGET - diam - ucap/f
print(f"ucapan {ucap:.1f} dtk + jeda {diam:.1f} dtk; tempo x{f:.2f}; sisa {sisa:+.1f} dtk"); 
if sisa < -3: print("TERLALU PANJANG: potong naskah kira-kira", round(-sisa*2.6), "kata")
if sisa > 8: print("TERLALU PENDEK: tambah naskah kira-kira", round((sisa - 5)*2.6), "kata, atau perbesar awal/akhir adegan")
isi = min(max(sisa, 0), 8)/len(AD); wk, caps, aud, t0 = {}, [], [], 0.0
for n in AD:
    t, c = awal(n) + isi*.25, {}
    for l in [x for x in KL if x["adegan"] == n]:
        k = l["id"]; g = f*l.get("tempo", 1); t += jeda(l); w = ff((E / f"suara/{k}.rapi.wav", f"atempo={g:.4f},loudnorm=I=-15:TP=-1.5:LRA=8"), H / f"assets/suara/{k}.wav"); d = len(w)/SR; p = [(x, a/g, b/g) for x, a, b in pasang(l)]
        h = SR//FPS; r = np.array([np.sqrt((w[i:i+h]**2).mean()) for i in range(0, len(w) - h, h)]); r = np.clip((r/np.quantile(r, .92) - .12)/.8, 0, 1)
        for i in range(1, len(r)): r[i] = max(r[i], .55*r[i-1])
        td = {}
        for nama, kt in l.get("tanda", {}).items():
            z = [a for x, a, _ in p if nz(kt) in nz(x)]
            if not z: sys.exit(f"tanda '{nama}': kata '{kt}' tidak ada di kalimat {k}")
            td[nama] = round(z[0], 3)
        c[k] = dict(t=round(t, 3), end=round(t + d, 3), env=[round(float(x), 2) for x in r], tanda=td); aud.append((k, round(t0 + t, 3), round(d, 3))); g_ = []
        for i, (x, a, b) in enumerate(p):
            g_.append((x, a, b)); s = " ".join(y[0] for y in g_); nx = p[i+1][0] if i + 1 < len(p) else ""
            if x[-1] in ".,!?" or len(g_) == 3 or len(s) + len(nx) > 20 or not nx:
                if not l.get("tanpa_teks"): caps.append([l["tokoh"], s.rstrip(",").replace("...", "…"), round(t0 + t + g_[0][1], 3), round(t0 + t + g_[-1][2], 3)])
                g_ = []
        t += d
    dur = max(20, round((t + akhir(n) + isi*.75)*FPS))/FPS; wk[str(n)] = dict(dur=round(dur, 4), mulai=round(t0, 4), c=c); t0 += dur
(E / "waktu.json").write_text(json.dumps(wk), encoding="utf-8"); (E / "data.json").write_text(json.dumps(dict(total=round(t0, 3), teks=caps, audio=aud), ensure_ascii=False, indent=1), encoding="utf-8"); print("TOTAL", round(t0, 2), "dtk")
for n, v in wk.items(): print(f"adegan {n}: mulai {v['mulai']:.1f}, panjang {v['dur']:.2f} |", "; ".join(f"{k} {x['t']}-{x['end']}" + (f" {x['tanda']}" if x["tanda"] else "") for k, x in v["c"].items()))
