"""PABRIK KONTEN LISTRIK. Jalankan dari folder ini: python pabrik.py PERINTAH ...
  status                 hari ini sudah berapa video, episode belum selesai, 10 episode terakhir, sisa ide
  mulai SLUG             buat episode/SLUG (kerangka naskah.json + adegan.py) dan kunci pabrik
  suara SLUG             rancang tokoh baru, buat + periksa semua kalimat          (10-20 menit, latar)
  waktu SLUG             hitung durasi adegan, gerak mulut, teks                   (1-3 menit)
  kira SLUG              waktu PERKIRAAN tanpa suara, supaya adegan bisa diuji selagi suara dibuat
  uji SLUG [N ...]       contoh gambar tiap adegan -> episode/SLUG/uji.png         (1-2 menit)
  render SLUG [N ...]    render final; adegan yang tidak berubah dilewati          (15-30 menit, latar)
  gabung SLUG            susun, periksa, render video, ukur                        (4-6 menit, latar) -> episode/SLUG/final.png
  selesai SLUG           pindahkan ke hasil/TANGGAL/, catat riwayat, bersihkan, lepas kunci
  lepas                  lepas kunci (kalau proses sebelumnya mati)"""
import datetime, hashlib, json, os, re, shutil, subprocess, sys, time
from pathlib import Path
B = Path(__file__).resolve().parent; os.chdir(B); PY = os.environ.get("PY_SUARA", sys.executable); BL = os.environ.get("BLENDER", "blender"); HF = [shutil.which("npx") or "npx", "--yes", "hyperframes@0.10.75"]; KUNCI = B / "kerja.lock"; RIW = B / "riwayat.json"; IDE = B / "bank_ide.json"
sys.stdout.reconfigure(encoding="utf-8"); ENVI = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
baca = lambda p, d=None: json.loads(p.read_text(encoding="utf-8")) if p.exists() else d
def run(cmd, cwd=None, env=None, tampil=True):
    """Prioritas rendah supaya laptop tetap nyaman dipakai."""
    p = subprocess.Popen([str(c) for c in cmd], cwd=cwd, env={**ENVI, **(env or {})}, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", creationflags=getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)); o = []
    for b in p.stdout:
        o.append(b)
        if tampil and not re.search(r"warn|it/s\]|s/it\]|^\s*$|Loading|Running on|Loaded|weight_norm|symlink|WeightNorm", b, re.I): print(b.rstrip()[:400], flush=True)
    p.wait(); return p.returncode, "".join(o)
def ep(s):
    E = B / "episode" / s
    if not (E / "naskah.json").exists(): sys.exit(f"episode '{s}' tidak ada")
    return E
def adegan_n(E): return sorted(int(k) for k in baca(E / "waktu.json"))
def blender(E, n, out, frames=None, scale=67):
    c, o = run([BL, "-b", "--factory-startup", "--python-exit-code", "1", "-P", E / "adegan.py", "--", "--ep", E, "--adegan", n, "--out", out, "--scale", scale] + (["--frames", frames] if frames else []), tampil=False)
    if c: print(f"GALAT adegan {n}:\n" + "\n".join(b for b in o.splitlines() if re.search(r"Error|File .*(adegan|studio|tokoh|toon)\.py|^    |tanpa kamera", b))[-1500:] or o[-1500:]); return False
    print("\n".join(b for b in o.splitlines() if b.startswith("SELESAI")), flush=True); return True
def lembar(ims, out, kol):
    t = out.parent / "_lembar"; shutil.rmtree(t, ignore_errors=True); t.mkdir()
    for i, f in enumerate(ims): shutil.copy(f, t / f"{i:03d}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(t / "%03d.png"), "-vf", f"scale=236:-1,tile={kol}x{-(-len(ims)//kol)}:padding=4", "-frames:v", "1", str(out)], stdin=subprocess.DEVNULL, check=True); shutil.rmtree(t)

def status():
    r = baca(RIW, []); h = datetime.date.today().isoformat(); k = baca(KUNCI); semua = baca(IDE, []); ide = [i for i in semua if not i.get("dipakai")]; bid = {i["slug"]: i.get("bidang", "listrik") for i in semua}
    print("HARI INI", h, datetime.datetime.now().strftime("%H:%M"), "| selesai hari ini:", sum(x["tanggal"] == h and not x.get("sebelum_jadwal") for x in r), "dari target 2")
    print("KUNCI:", f"dipakai '{k['slug']}' sejak {k['sejak']} ({(time.time() - k['t'])/3600:.1f} jam lalu)" if k else "bebas")
    print("BELUM SELESAI:", ", ".join(p.name for p in sorted((B / "episode").iterdir()) if p.is_dir() and not p.name.startswith("_") and p.name not in {x["slug"] for x in r}) or "-")
    print("10 EPISODE TERAKHIR:"); [print("  -", x["tanggal"], x["slug"], "|", x["judul"], "| bidang:", bid.get(x["slug"], "listrik"), "| format:", x["format"], "| tokoh:", ", ".join(x["tokoh"]), "| lokasi:", x["lokasi"], "| teks:", x["gaya_teks"], "| musik:", x["musik"]) for x in r[-10:]]
    print(f"IDE TERSISA: {len(ide)}"); [print("  -", i["slug"], "|", b, "|", i["format"], "|", i["ide"][:110]) for b in dict.fromkeys(bid.values()) for i in [i for i in ide if bid[i["slug"]] == b][:5]]; print("TOKOH BERSUARA:", ", ".join(f"{a} ({b['siapa']})" for a, b in baca(B / "suara_tokoh/daftar.json").items())); print(f"DISK KOSONG: {shutil.disk_usage(B).free/1e9:.0f} GB")
def mulai(s):
    if not re.fullmatch(r"[a-z0-9-]{3,50}", s): sys.exit("slug: huruf kecil, angka, tanda hubung")
    k = baca(KUNCI)
    if k and time.time() - k["t"] < 5*3600 and k["slug"] != s: sys.exit(f"pabrik sedang dipakai '{k['slug']}' sejak {k['sejak']}. Jangan jalan bersamaan.")
    KUNCI.write_text(json.dumps(dict(slug=s, t=time.time(), sejak=datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))), encoding="utf-8"); E = B / "episode" / s
    if E.exists(): print("melanjutkan episode yang sudah ada:", [p.name for p in E.iterdir()]); return
    E.mkdir(parents=True); (E / "naskah.json").write_text(json.dumps(dict(judul="", format="", lokasi="", target=60, gaya_teks="klasik", warna_teks={}, musik=dict(suasana="jenaka", seed=int(time.time()) % 1000), tokoh_baru={}, kalimat=[dict(id="1a", adegan=1, tokoh="narator", teks="", tanda={})], adegan={}, bunyi=[], tulisan=[], kilat=[], alarm=[], caption="", tagar="", sumber=[]), ensure_ascii=False, indent=1), encoding="utf-8")
    (E / "adegan.py").write_text(f'import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *\n\n@adegan(1)\ndef satu():\n    ruang(); r = jeglek((0, 0, .98), sit=False); ekspresi(r, [(0, "biasa")]); goyang(r); bicara(r, [ENV("1a")]); kam([(0, "lebar", 0, 2.4), (DUR(), "sedang", 0, 2.6)])\n\njalan()\n', encoding="utf-8"); print("dibuat", E)
def suara(s): return run([PY, "-u", B / "mesin/suara.py", ep(s)])[0]
def kira(s):
    E = ep(s); N = baca(E / "naskah.json"); W, t0 = {}, 0.0
    for n in sorted({l["adegan"] for l in N["kalimat"]}):
        a = N.get("adegan", {}).get(str(n), {}); t, c = a.get("awal", .2), {}
        for i, l in enumerate(x for x in N["kalimat"] if x["adegan"] == n):
            t += l.get("jeda", .3 if i else 0); x = l["teks"]; d = len(x)/14.5 + .3; td = {}
            for nama, kt in l.get("tanda", {}).items():
                j = x.lower().find(kt.lower())
                if j < 0: sys.exit(f"tanda '{nama}': '{kt}' tidak ada di kalimat {l['id']}")
                td[nama] = round(j/len(x)*d, 2)
            c[l["id"]] = dict(t=round(t, 2), end=round(t + d, 2), env=[.75 if (q//3) % 2 else .2 for q in range(int(d*30))], tanda=td); t += d
        W[str(n)] = dict(dur=round((t + a.get("akhir", .45))*30)/30, mulai=round(t0, 3), c=c); t0 += W[str(n)]["dur"]
    (E / "waktu.json").write_text(json.dumps(W), encoding="utf-8"); print(f"perkiraan total {t0:.1f} dtk (target {N.get('target', 60)}). Jalankan 'waktu' setelah suara jadi.")
def waktu(s): return run([PY, B / "mesin/waktu.py", ep(s)])[0]
def uji(s, *n):
    E = ep(s); W = baca(E / "waktu.json"); ims = []; bad = 0; from concurrent.futures import ThreadPoolExecutor; T = E / "_uji"; shutil.rmtree(T, ignore_errors=True); pil = [int(x) for x in n] or adegan_n(E); m = 5 if len(pil) <= 3 else 3
    def satu(k): f = [max(1, round(W[str(k)]["dur"]*30*(i + .5)/m)) for i in range(m)]; return blender(E, k, T / str(k), ",".join(map(str, f)), 22), [T / f"{k}/{x:04d}.png" for x in f]
    with ThreadPoolExecutor(2) as x:
        for ok, f in x.map(satu, pil): bad += not ok; ims += [i for i in f if i.exists()]
    if ims: lembar(ims, E / "uji.png", m*(2 if len(pil) > 3 else 1)); print(f"lihat {E / 'uji.png'}  ({m} gambar per adegan, urut: {pil})")
    shutil.rmtree(T, ignore_errors=True); return int(bad > 0)
def render(s, *n):
    E = ep(s); W = baca(E / "waktu.json"); src = re.split(r"(?=^@adegan\()", (E / "adegan.py").read_text(encoding="utf-8"), flags=re.M); lib = b"".join(p.read_bytes() for p in (B / "mesin/studio.py", B / "mesin/tokoh.py", B / "mesin/toon.py")); (E / "video/assets").mkdir(parents=True, exist_ok=True)
    for k in [int(x) for x in n] or adegan_n(E):
        bl = [b for b in src if re.match(rf"@adegan\({k}\)", b)]; sg = hashlib.md5(lib + (src[0] + "".join(bl) + json.dumps(W[str(k)])).encode()).hexdigest(); D = E / f"_render/{k}"; mau = round(W[str(k)]["dur"]*30); out = E / f"video/assets/adegan{k}.mp4"; sf = E / f"_render/{k}.sig"
        if sf.exists() and sf.read_text() == sg + " ok" and out.exists(): print(f"adegan {k} tidak berubah, dilewati"); continue
        if not (sf.exists() and sf.read_text().startswith(sg)): shutil.rmtree(D, ignore_errors=True)
        D.mkdir(parents=True, exist_ok=True); sf.write_text(sg)
        if not blender(E, k, D): return 1
        ada = len(list(D.glob("*.png")))
        if ada < mau: print(f"GAGAL adegan {k}: {ada} dari {mau} frame"); return 1
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-start_number", "1", "-i", str(D / "%04d.png"), "-frames:v", str(mau), "-vf", "scale=1080:1920:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-crf", "15", "-g", "30", "-movflags", "+faststart", str(out)], check=True, stdin=subprocess.DEVNULL); sf.write_text(sg + " ok"); print(f"adegan {k} selesai: {mau} frame", flush=True)
    print("RENDER SELESAI"); return 0
def _sig(E, k):
    src = re.split(r"(?=^@adegan\()", (E / "adegan.py").read_text(encoding="utf-8"), flags=re.M); lib = b"".join((B / "mesin" / f).read_bytes() for f in ("studio.py", "tokoh.py", "toon.py")); W = baca(E / "waktu.json")
    return hashlib.md5(lib + (src[0] + "".join(b for b in src if re.match(rf"@adegan\({k}\)", b)) + json.dumps(W[str(k)])).encode()).hexdigest()
def _frame(E): return {int(k): round(v["dur"]*30) for k, v in baca(E / "waktu.json").items()}
def rencana(s, maks=18):
    """Membagi semua adegan menjadi paling banyak `maks` potongan yang hampir sama panjang; dicetak sebagai JSON untuk GitHub Actions."""
    F = _frame(ep(s)); u = next(u for u in range(20, 5000) if sum(-(-f//u) for f in F.values()) <= int(maks)); print(json.dumps([f"{k} {i} {-(-f//u)}" for k, f in F.items() for i in range(-(-f//u))]))
def potong(s, k, i, n):
    """Merender potongan ke-i dari n untuk adegan k -> potongan/k_ii.mp4 (dilewati kalau tidak berubah)."""
    E = ep(s); k, i, n = int(k), int(i), int(n); f = _frame(E)[k]; a, b = f*i//n + 1, f*(i + 1)//n; P = E / "potongan"; P.mkdir(exist_ok=True); out, sf = P / f"{k}_{i:02d}.mp4", P / f"{k}_{i:02d}.sig"; sg = f"{_sig(E, k)} {a}-{b}"
    if out.exists() and sf.exists() and sf.read_text() == sg: print("tidak berubah, dilewati"); return 0
    D = E / f"_render/{k}_{i}"; shutil.rmtree(D, ignore_errors=True); D.mkdir(parents=True)
    if not blender(E, k, D, ",".join(map(str, range(a, b + 1)))): return 1
    if len(list(D.glob("*.png"))) != b - a + 1: print("GAGAL: jumlah gambar kurang"); return 1
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-start_number", str(a), "-i", str(D / "%04d.png"), "-frames:v", str(b - a + 1), "-vf", "scale=1080:1920:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-crf", "15", "-g", "30", "-bf", "0", str(out)], check=True, stdin=subprocess.DEVNULL); sf.write_text(sg); print(f"adegan {k} gambar {a}-{b} selesai"); return 0
def satukan(s):
    E = ep(s); A = E / "video/assets"; A.mkdir(parents=True, exist_ok=True)
    for k, f in _frame(E).items():
        L = sorted((E / "potongan").glob(f"{k}_*.mp4")); t = E / f"_daftar{k}.txt"; t.write_text("".join(f"file '{p.as_posix()}'\n" for p in L), encoding="utf-8"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(t), "-c", "copy", "-movflags", "+faststart", str(A / f"adegan{k}.mp4")], check=True, stdin=subprocess.DEVNULL); t.unlink()
        n = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(A / f"adegan{k}.mp4")], capture_output=True, text=True).stdout.strip().strip(",")); print(f"adegan {k}: {n}/{f} gambar dari {len(L)} potongan")
        if n != f: return 1
    return 0
def gabung(s):
    sys.path.insert(0, str(B / "mesin")); from susun import susun; E = ep(s); N, T = susun(E); H = E / "video"; m = N.get("musik", {}); kurang = [k for k in adegan_n(E) if not (H / f"assets/adegan{k}.mp4").exists()]
    if kurang: sys.exit(f"adegan belum dirender: {kurang}")
    run([PY, B / "mesin/musik.py", T, E / "_musik.wav", m.get("suasana", "jenaka"), m.get("seed", 1), m.get("bpm", 0)]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(E / "_musik.wav"), "-af", "loudnorm=I=-22:TP=-3", "-ar", "44100", str(H / "assets/musik.wav")], check=True, stdin=subprocess.DEVNULL)
    c, o = run(HF + ["check", "--json"], cwd=H, tampil=False)
    try:
        d = json.JSONDecoder().raw_decode(o[o.index("{"):])[0]; er = 0
        for k, v in d.items():
            if isinstance(v, dict) and "errorCount" in v:
                er += v["errorCount"]; [print(f"  {k} {f.get('severity')}: {f.get('text', '')} {f.get('message', '')[:200]}") for f in v["findings"][:6]]
        print("PERIKSA:", "lolos" if not er else f"{er} GALAT")
        if er: return 1
    except ValueError: print("periksa gagal dibaca:", o[-600:]); return 1
    tmp = Path.home() / ".cache/hyperframes/pabrik"; tmp.mkdir(parents=True, exist_ok=True); (E / "_mentah.mp4").unlink(missing_ok=True)
    for coba in (1, 2):
        c, o = run(HF + ["render", "-q", "delivery", "-f", "30", "-o", E / "_mentah.mp4"], cwd=H, env={"HYPERFRAMES_EXTRACT_CACHE_DIR": tmp.as_posix()}, tampil=False)
        if not c and (E / "_mentah.mp4").exists(): break
        (E / "render.log").write_text(o, encoding="utf-8"); print(f"render percobaan {coba} gagal (kode {c}), log: {E / 'render.log'}\n", o[-800:], flush=True)
    shutil.rmtree(tmp, ignore_errors=True)
    if c or not (E / "_mentah.mp4").exists(): return 1
    ukur = lambda f: float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stderr)[-1]); g = -14 - ukur(E / "_mentah.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(E / "_mentah.mp4"), "-c:v", "copy", "-af", f"volume={g:.2f}dB,alimiter=limit=0.89:level=false", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(E / "final.mp4")], check=True, stdin=subprocess.DEVNULL)
    i = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,duration", "-of", "json", str(E / "final.mp4")], capture_output=True, text=True).stdout)["streams"]; print("FINAL:", [(x["codec_name"], x.get("width"), x.get("height"), round(float(x["duration"]), 2)) for x in i], f"volume {ukur(E / 'final.mp4'):.1f} LUFS, {(E / 'final.mp4').stat().st_size/1e6:.0f} MB")
    t = E / "_f"; shutil.rmtree(t, ignore_errors=True); t.mkdir(); D = [(a + b)/2 for _, _, a, b in baca(E / "data.json")["teks"]]; pt = sorted({round(x, 2) for x in [0.0, T - .1] + [D[int(j*(len(D) - 1)/21)] for j in range(22)]})
    for j, x in enumerate(pt): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(x), "-i", str(E / "final.mp4"), "-frames:v", "1", "-vf", "scale=236:-1", str(t / f"{j:03d}.png")], stdin=subprocess.DEVNULL)
    lembar(sorted(t.glob("*.png")), E / "final.png", 8); shutil.rmtree(t); print("lihat", E / "final.png"); print("GABUNG SELESAI"); return 0
def selesai(s):
    E = ep(s); N = baca(E / "naskah.json"); f = E / "final.mp4"
    if not f.exists(): sys.exit("final.mp4 belum ada: jalankan gabung dulu")
    for k in ("judul", "format", "lokasi", "caption", "tagar"):
        if not N.get(k): sys.exit(f"isi dulu '{k}' di naskah.json")
    h = datetime.date.today().isoformat(); R = baca(RIW, []); O = B / "hasil" / h; O.mkdir(parents=True, exist_ok=True); lama = next((x for x in R if x["slug"] == s), None)
    if lama: O = (B / lama["berkas"]).parent; O.mkdir(parents=True, exist_ok=True); nama = Path(lama["berkas"]).stem
    else: nama = f"{len(list(O.glob('*.mp4'))) + 1}_{s}"
    shutil.copy(f, O / f"{nama}.mp4"); (O / f"{nama}.txt").write_text(f"{N['judul']}\n\n{N['caption']}\n\n{N['tagar']}\n\n(Nyalakan label konten AI saat mengunggah.)\n" + ("\nSumber fakta:\n" + "\n".join(N["sumber"]) if N.get("sumber") else ""), encoding="utf-8")
    if not lama: R.append(dict(tanggal=h, slug=s, judul=N["judul"], format=N["format"], tokoh=sorted({l["tokoh"] for l in N["kalimat"]}), lokasi=N["lokasi"], gaya_teks=N["gaya_teks"], musik=N["musik"]["suasana"], pembuka=N["kalimat"][0]["teks"], berkas=f"hasil/{O.name}/{nama}.mp4")); RIW.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    I = baca(IDE, [])
    for i in I:
        if i["slug"] == s: i["dipakai"] = h
    IDE.write_text(json.dumps(I, ensure_ascii=False, indent=1), encoding="utf-8")
    for p in ("_render", "_uji", "_cache", "potongan"): shutil.rmtree(E / p, ignore_errors=True)
    for p in ("_mentah.mp4", "_musik.wav", "final.mp4"): (E / p).unlink(missing_ok=True)
    KUNCI.unlink(missing_ok=True); print("SELESAI:", O / f"{nama}.mp4"); return 0
def lepas(): KUNCI.unlink(missing_ok=True); print("kunci dilepas")
if __name__ == "__main__":
    a = sys.argv[1:]; F = dict(status=status, mulai=mulai, suara=suara, waktu=waktu, kira=kira, uji=uji, render=render, rencana=rencana, potong=potong, satukan=satukan, gabung=gabung, selesai=selesai, lepas=lepas)
    if not a or a[0] not in F: sys.exit(__doc__)
    sys.exit(F[a[0]](*a[1:]) or 0)
