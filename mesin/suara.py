"""Suara satu episode dengan VoxCPM2 (dipanggil pabrik.py; jalan di tts/.venv). Membuat tokoh baru, semua kalimat, lalu memeriksa sendiri dan mengulang yang jelek."""
import difflib, json, os, re, sys, time
from pathlib import Path
B = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(B / "mesin")); E = Path(sys.argv[1]); N = json.loads((E / "naskah.json").read_text(encoding="utf-8")); (E / "suara").mkdir(exist_ok=True)
import numpy as np, torch, soundfile as sf; torch.set_num_threads(os.cpu_count()); BAG = os.environ.get("BAGIAN", "")   # "" semua | "tokoh" | "1/4"
if not hasattr(torch.jit, "script"): torch.jit.script = lambda f=None, *a, **k: f
from nada import ukur
DF = B / "suara_tokoh/daftar.json"; T = json.loads(DF.read_text(encoding="utf-8")); LAP = E / f"suara/laporan{BAG[:1] if '/' in BAG else ''}.json"; L = json.loads(LAP.read_text(encoding="utf-8")) if LAP.exists() else {}
_v = _w = None
def vox():
    global _v
    if not _v: from voxcpm import VoxCPM; _v = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False, device="cpu")
    return _v
def dengar(f):
    global _w
    if not _w: from faster_whisper import WhisperModel; _w = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
    return " ".join(s.text.strip() for s in _w.transcribe(str(f), language="id", beam_size=2)[0])
def buat(out, teks, seed, **k): torch.manual_seed(seed); w = vox().generate(text=teks, cfg_value=2.0, inference_timesteps=10, **k); sf.write(out, w, vox().tts_model.sample_rate); return len(w)/vox().tts_model.sample_rate
norm = lambda s: re.sub(r"[^a-z]", "", s.lower())
ANG = dict(zip("0123456789", "nol satu dua tiga empat lima enam tujuh delapan sembilan".split()))
def cocok(a, b): b = re.sub(r"\d", lambda m: " " + ANG[m[0]] + " ", b.replace(",", " koma ") if re.search(r"\d,\d", b) else b); return round(difflib.SequenceMatcher(None, norm(a), norm(b)).ratio(), 2)
# 1. tokoh baru: rancang suara dari deskripsi, simpan permanen supaya bisa dipakai episode lain
for n, v in N.get("tokoh_baru", {}).items():
    f = B / f"suara_tokoh/{n}.wav"
    if f.exists() and n in T: continue
    best = None
    for sd in (11, 12):
        c = E / f"suara/_{n}_{sd}.wav"; buat(c, f"({v['gaya']}){v['contoh']}", sd); s = cocok(v["contoh"], dengar(c)); nd = ukur(str(c))[1]; m = float(nd[1]) if nd is not None else 0; lo, hi = v.get("nada", (60, 500)); q = s - (0 if lo <= m <= hi else .3); print(f"tokoh {n} seed {sd}: terbaca {s}, nada {m:.0f} Hz", flush=True)
        if best is None or q > best[0]: best = (q, c)
        if q > .9: break
    f.write_bytes(best[1].read_bytes()); T[n] = {k: v[k] for k in ("siapa", "gaya", "contoh")}; DF.write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
if BAG == "tokoh": print("TOKOH SELESAI"); sys.exit()
# 2. kalimat
KL = N["kalimat"]
if "/" in BAG: _k, _n = map(int, BAG.split("/")); KL = KL[_k-1::_n]
for l in KL:
    i, t = l["id"], T[l["tokoh"]]; out = E / f"suara/{i}.wav"; kunci = [l["teks"], l["tokoh"], l.get("gaya", "")]
    if out.exists() and L.get(i, {}).get("kunci") == kunci: continue
    ref = str(B / f"suara_tokoh/{l['tokoh']}.wav"); acuan = ukur(ref)[2]; best = None
    for sd in (42, 7, 99):   # tanpa gaya: kloning presisi (paling konsisten); dengan gaya: lebih ekspresif
        t0 = time.time(); c = E / f"suara/_{i}_{sd}.wav"; k = dict(reference_wav_path=ref)
        if not l.get("gaya"): k.update(prompt_wav_path=ref, prompt_text=t["contoh"])
        d = buat(c, (f"({l['gaya']})" if l.get("gaya") else "") + l["teks"], sd, **k); h = dengar(c); s = cocok(l["teks"], h); m = round(float(np.corrcoef(acuan, ukur(str(c))[2])[0, 1]), 2); laju = len(norm(l["teks"]))/d
        q = s + min(m, .95)*.5 - (.3 if d > 2.5 and laju < 6 else 0); print(f"{i} seed {sd}: {d:.1f} dtk, terbaca {s}, mirip {m} | {h} ({time.time() - t0:.0f} dtk)", flush=True)
        if best is None or q > best[0]: best = (q, c, s, m, h)
        if s >= .85 and m >= (.6 if l.get("gaya") else .9) or (len(norm(l["teks"])) < 9 and s >= .6): break
    out.write_bytes(best[1].read_bytes()); L[i] = dict(kunci=kunci, terbaca=best[2], mirip=best[3], dengar=best[4]); LAP.write_text(json.dumps(L, ensure_ascii=False, indent=1), encoding="utf-8")
for f in (E / "suara").glob("_*.wav"): f.unlink()
j = [f"{i} (terbaca {v['terbaca']}: \"{v['dengar']}\")" for i, v in L.items() if v["terbaca"] < .75]
print("SUARA SELESAI", len(KL), "kalimat;", "PERLU DICEK: " + "; ".join(j) if j else "semua jelas")
