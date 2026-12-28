"""naskah + waktu -> proyek HyperFrames (video/index.html, video/compositions/teks.html)."""
import html, json, shutil
from pathlib import Path
B = Path(__file__).resolve().parent.parent
GAYA = {
 "klasik": 'font-family:"Archivo Black";font-size:80px;line-height:1.08;color:#fff;-webkit-text-stroke:16px #15131a;paint-order:stroke fill;',
 "komik": 'font-family:"Montserrat";font-weight:900;font-size:78px;line-height:1.05;text-transform:uppercase;color:#fff;-webkit-text-stroke:18px #15131a;paint-order:stroke fill;letter-spacing:-1px;',
 "kotak": 'font-family:"Poppins";font-weight:900;font-size:66px;line-height:1.28;color:#fff;',
 "berita": 'font-family:"Oswald";font-weight:700;font-size:80px;line-height:1.2;text-transform:uppercase;color:#fff;',
 "neon": 'font-family:"Outfit";font-weight:900;font-size:80px;line-height:1.08;color:#fff;-webkit-text-stroke:14px #1b1040;paint-order:stroke fill;text-shadow:0 0 34px #7df9ff,0 0 12px #7df9ff;'}
WARNA = dict(narator="#ffffff", jeglek="#ffd23f", elsi="#ff9db0", voltan="#ffb066"); LAIN = ["#8fe388", "#9ad0ff", "#e3b3ff", "#ffe08a"]
def susun(E):
    N = json.loads((E / "naskah.json").read_text(encoding="utf-8")); D = json.loads((E / "data.json").read_text(encoding="utf-8")); W = json.loads((E / "waktu.json").read_text(encoding="utf-8")); T = D["total"]; H = E / "video"; (H / "assets/sfx").mkdir(parents=True, exist_ok=True); (H / "compositions").mkdir(exist_ok=True)
    K = {k: (v["mulai"], x) for v in W.values() for k, x in v["c"].items()}
    def di(s, geser=0):
        a, _, b = str(s).partition(".")
        if a.startswith("adegan"): v = W[a[6:]]; t = v["mulai"] + (v["dur"] if b == "akhir" else 0)
        else: m, x = K[a]; t = m + (x["t"] if not b else x["end"] if b == "akhir" else x["t"] + x["tanda"][b])
        return max(0, t + geser)
    pj = {f.stem: f for f in (B / "sfx").glob("*.mp3")}; fx = sorted([(di(f["di"], f.get("geser", 0)), f["sfx"], f.get("dur", 1.2), f.get("vol", .4)) for f in N.get("bunyi", [])]); lanes, o = [], []
    for i, (t, n, d, v) in enumerate(fx):
        if n not in pj: raise SystemExit(f"sfx '{n}' tidak ada. Pilihan: {', '.join(sorted(pj))}")
        shutil.copy(pj[n], H / f"assets/sfx/{n}.mp3"); d = min(d, T - t); L = next((k for k, z in enumerate(lanes) if z <= t), len(lanes)); lanes[L:L+1] = [t + d]
        if d > .05: o.append(f'<audio id="fx{i}-{n}" src="assets/sfx/{n}.mp3" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{5 + L}" data-volume="{v}" data-fade-out="{min(.15, d/3):.2f}"></audio>')
    vid = "\n".join(f'<video id="adegan{n}" class="clip v" src="assets/adegan{n}.mp4" muted playsinline data-start="{v["mulai"]}" data-duration="{v["dur"]}" data-track-index="0"></video>' for n, v in W.items())
    vo = "\n".join(f'<audio id="vo-{k}" src="assets/suara/{k}.wav" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="3" data-volume="1"></audio>' for k, t, d in D["audio"])
    (H / "index.html").write_text(f'''<!doctype html>
<html lang="id"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#cfe0ea}}#root{{position:relative;width:1080px;height:1920px}}.v{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}#teks{{position:absolute;inset:0;z-index:2}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
{vid}
<div id="teks" data-composition-id="teks" data-composition-src="compositions/teks.html" data-start="0" data-duration="{T}" data-track-index="1" data-track-kind="captions" data-width="1080" data-height="1920"></div>
{vo}
<audio id="musik" src="assets/musik.wav" data-start="0" data-duration="{T}" data-track-index="4" data-volume="{N.get("musik", {}).get("vol", .16)}" data-fade-out="0.6"></audio>
{chr(10).join(o)}
</div><script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>
''', encoding="utf-8")
    g = N.get("gaya_teks", "klasik"); C, p, w2 = D["teks"], [], dict(WARNA); w2.update(N.get("warna_teks", {})); TL = N.get("tulisan", []); blok = [(di(x["di"], x.get("geser", 0)), x) for x in TL]
    for i, n in enumerate(k for k in dict.fromkeys(c[0] for c in C) if k not in w2): w2[n] = LAIN[i % 4]
    norm = lambda s: "".join(ch for ch in s.lower() if ch.isalnum())
    for i, (w, x, a, b) in enumerate(C):
        if any(norm(x) == norm(z["teks"]) and abs(t - a) < .4 for t, z in blok): continue   # sudah ada tulisan besar yang sama
        nx = C[i+1][2] if i + 1 < len(C) else T - .1; b = nx if nx - b < .4 else b + .25; a = 0 if i == 0 and a < .6 else a; c = w2[w]
        st = f"color:{c}" if g not in ("kotak", "berita") else ""; bg = {"kotak": (c if w != "narator" else "#15131a", "#15131a" if w != "narator" else "#fff"), "berita": ("#c8102e" if w == "narator" else "#15131a", "#fff" if w == "narator" else c)}.get(g)
        sp = (lambda y: f"<span>{html.escape(y)}</span>"); isi = " ".join(sp(y) for y in x.split())
        p.append(f'<p id="k{i}" class="kata" data-a="{a:.2f}" data-b="{b:.2f}" style="{st}">' + (f'<b style="background:{bg[0]};color:{bg[1]}">{isi}</b>' if bg else isi) + "</p>")
    for i, (t, x) in enumerate(blok): p.append(f'<p id="b{i}" class="bunyi" data-a="{t:.2f}" data-b="{min(T - .04, t + x.get("dur", .9)):.2f}" style="top:{x.get("atas", 600)}px;font-size:{x.get("ukuran", 150)}px;color:{x.get("warna", "#ffe11a")};-webkit-text-stroke:{max(12, round(x.get("ukuran", 150)*.16))}px #15131a">{html.escape(x["teks"])}</p>')
    kl = "".join(f'tl.fromTo("#kilat",{{opacity:.95}},{{opacity:0,duration:.3,immediateRender:false}},{di(x["di"], x.get("geser", 0)):.2f});' for x in N.get("kilat", [])); mr = "".join(f'for(let t={di(x["dari"]):.2f};t<{di(x["sampai"]) - .3:.2f};t+=.24)tl.fromTo("#merah",{{opacity:.1}},{{opacity:.8,duration:.12,yoyo:true,repeat:1,immediateRender:false}},t);tl.set("#merah",{{opacity:0}},{di(x["sampai"]):.2f});' for x in N.get("alarm", []))
    (H / "compositions/teks.html").write_text('<template><style>#root{position:absolute;inset:0}.kata{position:absolute;left:150px;width:710px;top:322px;text-align:center;opacity:0;' + GAYA[g] + '}.kata span{white-space:nowrap}.kata b{font-weight:inherit;padding:6px 24px;border-radius:' + ("22px" if g == "kotak" else "4px") + ';-webkit-box-decoration-break:clone;box-decoration-break:clone}.bunyi{position:absolute;left:110px;width:790px;text-align:center;font-family:"Archivo Black";line-height:1;paint-order:stroke fill;opacity:0}#merah{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,rgba(255,30,20,0) 35%,rgba(255,30,20,.75) 100%);opacity:0}#kilat{position:absolute;inset:0;background:#fff;opacity:0}</style>\n<div id="root" data-composition-id="teks" data-width="1080" data-height="1920"><div id="merah" data-layout-ignore></div>\n' + "\n".join(p) + '''
<div id="kilat" data-layout-ignore></div></div>
<script>(()=>{const tl=gsap.timeline({paused:true});
for(const el of document.querySelectorAll(".kata")){const a=+el.dataset.a,b=+el.dataset.b;if(a>0)tl.fromTo(el,{opacity:0,scale:.75},{opacity:1,scale:1,duration:.14,ease:"back.out(2.2)"},a);else tl.set(el,{opacity:1},0);tl.set(el,{opacity:0,visibility:"hidden"},b);}
for(const el of document.querySelectorAll(".bunyi")){const a=+el.dataset.a,b=+el.dataset.b;tl.fromTo(el,{opacity:0,scale:.4,rotation:-14},{opacity:1,scale:1,rotation:-6,duration:.16,ease:"back.out(3)"},a);tl.set(el,{opacity:0,visibility:"hidden"},b);}
''' + kl + mr + '''window.__timelines["teks"]=tl;})();</script></template>
''', encoding="utf-8")
    for f in ("hyperframes.json", "package.json"): shutil.copy(B / "mesin" / f, H / f)
    (H / "meta.json").write_text(json.dumps({"id": E.name, "name": N["judul"]}), encoding="utf-8"); return N, T
