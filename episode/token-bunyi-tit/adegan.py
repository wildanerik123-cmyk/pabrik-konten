import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
EKS.update(senang=(-54, .09, 6), marah=(-30, -.02, -22), curiga=(-26, .02, -12), sinis=(-10, .03, -10), sedih=(-26, .04, 26), ngantuk=(4, 0, 8))
RATA = dict(line=0, flat=True, shadow=False)
MARUN, MARUN2, EMAS, KRIM, PINK, UNGU = "#a81e3c", "#86142e", "#ffc53d", "#fff1d6", "#ff5fb0", "#c93a8c"
LCD, TINTA, KUNING, MERAH = "#bfe8a0", "#22222a", "#ffd91a", "#ff3b30"
def saklar(o, ks): K(o, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in ks], interp="CONSTANT")
def tit(t, n=3, d=.26): return [t + i*d for i in range(n)]

def meti(loc, yaw=0, s=1.0, layar=((0, "5.0"),), merah=True, mik=True):
    """Diva Meti: meteran token bergaun panggung, layar sisa kWh di perut, sanggul merah muda, mik di tangan kanan layar."""
    r = benda(loc, yaw, "kotak", 1.6, 2.6, KRIM, lengan=PINK, kaki="#e8b48a", sepatu=EMAS, kelopak="#e58ac0", alis_="#6b1f4a", bulu=True, muka=.73, pipi="#ff9dbf"); b = r.bd
    o = cyl((0, .04, -.16), 1.12, .62, PINK, b, r2=.78, bevel=.05); o.data.transform(Matrix.Diagonal((1, .62, 1, 1)))
    for i in range(7): ball((-.93 + i*.31, -.52 - .1*math.cos((i - 3)*.45), -.42), (.19, .13, .12), "#ffd0e8", b, line=.018)
    box((0, -.37, .62), (1.16, .06, .44), "#3b3550", b, bevel=.05, line=.018); box((0, -.41, .62), (1.02, .03, .32), LCD, b, bevel=.02, **RATA)
    angka((-.12, -.44, .62), list(layar), .26, TINTA, b); text("kWh", (.34, -.44, .58), .13, TINTA, b)
    for i in range(6): box((-.4 + i*.16, -.38, .28), (.11, .05, .1), "#8a86a8", b, bevel=.02, line=.01)
    for x, z, q in ((-.52, 2.72, .33), (.52, 2.72, .33), (0, 2.84, .44), (-.25, 3.1, .3), (.27, 3.1, .3)): ball((x, .08, z), (q, q*.85, q), UNGU, b)
    for i in range(5): ball((-.44 + i*.22, -.36, 2.68 + .1*(2 - abs(i - 2))), (.07, .06, .07), EMAS, b, line=.014)
    for q in (-1, 1): ball((q*.84, -.1, 1.45), (.09, .09, .12), EMAS, b, line=.014)
    ball((.62, -.38, 2.38), (.09, .05, .09), "#6b2a2a", b, line=.012); L = ball((.62, -.42, 2.38), (.1, .05, .1), MERAH, b, **RATA)
    if merah: saklar(L, [(i*.26, i % 2 == 0) for i in range(int(DUR()/.26) + 1)])
    else: saklar(L, [(0, 0)]); ball((.62, -.41, 2.38), (.1, .05, .1), "#4be07a", b, **RATA)
    if mik: p = empty((0, -.1, .05), r.hR, (0, -18, 0)); cyl((0, 0, .14), .06, .5, "#3b3550", p, r2=.08, line=.016); ball((0, 0, .46), (.15,)*3, "#c9ced8", p, line=.018)
    r.root.scale = (s,)*3; r.mw = (.85, .3); r.mo.scale = (.85, 1, .3); return r
MIK = ((.36, -.45, -.3), (-.2, -.9, -.02))
def nyanyi(r, ts):
    """Mulut terbuka lebar tiap nada 'tit'."""
    w, h = r.mw; k = [(0, (w, 1, h))]
    for t in ts: k += [(max(.005, t - .03), (w, 1, h)), (t + .03, (.75, 1, 1.45)), (t + .15, (.75, 1, 1.35)), (t + .2, (w, 1, h))]
    K(r.mo, "scale", k)
def nada(x, y, z, ts, arah=1, teks="TIT!", warna=EMAS, uk=.42, jauh=1.1):
    """Huruf bunyi 3D melayang naik."""
    for i, t in enumerate(ts):
        e = empty((x, y, z), None, (0, -8 + 16*(i % 2), 0)); text(teks, (0, 0, 0), uk, warna, e); q = text(teks, (.035, .04, -.035), uk*1.03, "#3a0a18", e)
        K(e, "location", [(t, (x, y, z)), (t + .7, (x + arah*(jauh + .2*i), y, z + .55 + .3*(i % 3)))]); K(e, "scale", [(0, (.001,)*3), (max(.01, t - .01), (.001,)*3), (t + .1, (1.15,)*3), (t + .5, (1,)*3), (t + .75, (.001,)*3)])
def kawe(loc, s=1.0, stik=None, wajah="senang"):
    """Penonton kWh: kotak energi kuning mungil."""
    e = empty(loc); b = empty((0, 0, 0), e); box((0, 0, .48), (.66, .42, .74), KUNING, b, bevel=.16, line=.022)
    for q in (-1, 1):
        ball((q*.15, -.21, .62), (.1, .05, .12), "#ffffff", b, line=.01, shadow=False); ball((q*.15, -.26, .62), (.045, .02, .06), "#17151c", b, **RATA); ball((q*.16, -.05, .07), (.12, .16, .08), "#e08a1a", b, line=.016)
    ball((0, -.22, .44), (.08, .03, .05 if wajah == "senang" else .025), "#8c1630", b, **RATA); text("kWh", (0, -.235, .28), .16, TINTA, b)
    if stik: a = empty((.32, -.1, .5), b); tube([(0, 0, 0), (.14, -.05, .22)], .05, "#e08a1a", a, line=.014); cyl((.16, -.07, .48), .05, .5, stik, a, line=.014, flat=True); K(a, "rotation_euler", [(i*.25, (0, 22 if (i + int(loc[0]*3)) % 2 else -22, 0)) for i in range(int(DUR()/.25) + 2)], deg=True)
    e.scale = (s,)*3; return e
def joget(e, fase=0, tempo=.3, h=.09):
    x, y, z = e.location; K(e, "location", [(i*tempo, (x, y, z + (h if (i + fase) % 2 else 0))) for i in range(int(DUR()/tempo) + 2)])

def tirai(x=0, y=2.6, c1=MARUN, c2=MARUN2):
    box((x, y + .5, 4), (18, .1, 16), c2, bevel=0, line=0)
    for i in range(-7, 8): ball((x + i*.72, y, 4), (.4, .3, 8), c1 if i % 2 else _gelap2(c1), line=0)
def _gelap2(c): return "#8f1832" if c == MARUN else "#1f1c45"
def panggung(sorot=True, x=0):
    tirai(x); box((x, -1.5, -.15), (18, 9, .3), "#c98444", bevel=0)
    for i in range(-7, 8): box((x + i*.9, -1.5, .003), (.03, 9, .01), "#a8692f", bevel=0, line=0)
    for i in range(7): ball((x - 2.4 + i*.8, 1.9, 6.1 + .12*abs(i - 3)), (.16,)*3, "#fff0a0" if i % 2 else EMAS, line=.016, flat=True, shadow=False)
    for q in (-1, 1): ball((x + q*3.0, 1.6, 3.0), (.85, .3, 5), "#c22a4c"); cyl((x + q*2.9, 1.3, 2.2), .6, .16, EMAS, r2=.6)
    if sorot: cyl((x, .2, .01), 1.9, .03, "#ffe2a8", line=0, flat=True, shadow=False, bevel=0)
KURSI = [(x, 3.0 - j*1.25, 2.35 - j*.9) for j in range(3) for x in (-1.68, -.56, .56, 1.68)]
def gedung():
    """Gedung konser dilihat dari panggung: tiga undakan kursi."""
    box((0, 5, 4), (20, .1, 18), "#3d1230", bevel=0, line=0, flat=True)
    for i in range(6): ball((-2.5 + i, 4.6, 5.9 + .2*(i % 2)), (.13,)*3, "#ffe9a8", **RATA)
    for j in range(3): box((0, 3.25 - j*1.25, 2.35 - j*.9 - 1.5), (18, 1.26, 3.0), ("#6a2044", "#7a2750", "#8a2f5c")[j], bevel=0, line=.02)
    box((0, -3.2, -.1), (18, 8.5, .3), "#5a1a3c", bevel=0)
    for x, y, z in KURSI: box((x, y + .3, z + .5), (.94, .16, 1.15), MARUN, bevel=.1); box((x, y, z + .06), (.9, .6, .16), "#c22a4c", bevel=.06); [box((x + q*.48, y - .02, z + .28), (.1, .6, .12), EMAS, bevel=.03, line=.016) for q in (-1, 1)]
def layar_sisa(loc, ks, s=1.0):
    e = empty(loc); box((0, 0, 0), (2.5, .14, .66), "#3b3550", e, bevel=.08); box((0, -.08, 0), (2.3, .02, .48), LCD, e, bevel=.03, **RATA); text("SISA", (-.72, -.1, 0), .25, TINTA, e); text("kWh", (.78, -.1, -.03), .21, TINTA, e); angka((.1, -.1, 0), ks, .38, "#b3122a", e); e.scale = (s,)*3; return e

def penanak(loc, yaw=0, s=1.0):
    r = benda(loc, yaw, "tabung", 1.7, 2.1, "#f4fbf8", lengan="#39a894", kaki="#39a894", sepatu="#ff8a6a", kelopak="#a8dccf", alis_="#1f5a50", bulu=True, muka=.66); b = r.bd
    for z, w, h, c in ((2.14, .86, .16, "#39a894"), (.12, .87, .22, "#39a894")): o = cyl((0, .06, z), w, h, c, b, bevel=.05); o.data.transform(Matrix.Diagonal((1, .62, 1, 1)))
    ball((0, .06, 2.32), (.18, .14, .13), "#ff8a6a", b); box((0, -.5, .5), (.62, .08, .3), "#39a894", b, bevel=.06, line=.018); ball((-.13, -.55, .5), (.07, .03, .07), "#ff5a3a", b, **RATA); ball((.13, -.55, .5), (.07, .03, .07), "#ffe14a", b, **RATA)
    steam(b, 2.5, 2, 1.5, DUR() + 1); r.root.scale = (s,)*3; r.mo.scale = (r.mw[0], 1, r.mw[1]); return r
def kulkas(loc, yaw=0, s=1.0):
    r = benda(loc, yaw, "kotak", 1.45, 2.9, "#7cc4ea", lengan="#4f9cc8", kaki="#4f9cc8", sepatu="#2f4f7a", kelopak="#64b0d8", muka=.77); b = r.bd
    box((0, -.36, 1.3), (1.46, .05, .06), "#3f7fa8", b, bevel=.01, line=0); box((.52, -.42, .8), (.1, .12, .62), "#eaf6ff", b, bevel=.04, line=.018); r.root.scale = (s,)*3; r.mo.scale = (.8, 1, .3); return r
def voltan_(loc, yaw=0, **k): return orang(loc, yaw, **k)
def bantal(r, t):
    for q in (-1, 1):
        e = empty((q*.66, -.1, .42), r.hd, (0, q*6, 0)); ball((0, 0, 0), (.3, .34, .5), "#ffffff", e); ball((q*.06, -.12, .0), (.24, .26, .3), "#bfe0ff", e, line=0, shadow=False); muncul(e, t)

@adegan(1)      # diva di panggung, satu lagu
def satu():
    s, c, g, B = TD("1a", "satu"), TD("1a", "cuek"), TD("1a", "gelap"), T0("1b"); panggung(); r = meti((0, -.4, 1.0)); ts = tit(.08) + tit(s + .1, 3) + tit(c + .1, 3); ts = [t for t in ts if t < B - .3]
    nyanyi(r, ts); nada(1.2, -1.0, 2.9, ts[:3] + ts[3:6], 1, jauh=.5); nada(-1.25, -1.0, 2.9, ts[1:3] + ts[6:], -1, jauh=.5)
    ekspresi(r, [(0, "senang"), (s, "biasa"), (c, "sedih"), (g, "kaget"), (B - .1, "senang")]); pose(r, "R", [(0, MIK)]); pose(r, "L", [(0, "angkat"), (s, "samping"), (c, "dada"), (g, "kepala"), (B - .1, "depan")]); goyang(r, tempo=.3, kuat=4); tatap(r, [(0, "depan"), (c, "kiri"), (g, "depan")])
    w, h = r.mw; e0 = T0("1b"); K(r.mo, "scale", [(e0 - .04, (w, 1, h))] + [(e0 + i/FPS, (1 - .12*v, 1, h + 1.1*v)) for i, v in enumerate(ENV("1b")[1]) if i % 2 == 0] + [(T1("1b") + .06, (w, 1, h))])
    for i in range(5): k = kawe((-1.8 + i*.9, -3.0, 0), .8); joget(k, i); k.rotation_euler = (0, 0, math.radians(180))
    kam([(0, 9.6, 0, 2.75), (.85, 9.9, 0, 2.7), (s, 14.2, 0, 2.25), (B - .15, 14.6, 0, 2.25), (B + .15, 11, 0, 2.5), (DUR(), 10.4, 0, 2.55)])

@adegan(2)      # meteran di teras rumah
def dua():
    m, a, q, B = TD("2a", "meteran"), TD("2a", "arti"), TD("2a", "sisa"), T0("2b"); ruang("#ffe0a8", "#9fd08a", "#d98a5a", pola="wainscot", warna_pola="#f2b98a")
    # jendela + atap kecil
    box((1.25, 2.45, 3.1), (1.7, .1, 1.5), "#9adcf2", bevel=.02); [box((1.25 + v*.85, 2.36, 3.1), (.13, .12, 1.7), "#ffffff") for v in (-1, 0, 1)]; [box((1.25, 2.36, 3.1 + v*.78), (1.85, .14, .13), "#ffffff") for v in (-1, 1)]
    # kotak meteran = panggung mini
    box((-.95, .9, 2.0), (2.3, .5, 3.9), "#8a4a3a", bevel=.08); box((-.95, .62, 2.0), (2.05, .1, 3.6), MARUN, bevel=.03); [ball((-.95 + v*.9, .45, 2.1), (.2, .15, 1.75), "#c22a4c") for v in (-1, 1)]; box((-.95, .2, .28), (2.4, 1.1, .2), EMAS, bevel=.05)
    for i in range(6): ball((-1.9 + i*.38, .35, 3.95), (.1,)*3, "#fff0a0" if i % 2 else "#ff9ad0", line=.014, flat=True, shadow=False)
    r = meti((-.95, .0, 1.1), 4, .74, [(0, "9.0"), (a, "7.0"), (q, "5.0")]); ts = tit(a - .1) + tit(B - .15); nyanyi(r, ts); nada(-.3, -.9, 2.7, ts, 1, uk=.34, jauh=.9); ekspresi(r, [(0, "senang"), (a, "panik"), (B + .5, "sedih")]); pose(r, "R", [(0, MIK)]); pose(r, "L", [(0, "angkat"), (m, "pinggang"), (a, "depan"), (q, "pegang"), (B, "depan")]); goyang(r, tempo=.35, kuat=4); tatap(r, [(0, "depan"), (a, "kanan"), (q, "depan"), (B, "kanan")])
    w = papan("METERAN TOKEN", (-.85, -2.0, .27), 2.2, .42, EMAS, ukuran=.2); muncul(w, m, a - .25)
    v = voltan_((1.25, -.5, 0), -8); masuk(v, a - .5, 4, .5); ekspresi(v, [(0, "biasa"), (q, "sinis"), (B + 1.0, "senang")]); bicara(v, [ENV("2b")]); goyang(v, tempo=.5); pose(v, "L", [(0, "pinggang"), (B - .1, "depan"), (B + .5, "tunjuk")]); pose(v, "R", [(0, "samping"), (B, "jempol")]); tatap(v, [(0, "kiri"), (B, "depan"), (B + .9, "kiri")])
    kam([(0, 11.5, -.9, 2.35), (m, 11, -.9, 2.3), (a - .3, 11.6, -.7, 2.3), (a + .2, 14.8, 0, 2.3), (B, 14, .1, 2.25), (DUR(), 13.2, .2, 2.2)])

@adegan(3)      # penonton kWh
def tiga():
    n, h, b = TD("3a", "nama"), TD("3a", "hitung"), TD("3a", "bukan"); gedung(); W = ("#7df9ff", "#ff9ad0", "#9dff8a")
    for i, (x, y, z) in enumerate(KURSI): k = kawe((x, y - .05, z + .12), 1.15, W[i % 3]); joget(k, i, .3, .16)
    w = papan("1 PENONTON = 1 kWh", (0, -1.9, .45), 3.4, .6, "#ffffff", ukuran=.27); muncul(w, n - .05, h + .1); layar = layar_sisa((0, -1.9, .48), [(0, "12")], 1.15); muncul(layar, h + .2, None, 1.15)
    u = empty((0, -2.2, 2.1)); box((0, 0, 0), (2.3, .1, 1.15), "#f08a9a", u, bevel=.06); box((0, -.06, 0), (2.05, .02, .92), "#ffd0d6", u, bevel=.03, line=.012, shadow=False); text("Rp", (0, -.09, 0), .6, "#a8243c", u); [ball((v*.78, -.08, 0), (.14, .02, .14), "#f08a9a", u, **RATA) for v in (-1, 1)]; muncul(u, b - .12, None, .95); K(u, "rotation_euler", [(0, (0, -14, 0)), (b, (0, -14, 0)), (b + .25, (0, 6, 0)), (DUR(), (0, 9, 0))], deg=True)
    tanda("x", (.95, -2.5, 1.75), b + .25, None, 1.25)
    kam([(0, 12, 0, 3.0), (n, 15.0, 0, 2.3), (b - .1, 14.8, 0, 2.3), (DUR(), 14.0, 0, 2.25)])

@adegan(4)      # diajak pulang
def empat():
    a, p, B = TD("4a", "alat"), TD("4a", "pulang"), T0("4b"); gedung(); W = ("#7df9ff", "#ff9ad0", "#9dff8a"); E = DUR()
    pergi = {8: (p, -1), 11: (p + .25, 1), 9: (p + .55, -1), 5: (B + .1, 1), 10: (B + .45, 1), 6: (B + .9, 1), 4: (B + 1.2, -1)}; hit = []
    for i, (x, y, z) in enumerate(KURSI):
        k = kawe((x, y - .05, z + .12), 1.15, W[i % 3] if i not in pergi else None); z += .12; y -= .05
        if i not in pergi: joget(k, i, .35, .1); continue
        t, q = pergi[i]; hit.append(t); K(k, "location", [(0, (x, y, z)), (t, (x, y, z)), (t + .16, (x + q*.1, -1.0, z + .9)), (t + .38, (x + q*.3, -2.3, .05))] + [(t + .38 + .16*j, (x + q*(.3 + .5*j), -2.3, .05 + (.35 if j % 2 else 0))) for j in range(1, 9)])
    layar_sisa((0, -3.1, .42), [(0, "12")] + [(t + .2, str(11 - j)) for j, t in enumerate(sorted(hit))], 1.0)
    f = kulkas((-1.5, -1.5, .78), 10, .78); masuk(f, max(.05, a - .3), -4, .4); ekspresi(f, [(0, "senang")]); goyang(f, tempo=.35); pose(f, "R", [(0, "depan"), (p, "angkat")]); pose(f, "L", [(0, "samping")]); tatap(f, [(0, "kanan")])
    r = penanak((1.35, -1.5, .8), -8, .84); masuk(r, max(.1, a), 4, .4); ekspresi(r, [(0, "senang"), (B + .8, "biasa"), (B + 1.3, "senang")]); bicara(r, [ENV("4b")], big=1.2); goyang(r, tempo=.4); pose(r, "L", [(0, "depan"), (p, "angkat"), (B, "depan"), (B + .7, "angkat")]); pose(r, "R", [(0, "pinggang")]); tatap(r, [(0, "kiri"), (B + .4, "depan")])
    kam([(0, 15.4, 0, 2.2), (B - .15, 15, 0, 2.15), (B + .2, 13.8, .2, 2.0), (E, 13.4, .2, 2.0)])

@adegan(5)      # telinga ditutup bantal
def lima():
    l, t = TD("5a", "lagu"), TD("5a", "tutup"); ruang("#7ecfc4", "#e9c890", "#4f9a90", pola="garis", warna_pola="#6fc0b5")
    # AC, lampu, TV: semuanya menyala
    c = empty((-1.05, 2.2, 3.75)); box((0, 0, 0), (1.7, .5, .6), "#ffffff", c, bevel=.12); box((0, -.27, -.18), (1.4, .05, .1), "#9ab0bd", c, bevel=.02, line=0); ball((.6, -.27, .1), (.05, .02, .05), "#4be07a", c, **RATA)
    for i in range(3): o = empty((-1.5 + i*.45, 1.9, 3.2)); tube([(0, 0, 0), (.1, 0, -.2), (-.08, 0, -.4), (.05, 0, -.6)], .035, "#ffffff", o, **RATA); K(o, "scale", [(j*.25, (1, 1, 1 if (j + i) % 2 else .4)) for j in range(int(DUR()/.25) + 2)])
    bohlam((1.35, 1.2, 3.75), s=1.1)
    box((.35, .9, 1.25), (3.2, .5, 1.9), "#ff8a5a", bevel=.25); box((.35, .1, .5), (3.2, 1.6, .75), "#ff9d6e", bevel=.2); [box((.35 + q*1.55, .05, .85), (.45, 1.7, 1.1), "#f0764a", bevel=.18) for q in (-1, 1)]
    v = voltan_((.35, .1, -.12), 0, sit=True); ekspresi(v, [(0, "biasa"), (l, "marah"), (t, "marah"), (t + .9, "senang")]); goyang(v, tempo=.28, kuat=3); pose(v, "LR", [(0, "samping"), (l, "pegang"), (t - .1, "kepala")]); bantal(v, t); tatap(v, [(0, "depan"), (l - .1, "kiri"), (t + .5, "depan")]); K(v.mo, "scale", [(0, (.7, 1, .12)), (l, (.5, 1, .5)), (t + .9, (.8, 1, .25))])
    # bunyi beterbangan dari kiri, memantul di bantal
    N = int((DUR() - l)/.3)
    for i in range(N):
        a = l - .1 + i*.3; e = empty((-4, -1.3, 2.3)); text("TIT!", (0, 0, 0), .46, EMAS, e); text("TIT!", (.04, .05, -.04), .48, "#3a0a18", e); z = 2.35 + .35*math.sin(i*2); K(e, "location", [(0, (-4, -1.3, z)), (a, (-4, -1.3, z)), (a + .35, (-.75, -1.3, z)), (a + .7, (-2.1, -1.5, z + .9)), (a + 1.0, (-4, -1.5, z))]); K(e, "rotation_euler", [(a + .35, (0, 0, 0)), (a + .8, (0, -60, 0))], deg=True)
    layar_sisa((.1, -2.4, .42), [(0, "4"), (l + .2, "3"), (t, "2"), (t + 1.1, "1")], 1.05)
    kam([(0, 14.8, 0, 2.3), (l, 14.2, 0, 2.3), (t, 12.6, .1, 2.2), (DUR(), 11.6, .15, 2.2)])

@adegan(6)      # penonton terakhir, lalu gelap
def enam():
    a, p, B = TD("6b", "akhir"), TD("6b", "pulang"), T0("6b"); H = T1("6b") + .35; panggung(sorot=False); r = meti((-.85, -.2, .95), 6, .92, [(0, "1.0"), (p, "0.5"), (H - .15, "0.0")]); ekspresi(r, [(0, "panik"), (B, "sedih"), (p, "panik")]); bicara(r, [ENV("6a")], big=1.3); pose(r, "R", [(0, MIK), (B, "depan")]); pose(r, "L", [(0, "kepala"), (B, "dada"), (p, "depan")]); goyang(r, tempo=.3, kuat=4); tatap(r, [(0, "depan"), (.9, (16, 30)), (T1("6a"), "kanan")])
    box((1.2, .55, .85), (1.2, .18, 1.5), MARUN, bevel=.1); box((1.2, .1, .38), (1.15, .8, .2), "#c22a4c", bevel=.06); [box((1.2 + q*.6, .05, .68), (.12, .8, .14), EMAS, bevel=.03) for q in (-1, 1)]; [box((1.2 + q*.45, .1, .14), (.12, .6, .3), EMAS, bevel=.02) for q in (-1, 1)]
    k = kawe((1.2, -.05, .48), 1.35, "#7df9ff", "datar"); K(k, "location", [(i*.3, (1.2, -.05, .48 + (.08 if i % 2 else 0))) for i in range(int(a/.3))] + [(a, (1.2, -.05, .48)), (a + .15, (1.3, -.6, 1.2)), (a + .32, (1.4, -1.0, .02))] + [(a + .32 + j*.15, (1.4 + j*.42, -1.0, .02 + (.35 if j % 2 else 0))) for j in range(1, 9)])
    # gelap gulita: tinggal mata
    g = empty((0, -6.1, 2.3)); box((0, 0, 0), (14, .05, 14), "#0c0b1c", g, bevel=0, **RATA); saklar(g, [(0, 0), (H, 1)])
    for x, z, s in ((-.3, 2.15, .6),):
        for q in (-1, 1): e = empty((x + q*.3*s, -6.3, z)); ball((0, 0, 0), (.25*s, .05, .27*s), "#ffffff", e, **RATA); o = ball((0, -.06, 0), (.1*s, .03, .12*s), "#17151c", e, **RATA); K(o, "location", [(H, (0, -.06, 0)), (H + .5, (0, -.06, 0)), (H + .6, (.06, -.06, 0)), (H + 1.0, (.06, -.06, 0))]); K(e, "scale", [(0, (.001,)*3), (H + .05, (.001,)*3), (H + .08, (1, 1, 1)), (H + .38, (1, 1, 1)), (H + .44, (1, 1, .06)), (H + .5, (1, 1, 1)), (H + .8, (1, 1, 1)), (H + .86, (1, 1, .06)), (H + .92, (1, 1, 1))])
    kam([(0, 14.2, 0, 2.35), (T1("6a") - .1, 13.4, 0, 2.35), (T1("6a") + .2, 13.2, .1, 2.3), (H, 13, 0, 2.2), (DUR(), 12.8, 0, 2.2)])

@adegan(7)      # rumah gelap, senter
def tujuh():
    n, p, B = TD("7b", "nol"), TD("7b", "putus"), T0("7b"); ruang("#232858", "#1c2048", "#161a3c", pola="garis", warna_pola="#1e234e")
    ball((1.0, 2.3, 2.3), (1.45, .05, 1.9), "#fff0a8", **RATA)       # cahaya senter
    v = voltan_((-1.15, -.5, 0), 10); masuk(v, .02, -3, .35); ekspresi(v, [(0, "kaget"), (B, "sedih"), (n, "panik"), (p + .4, "sedih")]); bicara(v, [ENV("7a")]); goyang(v, tempo=.4); pose(v, "R", [(0, "depan"), (p, "depan")]); pose(v, "L", [(0, "samping"), (n, "kepala")]); tatap(v, [(0, "kanan"), (.7, "depan"), (B, "kanan")])
    h = empty((0, -.15, .12), v.hR, (0, 50, 0)); cyl((0, 0, .12), .09, .42, "#e0455a", h); cyl((0, 0, .38), .16, .16, "#ffd23f", h, r2=.2); ball((0, 0, .47), (.16, .16, .05), "#fffbe0", h, line=0, flat=True, shadow=False)
    r = meti((.98, .1, .92), -6, .88, [(0, "0.0")], mik=False); ekspresi(r, [(0, "tidur"), (.5, "sedih"), (B, "sinis"), (p, "sedih")]); goyang(r, tempo=.7, kuat=2); pose(r, "LR", [(0, "samping"), (B, "pinggang"), (p - .1, "depan")]); tatap(r, [(0, "bawah"), (B, "kiri"), (n, "bawah"), (p, "depan")])
    layar_sisa((0, -2.5, .42), [(0, "0")], 1.1); 
    # kabel terputus di atas lampu mati
    bohlam((-1.1, 1.3, 3.7), ((0, 1), (.06, 0)), 1.0); tanda("x", (-1.1, .6, 3.8), p, None, .8)
    kam([(0, 14.0, -.1, 2.25), (B - .1, 13.7, -.1, 2.25), (B + .2, 15, 0, 2.3), (DUR(), 14, 0, 2.3)])

@adegan(8)      # isi token
def delapan():
    c, m, B, s, a = TD("8a", "cek"), TD("8a", "masuk"), T0("8b"), TD("8b", "sisa"), TD("8b", "tambah"); sinar("#ffd76a", "#ffc845", z=2.4); box((0, 0, -.1), (40, 14, .2), "#e0669a", bevel=0)
    P = empty((.72, .4, 2.15)); box((0, 0, 0), (2.25, .3, 3.7), KRIM, P, bevel=.16); box((0, -.17, 1.15), (1.95, .06, .95), "#3b3550", P, bevel=.07); box((0, -.21, 1.15), (1.8, .03, .8), LCD, P, bevel=.03, **RATA)
    text("SISA kWh", (0, -.24, 1.4), .18, TINTA, P); angka((0, -.24, 1.05), [(0, "3"), (s, "3"), (a - .1, "3 + 20"), (a + .55, "23")], .4, "#b3122a", P); C_ = box((0, -.18, 1.15), (2.08, .04, 1.08), MERAH, P, bevel=.08, line=0); saklar(C_, [(0, 0)] + [(c + i*.2, i % 2 == 0) for i in range(6)])
    E = T1("8a") + .35
    for i in range(20):
        g, k = i // 4, i % 4; x, z = (-.84 + g*.42, .42 - k*.0); x = -.86 + g*.43 + (k % 2)*.17 - .085 + .0; z = .42 - (k // 2)*.19; box((x, -.17, z), (.14, .04, .15), "#cdbfa6", P, bevel=.02, line=.008); q = ball((x, -.22, z), (.06, .03, .06), "#2fbf5b", P, **RATA); muncul(q, m + (E - m)*i/20)
    for i in range(12): o = box((-.55 + (i % 3)*.55, -.2, -.28 - (i // 3)*.4), (.44, .12, .32), "#8a86a8", P, bevel=.06, line=.018); text("123456789*0#"[i], (-.55 + (i % 3)*.55, -.28, -.28 - (i // 3)*.4), .19, "#ffffff", P); t = m + ((i*5) % 12)*(E - m)/12; K(o, "location", [(t, (o.location[0], -.2, o.location[2])), (t + .05, (o.location[0], -.13, o.location[2])), (t + .12, (o.location[0], -.2, o.location[2]))])
    v = voltan_((-1.3, -.4, 0), 10); ekspresi(v, [(0, "kaget"), (c, "curiga"), (m, "biasa"), (B, "senang")]); goyang(v, tempo=.4); R = [(0, "samping"), (c, "tunjuk")]; R += [(m + i*.4, "tunjuk" if i % 2 else "depan") for i in range(1, max(2, int((E - m)/.4)))] + [(B, "jempol")]; pose(v, "R", R, .18); pose(v, "L", [(0, "kepala"), (c, "pinggang"), (a, "angkat")]); tatap(v, [(0, "kanan"), (B, "depan"), (s, "kanan"), (a + .4, "depan")])
    for i in range(3): k = kawe((-1.5 + i*.62, -1.9, 0), .78); muncul(k, s + i*.12, None, .78)     # sisa lama
    for i in range(3): k = kawe((.5 + i*.62, -1.9, 0), .78, ("#7df9ff", "#9dff8a", "#ff9ad0")[i]); muncul(k, .01, None, .78); K(k, "location", [(0, (.5 + i*.62 + 4, -1.9, 0)), (a - .1 + i*.1, (.5 + i*.62 + 4, -1.9, 0)), (a + .2 + i*.1, (.5 + i*.62, -1.9, .5)), (a + .35 + i*.1, (.5 + i*.62, -1.9, 0))])
    kam([(0, 15.2, 0, 2.2), (m, 14.6, 0, 2.2), (B, 14.8, 0, 2.15), (DUR(), 14.2, 0, 2.1)])

@adegan(9)      # lagu terbaik: diam
def sembilan():
    B, E = T0("9b"), T1("9b"); panggung(); r = meti((-.85, -.2, .95), 4, .92, [(0, "23")], merah=False); ekspresi(r, [(0, "tidur"), (B - .35, "sinis"), (B + .5, "senang"), (E, "tidur")], kedip=False); bicara(r, [ENV("9b")], big=1.2, rest=(.85, 1, .2)); pose(r, "R", [(0, MIK), (E, "angkat")]); pose(r, "L", [(0, "dada"), (B, "angkat"), (B + .8, "dada"), (E, "angkat")]); goyang(r, tempo=.7, kuat=2); tatap(r, [(0, "depan"), (B - .3, "kanan"), (B + .7, "depan")])
    v = voltan_((1.25, -.5, 0), -8); ekspresi(v, [(0, "senang"), (.9, "kaget"), (B + .6, "biasa"), (E, "senang")]); bicara(v, [ENV("9a")]); goyang(v, tempo=.4); pose(v, "R", [(0, "jempol"), (1.2, "depan"), (E, "angkat")]); pose(v, "L", [(0, "samping"), (1.0, "muka"), (B, "samping"), (E, "angkat")]); tatap(v, [(0, "depan"), (.8, "kiri"), (E + .1, "depan")])
    for i in range(5): k = kawe((-1.75 + i*.88, -3.0, 0), .75, ("#7df9ff", "#9dff8a", "#ff9ad0")[i % 3]); joget(k, i, .3, .05 if i % 2 else .1)
    random.seed(6); W = (EMAS, "#7df9ff", "#9dff8a", "#ffffff", "#ff9ad0")
    for i in range(34): x, t = random.uniform(-2.3, 2.3), E + random.uniform(-.1, .3); o = box((0, 0, 0), (.14, .03, .09), W[i % 5], bevel=0, **RATA); y = random.uniform(-1.6, .6); K(o, "location", [(0, (x, y, 9)), (t, (x, y, 7)), (t + 1.6, (x + .3*math.sin(i), y, .2))], interp="LINEAR"); K(o, "rotation_euler", [(t, (0, 0, 0)), (t + 1.6, (6, 9, i))])
    kam([(0, 14.4, .1, 2.25), (B - .25, 14, .1, 2.25), (B + .1, 12.9, -.1, 2.3), (E, 12.6, -.1, 2.3), (E + .3, 14, 0, 2.3), (DUR(), 14.4, 0, 2.3)])

jalan()
