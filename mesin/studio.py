"""STUDIO: pustaka adegan untuk semua episode. Dipakai dari episode/<slug>/adegan.py:

    import sys; ...; from studio import *
    @adegan(1)
    def satu():
        ruang("#a9d8e6"); r = jeglek((0, 0, .98), sit=False); ekspresi(r, [(0, "biasa")]); bicara(r, [ENV("1a")]); kam([(0, "lebar", 0, 2.4)])
    jalan()

Satuan: meter-an; x kanan, y menjauh dari kamera, z atas. Lantai z=0. Tokoh BERDIRI: root z=.98 (jeglek/elsi/benda), z=0 (orang), burung z=tempat pijak.
Waktu dalam detik sejak awal adegan. T0("1a")/T1("1a") = awal/akhir kalimat, TD("1a","nama") = saat kata bertanda diucapkan, DUR() = panjang adegan.
Primitif dari toon.py: box ball cyl tube text empty; keyframe: K(obj, "location"|"scale"|"rotation_euler", [(t, nilai)], deg=True, interp="BEZIER"|"LINEAR"|"CONSTANT")."""
import bpy, sys, math, json, argparse, random, time
from pathlib import Path
_P = Path(__file__).resolve().parent; sys.path.insert(0, str(_P)); sys.dont_write_bytecode = True
bpy.ops.wm.read_factory_settings(use_empty=True)
from tokoh import *
_a = argparse.ArgumentParser(); _a.add_argument("--ep"); _a.add_argument("--adegan", type=int); _a.add_argument("--out"); _a.add_argument("--frames"); _a.add_argument("--scale", type=int, default=67)
A = _a.parse_args(sys.argv[sys.argv.index("--") + 1:]); _W = json.loads((Path(A.ep) / "waktu.json").read_text(encoding="utf-8"))[str(A.adegan)]
_Q = _W["c"]; S = bpy.context.scene; _D = _W["dur"]
def DUR(): return _D
def T0(i): return _Q[i]["t"]
def T1(i): return _Q[i]["end"]
def ENV(i): return (_Q[i]["t"], _Q[i]["env"])
def TD(i, nama): return _Q[i]["t"] + _Q[i]["tanda"][nama]
_AD = {}
def adegan(n):
    def d(f): _AD[n] = f; return f
    return d
def jalan():
    S.render.engine = "BLENDER_EEVEE"; S.render.fps = FPS; S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 1080, 1920, A.scale
    S.frame_start, S.frame_end = 1, round(_D*FPS); S.view_settings.view_transform = "Standard"; S.eevee.taa_render_samples = int(__import__("os").environ.get("SAMPEL", 10)); S.world = bpy.data.worlds.new("w"); S.world.use_nodes = True; S.world.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
    su = bpy.data.lights.new("s", "SUN"); su.energy = 3.3; su.angle = .01; so = bpy.data.objects.new("s", su); S.collection.objects.link(so); so.rotation_euler = [math.radians(x) for x in (52, 0, -28)]
    _AD[A.adegan]()
    if not S.camera: raise SystemExit("adegan tanpa kamera: panggil kam([...])")
    out = Path(A.out); out.mkdir(parents=True, exist_ok=True); S.render.use_persistent_data = True; t0 = time.time(); n = 0
    for f in ([min(S.frame_end, max(1, int(x))) for x in A.frames.split(",")] if A.frames else range(1, S.frame_end + 1)):
        p = out / f"{f:04d}.png"
        if not A.frames and p.exists(): continue
        S.frame_set(f); S.render.filepath = str(p); bpy.ops.render.render(write_still=True); n += 1
    print("SELESAI adegan", A.adegan, n, "frame", round(time.time() - t0, 1), "dtk")

# ---------- kamera ----------
JARAK = dict(sangat_lebar=20, lebar=15.5, sedang=12, dekat=8.5, detail=5.5)
def kam(ks, yaw=3):
    """ks = [(detik, "lebar"|"sedang"|"dekat"|..|angka jarak, x, z)]: titik (x, z) ada di tengah layar.
    Bidang pandang: lebar = .30 x jarak, tinggi = .53 x jarak (jarak 15.5 -> 4.7 x 8.3). Teks memakai 17-26% dari atas: taruh wajah di tengah ke bawah.
    Potongan langsung (cut) = dua kunci berjarak .04 detik."""
    d = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", d); S.collection.objects.link(o); S.camera = o; d.sensor_fit = "VERTICAL"; d.angle = math.radians(30); o.rotation_euler = (math.radians(88), 0, math.radians(yaw))
    q = []
    for t, j, x, z in ks: j = JARAK.get(j, j); q.append((t, (x + j*math.tan(math.radians(yaw)), -j, z + j*.035)))
    K(o, "location", q); return o
def guncang(t, x, z, jarak, kuat=.08, n=6):
    """Kunci guncangan untuk disisipkan ke daftar kam(): kam([...] + guncang(2.0, 0, 2.4, "sedang") + [...])"""
    return [(t + i*.05, jarak, x + (kuat if i % 2 else -kuat)*(1 - i/n), z + (kuat*.6 if i % 3 else -kuat*.6)*(1 - i/n)) for i in range(n + 1)]

# ---------- tokoh umum ----------
def benda(loc, yaw=0, bentuk="kotak", w=1.5, h=2.36, warna="#ffffff", lengan="#4b5563", kaki="#4b5563", sepatu="#22222a", tangan="#ffffff", kelopak="#dcd7cc", alis_="#26262e", pipi="#f7a9a0", hidung=None, bulu=False, berkaki=True, muka=.72):
    """Tokoh dari benda apa pun (stopkontak, kulkas, baterai, bohlam, ...). bentuk: kotak|tabung|bulat|bohlam. Hiasan ditempel ke r.bd; permukaan depan ada di y=r.fy, tengah muka z=r.fz.
    Puncak badan z=h, bawah z=0 (root); kaki sampai z=-.95."""
    root = empty(loc, rot=(0, 0, yaw)); bd = empty((0, 0, 0), root); s = min(w/1.5, 1.25); fz = h*muka
    if bentuk == "kotak": box((0, .06, h/2), (w, .8, h), warna, bd, bevel=.12); fy = -.36
    elif bentuk == "tabung": o = cyl((0, .06, h/2), w/2, h, warna, bd, bevel=.1); o.data.transform(Matrix.Diagonal((1, .62, 1, 1))); fy = .06 - w/2*.6
    elif bentuk == "bulat": ball((0, .06, h/2), (w/2, .5, h/2), warna, bd); fy = -.36
    else: ball((0, .02, h - w*.5), (w/2, w*.36, w/2), warna, bd); cyl((0, .02, (h - w*.86)/2), w*.26, h - w*.8, "#aab4bf", bd, r2=w*.3); fz = h - w*.46; fy = .02 - w*.31
    looks, lids, brows = eyes(bd, (-.29*s, .29*s), fy - .03, fz, .225*s, kelopak, brow=alis_, bw=.32*s, lash=bulu)
    if hidung: ball((0, fy - .16, fz - .24*s), (.11*s, .1*s, .09*s), hidung, bd, line=.018)
    mo = ball((0, fy - .07, fz - .5*s), (.17*s, .05, .14*s), "#5a1620", bd, line=.022)
    if pipi:
        for x in (-.55*s, .55*s): ball((x, fy - (.06 if bentuk == "kotak" else -.02), fz - .33*s), (.1*s, .02, .07*s), pipi, bd, line=0, flat=True, shadow=False)
    lw, sz = (w/2 if bentuk != "bohlam" else w*.3), min(h*.37, .95) if bentuk != "bohlam" else h - w*.95
    if berkaki:
        for q in (-1, 1): tube([(q*w*.24, 0, .1), (q*w*.27, 0, -.3), (q*w*.28, 0, -.7)], .13, kaki, root); ball((q*w*.29, -.12, -.8), (.19, .32, .15), sepatu, root)
    g = lambda q: ((q*lw, -.05, sz), (q*(lw + .26), -.4, sz - .36), (q*(lw + .02), -.78, sz - .54))
    eL, hL = arm(bd, *g(-1), lengan, r=.1); eR, hR = arm(bd, *g(1), lengan, r=.1); fist(hL, tangan, .95); fist(hR, tangan, .95)
    return Rig(root=root, bd=bd, looks=looks, lids=lids, brows=brows, mo=mo, ms=None, eL=eL, hL=hL, eR=eR, hR=hR, half=-38, wide=-68, mw=(.8, .14), free=[], fy=fy, fz=fz, sx=lw, sz=sz, h=h)

def orang(loc, yaw=0, baju="#ff8a2a", celana="#6b4a34", kulit="#c98a5b", rambut="#1d1a22", model="cepak", sandal="#2f7fe0", sit=False, xray=False, hijab=None):
    """Manusia. model: cepak|kribo|botak. hijab="#warna" untuk perempuan berhijab. xray=True: versi tulang (kilatan kesetrum). Berdiri: z=0."""
    import tokoh
    ganti = {"#ff8a2a": baju, "#6b4a34": celana, SKIN: kulit, "#1d1a22": rambut, "#2f7fe0": sandal, "#b87a4d": _gelap(kulit)}; asli = tokoh.finish
    f = {n: getattr(tokoh, n) for n in ("ball", "box", "cyl", "tube")}
    if not xray:
        def bungkus(fn, i):
            def g(*a, **k): a = list(a); a[i] = ganti.get(a[i], a[i]) if len(a) > i else None; return fn(*a, **k)
            return g
        tokoh.ball, tokoh.box, tokoh.cyl, tokoh.tube = (bungkus(f[n], 2) for n in ("ball", "box", "cyl", "tube")); tokoh.cyl = bungkus(f["cyl"], 3); le = tokoh.lid; tokoh.lid = bungkus(le, 2)
    try: r = voltan(loc, yaw, xray=xray, sit=sit, afro=(model == "kribo"))
    finally:
        for n, v in f.items(): setattr(tokoh, n, v)
        if not xray: tokoh.lid = le
    if model == "botak" or hijab: r.hair.scale = r.af.scale = (.001,)*3
    if hijab and not xray:
        ball((0, .1, .46), (.62, .52, .63), hijab, r.hd); ball((0, .02, -.22), (.56, .46, .34), hijab, r.hd)
        for o in list(r.hd.children): 
            if o.type == "MESH" and o.dimensions.x > .9 and o.data.materials[0] == mat(kulit): o.location.y -= .13
        for g in r.looks + r.lids + r.brows + [r.mo]: g.location.y -= .13
    r.half = -34; r.sx, r.sz, r.orang, r.fy, r.fz = .44, 1.9, True, -.4, 2.68; return r
def _gelap(h, k=.86): h = h.lstrip("#"); return "#" + "".join(f"{int(int(h[i:i+2], 16)*k):02x}" for i in (0, 2, 4))

def burung(loc, yaw=0, warna="#3f8fd6", perut="#fff4d8", paruh="#ffb02e", s=1.0):
    """Burung kecil; loc = titik pijak. r.sL/r.sR = sayap (putar rotation_euler y untuk mengepak: kiri +, kanan -)."""
    root = empty(loc, rot=(0, 0, yaw)); root.scale = (s,)*3; bd = empty((0, 0, 0), root)
    ball((0, 0, .75), (.52, .46, .58), warna, bd); ball((0, -.14, .66), (.38, .36, .42), perut, bd, line=0); ball((0, .5, .52), (.16, .42, .1), _gelap(warna), bd, rot=(-24, 0, 0))
    for k in (-1, 0, 1): ball((k*.07, .02, 1.36), (.05, .05, .15), warna, bd, rot=(0, k*24, 0), line=.016)
    looks, lids, brows = eyes(bd, (-.2, .2), -.38, .98, .17, _gelap(warna, .92), brow="#26262e", bw=.22)
    pr = empty((0, -.5, .8), bd); o = cyl((0, -.1, .02), .11, .3, paruh, pr, r2=.012, rot=(90, 0, 0), line=.018); mo = ball((0, -.05, -.07), (.09, .13, .06), _gelap(paruh), pr, line=.016)
    for q in (-1, 1): tube([(q*.17, 0, .25), (q*.17, -.03, .02)], .035, paruh, root, line=.014); [tube([(q*.17, -.02, .03), (q*.17 + d, -.17, .02)], .026, paruh, root, line=.012) for d in (-.07, 0, .07)]
    sy = []
    for q in (-1, 1): e = empty((q*.46, .02, .95), bd); ball((q*.08, .02, -.3), (.12, .3, .4), _gelap(warna), e, rot=(0, q*-10, 0)); sy.append(e)
    r = Rig(root=root, bd=bd, looks=looks, lids=lids, brows=brows, mo=mo, ms=None, half=-38, wide=-68, mw=(1, .5), free=[], sL=sy[0], sR=sy[1], fy=-.4, fz=.98); return r

# ---------- akting siap pakai ----------
EKS = dict(biasa=(None, 0, 0), ngantuk=(14, -.01, 8), kaget=("w", .12, 14), panik=("w", .15, 22), marah=(-8, -.03, -22), sinis=(6, .03, -10), sedih=(4, .03, 24), senang=(-30, .08, 6), curiga=(18, -.02, -12), tidur=("s", -.03, 10), pusing=(10, .05, 12))
def ekspresi(r, ks, kedip=True, dur=.12):
    """ks = [(detik, "biasa|ngantuk|kaget|panik|marah|sinis|sedih|senang|curiga|tidur|pusing")]. Kedipan otomatis."""
    m, b = [], []
    for i, (t, n) in enumerate(ks):
        l, u, g = EKS[n]; l = "h" if l is None else l
        if i: pl, pu, pg = EKS[ks[i-1][1]]; m.append((max(t - dur, ks[i-1][0] + .01), "h" if pl is None else pl)); b.append((max(t - dur, ks[i-1][0] + .01), pu, pg))
        m.append((t, l)); b.append((t, u, g))
    bl = []
    if kedip:
        t = .9
        while t < _D - .2:
            n = [n for a, n in ks if a <= t]; n = n[-1] if n else ks[0][1]
            if n not in ("tidur", "kaget", "panik") and all(abs(t - a) > .25 for a, _ in ks): bl.append(t)
            t += 2.3 + .7*math.sin(t*3)
    mata(r, m, blink=bl); alis(r, b)
# posisi tangan relatif bahu: (siku, tangan)
POSE = dict(diam=((.26, -.35, -.36), (.02, -.73, -.54)), samping=((.3, -.1, -.4), (.28, -.3, -.75)), angkat=((.46, -.25, .54), (.31, -.45, 1.34)), jempol=((.42, -.27, -.06), (.36, -.57, .72)), tunjuk=((.5, -.25, 0), (.95, -.45, .3)), pinggang=((.44, -.15, -.11), (.1, -.5, -.36)),
            dada=((.3, -.4, -.25), (-.4, -.72, 0)), muka=((.25, -.5, -.1), (-.3, -.78, .45)), kepala=((.45, -.2, .7), (.05, -.3, 1.35)), depan=((.2, -.5, -.2), (.05, -1.15, .1)), pegang=((.28, -.45, -.2), (-.18, -.95, -.1)))
def pose(r, sisi, ks, dur=.28):
    """sisi "L"/"R"/"LR"; ks = [(detik, nama POSE atau ((siku),(tangan)) relatif bahu, x positif = keluar)]"""
    for q, n in ((-1, "L"), (1, "R")):
        if n not in sisi: continue
        E, H = [], []; f = (.6, .22) if getattr(r, "orang", 0) else (1, 0); sx, sz = getattr(r, "sx", .76), getattr(r, "sz", .86)
        for i, (t, p) in enumerate(ks):
            e, h = POSE.get(p, p) if isinstance(p, str) else p; c = lambda v: (q*(sx + v[0]*f[0] + f[1]), -.05 + v[1]*f[0], sz + v[2]*f[0])
            if i: E.append((max(t, ks[i-1][0] + dur + .01), E[-1][1])); H.append((max(t, ks[i-1][0] + dur + .01), H[-1][1]))
            E.append((t + (dur if i else 0), c(e))); H.append((t + (dur if i else 0), c(h)))
        K(getattr(r, "e" + n), "location", E); K(getattr(r, "h" + n), "location", H)
def goyang(r, t0=0, t1=None, kuat=3, tempo=.55):
    """Badan bergoyang santai (idle/bicara) + bernapas."""
    t1 = t1 or _D; n = int((t1 - t0)/tempo) + 1; K(r.bd, "rotation_euler", [(t0 + i*tempo, (0, kuat*(1 if i % 2 else -1), 3*math.sin(i))) for i in range(n + 1)], deg=True); napas(r.bd, _D)
def lompat(r, ts, tinggi=.5):
    """Lompatan pada detik-detik ts."""
    x, y, z = r.root.location; k = [(0, (x, y, z))]
    for t in ts: k += [(t, (x, y, z)), (t + .16, (x, y, z + tinggi)), (t + .32, (x, y, z)), (t + .38, (x, y, z - .05)), (t + .45, (x, y, z))]
    K(r.root, "location", k)
def masuk(r, t, dari=5, dur=.45):
    """Meluncur masuk dari samping (dari>0 kanan, <0 kiri)."""
    x, y, z = r.root.location; K(r.root, "location", [(0, (x + dari, y, z)), (t, (x + dari, y, z)), (t + dur*.8, (x - dari*.04, y, z)), (t + dur, (x, y, z))])
def tatap(r, ks):
    """[(detik, "depan|kiri|kanan|atas|bawah" atau (naik-turun, kiri-kanan))]"""
    N = dict(depan=(0, 0), kiri=(4, -28), kanan=(4, 28), atas=(-24, 0), bawah=(22, 0)); v = []
    for i, (t, n) in enumerate(ks):
        p = N.get(n, n) if isinstance(n, str) else n
        if i: v.append((t - .08, v[-1][1], v[-1][2]))
        v.append((t, *p))
    lihat(r, v)
def setrum(r, t0, t1, x, z, jarak=.95):
    """Badan bergetar + kilatan di sekeliling titik (x, z) dari t0 sampai t1."""
    random.seed(3); n = range(0, int((t1 - t0)*FPS), 2); K(r.bd, "location", [(0, (0, 0, 0))] + [(t0 + f/FPS, (random.uniform(-.05, .05), 0, random.uniform(0, .06))) for f in n] + [(t1, (0, 0, 0))], interp="CONSTANT")
    for i, (a, b, q) in enumerate(((-1, .6, 20), (-1.05, -.4, -40), (1.05, .8, -25), (1, -.3, 40), (0, 1.35, 10))): petir(None, (x + a*jarak, -1.0, z + b*jarak), q, 1.2, t1, i, lo=t0)

# ---------- lokasi ----------
def ruang(dinding="#cfe0ea", lantai="#e9d3a4", lis="#c98b4e", pola=None, warna_pola=None, x=0):
    """Dalam ruangan. pola dinding: None|garis|ubin|wainscot."""
    box((x, 2.6, 4), (16, .1, 14), dinding, bevel=0, line=0); box((x, -3, -.06), (16, 11.2, .12), lantai, bevel=0); wp = warna_pola or _gelap(dinding, .93)
    for i in range(-8, 9): box((x + i*.95, -3, .003), (.025, 11, .01), _gelap(lantai, .88), bevel=0, line=0)
    if pola == "garis": [box((x + i*1.2, 2.54, 4), (.6, .02, 14), wp, bevel=0, line=0) for i in range(-6, 7)]
    if pola == "ubin": [box((x + i*.75, 2.54, 2), (.03, .02, 4), wp, bevel=0, line=0) for i in range(-10, 11)]; [box((x, 2.54, k*.67), (16, .02, .03), wp, bevel=0, line=0) for k in range(1, 6)]
    if pola == "wainscot": box((x, 2.5, 1.1), (16, .08, 2.2), wp, bevel=0, line=.02)
    box((x, 2.48, .14), (16, .1, .28), lis, bevel=.03)
def sinar(c1="#ffc93c", c2="#ff9f2e", putar=9, z=2.6, panggung=None):
    """Latar poster sinar berputar. panggung="#warna" menambah podium bundar (lantai tetap z=0)."""
    import bmesh
    box((0, 4, 3), (40, .1, 40), c1, bevel=0, line=0, flat=True, shadow=False); sb = empty((0, 3.8, z))
    for k in range(12):
        me = bpy.data.meshes.new("w"); b = bmesh.new(); a0 = math.radians(k*30); a1 = a0 + math.radians(15); b.faces.new([b.verts.new(p) for p in ((0, 0, 0), (16*math.cos(a0), 0, 16*math.sin(a0)), (16*math.cos(a1), 0, 16*math.sin(a1)))]); b.to_mesh(me); o = bpy.data.objects.new("w", me); S.collection.objects.link(o); finish(o, c2, sb, line=0, flat=True, smooth=False, shadow=False)
    K(sb, "rotation_euler", [(0, (0, 0, 0)), (_D, (0, putar*_D, 0))], deg=True, interp="LINEAR")
    if panggung: cyl((0, .2, -.32), 2.9, .6, panggung, bevel=.05); cyl((0, .2, -.02), 2.6, .06, "#fff4d8", bevel=.01)
def luar(langit="#8fd3f0", tanah="#7cc46a", waktu="siang", kota=True, z=0):
    """Luar ruangan. waktu: siang|sore|malam (malam: bulan + bintang + jendela menyala)."""
    langit = dict(siang=langit, sore="#ffb27a", malam="#1c2350")[waktu]; box((0, 9, 6), (46, .1, 40), langit, bevel=0, line=0, flat=True, shadow=False); box((0, -1, z - .3), (40, 20, .6), tanah if waktu != "malam" else _gelap(tanah, .45), bevel=0)
    if waktu == "malam":
        ball((2.0, 8.6, 9.2), (.8, .1, .8), "#fff2b8", line=0, flat=True, shadow=False); ball((2.35, 8.4, 9.4), (.7, .1, .7), langit, line=0, flat=True, shadow=False); random.seed(1)
        for i in range(40): ball((random.uniform(-6, 6), 8.7, random.uniform(3, 12)), (.035,)*3, "#ffffff", line=0, flat=True, shadow=False)
    else:
        ball((2.3, 8.6, 9.4), (.8, .1, .8), "#ffe14a" if waktu == "siang" else "#ff6b4a", line=.03, flat=True, shadow=False)
        for x, h, s, v in ((-2.6, 8.2, 1.0, .1), (1.2, 7.2, .7, .16), (3.6, 8.8, .8, .12)):
            c = empty((x, 8.2, h)); [ball((a*s, 0, b*s), (q*s, .2, q*s), "#ffffff", c, line=.02, flat=True, shadow=False) for a, b, q in ((-.5, 0, .35), (0, .15, .5), (.5, 0, .38))]; K(c, "location", [(0, (x, 8.2, h)), (_D, (x + v*_D, 8.2, h))], interp="LINEAR")
    if kota:
        W = ("#e8d9c0", "#d8b4a0", "#b9cbd8", "#c9d8b0", "#e0c4d0") if waktu != "malam" else ("#2b3366", "#343c75", "#252c5a", "#2f376c", "#29305f"); random.seed(5)
        for i in range(-5, 6):
            h = random.uniform(1.2, 2.6); box((i*1.5, 6.5, z + h/2), (1.3, .6, h), W[i % 5], bevel=.02, shadow=False); o = cyl((i*1.5, 6.5, z + h + .3), 1.05, .6, "#c4553f" if waktu != "malam" else "#1a2048", r2=.05, shadow=False, bevel=0); o.rotation_euler = (0, 0, math.radians(45))
            for a in (-.3, .3): box((i*1.5 + a, 6.15, z + h*.55), (.28, .05, .32), "#fff6c9" if waktu != "malam" or (i + (a > 0)) % 2 else "#ffd23f", bevel=.01, line=.014, shadow=False)

# ---------- properti ----------
def meja(loc, w=2.4, h=1.1, d=1.1, warna="#c98b4e"):
    e = empty(loc); box((0, 0, h - .06), (w, d, .12), warna, e)
    for x in (-w/2 + .15, w/2 - .15):
        for y in (-d/2 + .15, d/2 - .15): box((x, y, (h - .12)/2), (.13, .13, h - .12), _gelap(warna), e, bevel=.02)
    return e
def stopkontak(loc, s=1.0, parent=None):
    e = empty(loc, parent); e.scale = (s,)*3; box((0, 0, 0), (.8, .12, .8), "#ffffff", e, bevel=.08); cyl((0, -.07, 0), .28, .05, "#e6ebee", e, rot=(90, 0, 0), line=.018); [cyl((x, -.1, 0), .05, .03, "#22222a", e, rot=(90, 0, 0), line=0) for x in (-.13, .13)]; return e
def terminal(loc, n=5, parent=None, warna="#ffffff"):
    e = empty(loc, parent); w = n*.62 + .3; box((0, 0, .12), (w, .7, .24), warna, e, bevel=.07)
    for i in range(n): x = (i - (n - 1)/2)*.62; cyl((x, 0, .25), .23, .04, "#dfe6ea", e, line=.016); [cyl((x + a, 0, .28), .04, .02, "#22222a", e, line=0) for a in (-.09, .09)]
    return e
def kabel(pts, warna="#2b2b33", r=.05): return tube(pts, r, warna)
def papan(teks, loc, w=2.0, h=.8, warna="#fff8e2", tinta="#22222a", ukuran=.3, parent=None):
    """Papan bertulisan (boleh \\n)."""
    e = empty(loc, parent); box((0, 0, 0), (w, .1, h), warna, e, bevel=.05); b = teks.split("\n"); [text(t, (0, -.07, (len(b) - 1)*ukuran*.58 - i*ukuran*1.16), ukuran, tinta, e) for i, t in enumerate(b)]; return e
def muncul(o, t0, t1=None, s=1.0):
    """Benda/empty muncul memantul di t0, hilang di t1."""
    k = [(0, (.001,)*3), (t0, (.001,)*3), (t0 + .14, (1.25*s,)*3), (t0 + .24, (s,)*3)]
    if t1: k += [(t1, (s,)*3), (t1 + .12, (.001,)*3)]
    K(o, "scale", k)
def tanda(jenis, loc, t0, t1=None, s=1.0):
    """Tanda "ok" (centang hijau), "x" (silang merah), "!" atau "?" yang muncul memantul."""
    e = empty(loc)
    if jenis == "ok": tube([(-.34, 0, .02), (-.08, 0, -.26), (.42, 0, .36)], .095, "#33c95a", e, line=.04, smooth=False, shadow=False)
    elif jenis == "x": [tube([(-.3*q, 0, .3), (.3*q, 0, -.3)], .1, "#ff3b30", e, line=.04, smooth=False, shadow=False) for q in (-1, 1)]
    else: text(jenis, (0, 0, 0), 1.1, "#ffd23f", e); text(jenis, (.03, .04, -.04), 1.22, "#15131a", e)
    muncul(e, t0, t1, s); return e
def angka(loc, ks, ukuran=.6, warna="#ff8a7a", parent=None):
    """Teks yang berganti: ks = [(detik, "teks"), ...]"""
    for i, (t, v) in enumerate(ks): o = text(v, loc, ukuran, warna, parent); K(o, "scale", [(0, (1,)*3 if t <= 0 else (.001,)*3)] + ([(t, (1,)*3)] if t > 0 else []) + ([(ks[i+1][0], (.001,)*3)] if i + 1 < len(ks) else []), interp="CONSTANT")
def bohlam(loc, nyala=((0, 1),), s=1.0, parent=None):
    """Lampu gantung; nyala = [(detik, 1/0)]"""
    e = empty(loc, parent); e.scale = (s,)*3; tube([(0, 0, 3), (0, 0, .5)], .025, "#2b2b33", e, line=.01); cyl((0, 0, .42), .14, .24, "#8c94a0", e); ball((0, 0, .08), (.3, .3, .32), "#8d8f86", e); a = ball((0, 0, .08), (.31, .31, .33), "#ffe98a", e, flat=True, shadow=False); g = empty((0, -.1, .08), e)
    [box((0, 0, .58), (.06, .03, .22), "#ffd23f", empty((0, 0, 0), g, (0, k*45, 0)), bevel=.02, flat=True, shadow=False, line=.012) for k in range(8) if k not in (0,)]
    for o in (a, g): K(o, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in nyala], interp="CONSTANT")
    return e
def api(loc, t0, t1=None, s=1.0):
    e = empty(loc)
    for i, (x, h, c) in enumerate(((-.2, .7, "#ff7a1a"), (.2, .8, "#ff7a1a"), (0, 1.1, "#ff4a1c"), (0, .6, "#ffd23f"))): f = empty((x, -.05*i, 0), e); o = ball((0, 0, h*.4), (.2, .12, h*.5), c, f, line=.02 if i < 3 else 0, flat=True, shadow=False); K(f, "scale", [(j*.11, (1, 1, 1.2 if (j + i) % 2 else .8)) for j in range(int(_D/.11) + 1)])
    muncul(e, t0, t1, s); return e
def asap(parent, z=1.2, s=1.6): steam(parent, z, 2, s, _D + 1)
def panah(loc, sudut, t0, t1=None, warna="#ff3b30", s=1.0):
    """Panah menunjuk ke kanan, diputar 'sudut' derajat."""
    e = empty(loc, rot=(0, sudut, 0)); box((-.3, 0, 0), (.7, .1, .16), warna, e, bevel=.02, flat=True, shadow=False); cyl((.2, 0, 0), .26, .42, warna, e, r2=.01, rot=(0, 90, 0), bevel=0, flat=True, shadow=False); muncul(e, t0, t1, s); return e
