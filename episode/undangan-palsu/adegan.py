import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
EKS.update(senang=(-54, .09, 6), marah=(-30, -.02, -22), curiga=(-26, .02, -12), sinis=(-8, .03, -12), sedih=(-26, .04, 26), ngantuk=(4, 0, 8))
RATA = dict(line=0, flat=True, shadow=False)
KRIM, PINK, PINK2, EMAS, UNGU, UNGU2 = "#fff3dc", "#ff8fbd", "#e8649c", "#ffc53d", "#6a3fb5", "#4b2a8c"
MINT, TINTA, HIJAU, MERAH = "#9fe0cb", "#22222a", "#2fbf5b", "#ff3b30"

def hati(loc, s, c, p):
    for q in (-1, 1): ball((loc[0] + q*.07*s, loc[1], loc[2] + .04*s), (.1*s, .05, .1*s), c, p, line=.012)
    box((loc[0], loc[1], loc[2] - .01*s), (.16*s, .08, .16*s), c, p, rot=(0, 45, 0), bevel=.02, line=.012)
def dasi(b, y, z, c="#b3264f"):
    for q in (-1, 1): ball((q*.2, y, z), (.17, .07, .13), c, b, rot=(0, q*14, 0), line=.016)
    ball((0, y - .04, z), (.07, .07, .08), EMAS, b, line=.014)
def undi(loc, yaw=0, s=1.0):
    """Undi: kartu undangan krem berwajah, mengintip dari amplop merah muda, dasi kupu-kupu dan ronce melati."""
    r = benda(loc, yaw, "kotak", 1.6, 2.6, KRIM, lengan=PINK2, kaki=PINK2, sepatu="#7a2748", kelopak="#f0c9a8", alis_="#6b2a2a", muka=.72, pipi="#ff9dbf"); b = r.bd
    box((0, .03, .48), (1.9, 1.0, 1.05), PINK, b, bevel=.08)
    for q in (-1, 1): tube([(q*.9, -.5, .92), (0, -.52, .38)], .035, PINK2, b, line=.008, smooth=False)
    hati((0, -.57, .4), 1.7, "#d92b5f", b); dasi(b, -.5, 1.13)
    for q in (-1, 1): tube([(q*.62, -.36, 2.48), (q*.62, -.36, 2.1)], .02, EMAS, b, line=0)
    tube([(-.66, -.37, 2.48), (.66, -.37, 2.48)], .022, EMAS, b, line=0)
    for i in range(7): ball((-.6 + i*.2, -.1, 2.66 + .05*(3 - abs(i - 3))), (.12,)*3, "#ffffff" if i % 2 else "#ffb3cf", b, line=.016)
    for i in range(6): ball((.86, -.2, 2.5 - i*.15), (.075,)*3, "#ffffff" if i < 5 else EMAS, b, line=.012)
    r.root.scale = (s,)*3; r.mw = (.85, .25); r.mo.scale = (.85, 1, .25); return r
def apli(loc, yaw=0, s=1.0):
    """Wujud asli Undi: kotak aplikasi ungu, masih memakai dasi."""
    r = benda(loc, yaw, "kotak", 1.75, 2.3, UNGU, lengan=UNGU2, kaki=UNGU2, sepatu="#22162f", kelopak="#55309a", alis_="#1b1030", muka=.72, pipi="#c77dff"); b = r.bd
    dasi(b, -.46, .86); box((0, -.38, .44), (1.35, .06, .36), "#ffe11a", b, bevel=.05, line=.016); text("APLIKASI", (0, -.43, .44), .2, TINTA, b)
    for q in (-1, 1): tube([(q*.45, .05, 2.25), (q*.62, .05, 2.6)], .05, "#22162f", b, line=.014); ball((q*.64, .05, 2.66), (.12,)*3, "#5dff9b", b, line=.016)
    r.root.scale = (s,)*3; r.mw = (.85, .25); r.mo.scale = (.85, 1, .25); return r
def rahma(loc, yaw=0, pesta=False):
    """Bu Rahma: berkerudung, lengan panjang, rok panjang; pesta=True memakai kebaya merah muda."""
    baju, rok, jilbab, sepatu = ("#e0457b", "#8a2452", "#ff9ccb", EMAS) if pesta else ("#e9a53a", "#7a3f8c", "#ffd75e", "#ff7aa8")
    r = orang(loc, yaw, baju=baju, celana=rok, kulit="#d9a074", sandal=sepatu, hijab=jilbab)
    for o in r.free: o.data.materials[0] = mat(baju)
    cyl((0, 0, .72), .5, 1.0, rok, r.bd, r2=.37, bevel=.04); [ball((q*.27, -.14, .16), (.2, .33, .16), sepatu, r.root) for q in (-1, 1)]
    for o in r.hd.children:      # bola mata dan hidung ikut maju bersama wajah berkerudung
        if o.type == "MESH" and any(abs(o.location.y - y) < .004 for y in (-.33, -.47)): o.location.y -= .13
    for o in r.hd.children_recursive: o.visible_shadow = False
    r.half, r.wide = -52, -74; r.mo.scale = (.7, 1, .1); return r
def ponsel(r, sisi="R", s=1.0, isi=PINK):
    e = empty((0, -.16, .2), getattr(r, "h" + sisi), (-8, 0, 0)); e.scale = (s,)*3; box((0, 0, .08), (.36, .07, .62), "#2b2b3a", e, bevel=.05, line=.018); box((0, -.045, .08), (.29, .02, .5), isi, e, bevel=.02, **RATA); return e
def jauh(r, ks):
    """Pindahkan tokoh keluar layar: ks = [(t, 1 tampak / 0 hilang)]"""
    x, y, z = r.root.location; K(r.root, "location", [(t, (x, y, z) if v else (x, y + 60, z)) for t, v in ks], interp="CONSTANT")
def kepul(x, z, t, y=-1.4, c="#ffffff"):
    for i in range(9):
        a = i*.7; e = empty((x, y, z)); ball((0, 0, 0), (.5, .2, .5), c, e, line=.02, flat=True, shadow=False)
        K(e, "location", [(t, (x, y - .02*i, z)), (t + .35, (x + 1.0*math.cos(a), y - .02*i, z + 1.15*math.sin(a)))]); K(e, "scale", [(0, (.001,)*3), (t - .06, (.001,)*3), (t + .06, (1.25,)*3), (t + .2, (.9,)*3), (t + .42, (.001,)*3)])
def koin(loc, s=1.0, p=None, wajah=False):
    e = empty(loc, p); cyl((0, 0, 0), .24*s, .09*s, EMAS, e, rot=(90, 0, 0), line=.018); text("Rp", (0, -.055*s, 0), .18*s, "#8a5a10", e)
    return e
def celengan(loc, s=1.0, p=None):
    e = empty(loc, p); b = empty((0, 0, 0), e); ball((0, 0, .62), (.82, .55, .6), "#ff9fb8", b); ball((0, -.56, .6), (.24, .14, .18), "#ff7a9c", b, line=.02)
    for q in (-1, 1):
        ball((q*.09, -.69, .6), (.04, .03, .06), "#8a2f4a", b, **RATA); ball((q*.3, -.47, .84), (.14, .08, .16), "#ffffff", b, line=.016); ball((q*.28, -.55, .84), (.06, .03, .08), TINTA, b, **RATA)
        cyl((q*.5, -.1, 1.2), .2, .34, "#ff7a9c", b, r2=.02, rot=(0, q*24, 0)); cyl((q*.42, -.2, .1), .14, .26, "#ff7a9c", b)
    box((0, .0, 1.23), (.4, .1, .03), "#8a2f4a", b, bevel=.01, line=0); e.scale = (s,)*3; return e, b
def surat(loc, s=1.0, teks="KODE", p=None):
    e = empty(loc, p); box((0, 0, 0), (.92, .08, .6), "#ffffff", e, bevel=.04, line=.022); [tube([(q*.42, -.05, .26), (0, -.06, .02)], .018, "#9aa5c0", e, line=0) for q in (-1, 1)]
    text(teks, (0, -.07, -.14), .2, "#c2203f", e); e.scale = (s,)*3; return e
def kotak_surat(loc, s=1.0):
    e = empty(loc); cyl((0, 0, .75), .12, 1.5, "#7a5a3c", e); box((0, 0, 1.95), (1.7, .9, .95), "#e4483f", e, bevel=.2); box((0, -.47, 2.16), (1.15, .05, .13), "#4a1414", e, bevel=.03, line=.014)
    box((0, -.48, 1.76), (1.5, .05, .34), "#ffffff", e, bevel=.03, line=.014); text("PESAN MASUK", (0, -.52, 1.76), .17, TINTA, e); e.scale = (s,)*3; return e
def grid(c="#2a1d5c", g="#45329a", lt="#3a2a80"):
    box((0, 4, 4), (30, .1, 24), c, bevel=0, line=0, flat=True); box((0, -2, -.1), (30, 14, .2), lt, bevel=0)
    for i in range(-7, 8): box((i*1.0, 3.9, 4), (.04, .02, 20), g, bevel=0, **RATA); box((0, 3.9, 1 + i*1.0), (20, .02, .04), g, bevel=0, **RATA)
    random.seed(4)
    for i in range(12):
        x, z = random.randint(-3, 3), random.uniform(0, 7); o = ball((x, 3.8, z), (.09, .03, .09), "#7df9ff", **RATA); K(o, "location", [(0, (x, 3.8, z)), (DUR(), (x, 3.8, z + random.choice((-2, 2))*.8))], interp="LINEAR")
def pelaminan():
    box((0, 3, 4), (20, .1, 16), "#bfeadb", bevel=0, line=0); box((0, -2, -.1), (20, 12, .2), "#f3d9c0", bevel=0)
    for i in range(-6, 7): ball((i*.8, 2.9, 4), (.42, .2, 8), MINT if i % 2 else "#b4e8d6", line=0)
    box((0, 1.5, .12), (4.7, 2.2, .28), "#fff3dc", bevel=.06); cyl((0, -1.0, .005), 2.4, .03, "#ffd3e2", bevel=0, line=0)
    random.seed(2); W = ("#ff8fbd", "#ffffff", "#ffc53d", "#ff6f91")
    for i in range(27): a = math.pi*i/26; x, z = 2.05*math.cos(a), 2.6 + 1.9*math.sin(a); ball((x, 2.0, z), (.27, .2, .27), W[i % 4], line=.018)
    for q in (-1, 1):
        for j in range(8): ball((q*2.05, 2.0, 2.45 - j*.33), (.25, .2, .22), W[(j + (q > 0)) % 4], line=.018)
def kursi(x, y=1.5):
    e = empty((x, y, .26)); box((0, .3, 1.25), (1.0, .18, 1.9), EMAS, e, bevel=.14); box((0, .18, 1.3), (.74, .1, 1.5), "#ff9ab8", e, bevel=.12, line=.014); box((0, -.05, .55), (1.0, .8, .2), "#ff9ab8", e, bevel=.08); [box((q*.42, v, .22), (.12, .12, .48), EMAS, e, bevel=.03) for q in (-1, 1) for v in (-.35, .25)]; return e

@adegan(1)      # pelaminan tanpa pengantin
def satu():
    a, k, t, B = TD("1a", "aneh"), TD("1a", "kosong"), TD("1a", "tabung"), T0("1b"); pelaminan(); [kursi(x) for x in (-1.15, 1.15)]
    for x, d in ((-1.15, 0), (1.15, .2)): tanda("?", (x, .2, 2.25), k + d, t - .05, 1.0)
    r = undi((0, -1.0, .95)); K(r.root, "location", [(0, (0, -1.0, 1.35)), (.18, (0, -1.0, .95)), (k - .15, (0, -1.0, .95)), (k + .15, (0, -3.0, -1.55)), (t - .15, (0, -3.0, -1.55)), (t + .1, (-.55, -1.2, .95)), (DUR(), (-.55, -1.2, .95))])
    ekspresi(r, [(0, "senang"), (a, "kaget"), (k, "sinis"), (t, "senang"), (B + .7, "sinis")]); bicara(r, [ENV("1b")], big=1.2); goyang(r, tempo=.32, kuat=4); pose(r, "L", [(0, "angkat"), (a, "pinggang"), (t, "dada"), (B, "angkat")]); pose(r, "R", [(0, "angkat"), (a, "dada"), (t, "depan"), (B, "tunjuk")]); tatap(r, [(0, "depan"), (k, "atas"), (t, "kanan"), (B, "depan")])
    e, b = celengan((1.15, -1.5, .55), .85); pd = empty((1.15, -1.5, .28)); cyl((0, 0, 0), .8, .5, EMAS, pd); muncul(pd, t - .1); muncul(e, t, None, .85); K(b, "rotation_euler", [(i*.25, (0, 5 if i % 2 else -5, 0)) for i in range(int(DUR()/.25) + 1)], deg=True)
    w = papan("TAMU UTAMA", (1.02, -2.35, .3), 1.6, .42, "#ffffff", ukuran=.185); muncul(w, t + .1)
    kam([(0, 13.0, 0, 2.75), (a, 12.6, 0, 2.75), (k, 14.8, 0, 2.45), (t - .1, 14.8, 0, 2.45), (t + .2, 14.8, .1, 2.2), (DUR(), 14, .1, 2.15)])

@adegan(2)      # sudah pilih baju
def dua():
    c, p, B = TD("2a", "kenal"), TD("2a", "baju"), T0("2b"); ruang("#cdb8f0", "#e8c79a", "#8f6ac0", pola="garis", warna_pola="#c2aaea")
    tube([(-2.3, 1.7, 3.75), (2.3, 1.7, 3.75)], .05, "#8c94a0"); W = (("#e0457b", -1.75), ("#3fae8c", -1.0), ("#3f8fd6", 1.05), ("#ff8a3a", 1.8))
    for i, (w, x) in enumerate(W):
        g = empty((x, 1.5, 3.72)); tube([(0, 0, 0), (0, 0, -.18)], .025, "#8c94a0", g, line=.01); cyl((0, 0, -.62), .32, .85, w, g, r2=.2); cyl((0, 0, -1.55), .52, 1.1, w, g, r2=.27); [tube([(q*.2, 0, -.3), (q*.5, -.05, -.95)], .1, w, g) for q in (-1, 1)]; ball((0, -.3, -1.02), (.09, .05, .09), EMAS, g, line=.012)
        muncul(g, .02 if i in (1, 2) else p + i*.06); K(g, "rotation_euler", [(j*.4, (0, 5 if (j + i) % 2 else -5, 0)) for j in range(int(DUR()/.4) + 2)], deg=True)
    r = rahma((0, -.5, 0)); ponsel(r, "R", 1.25); ekspresi(r, [(0, "biasa"), (c, "curiga"), (p, "senang"), (B, "senang"), (B + 1.0, "sinis")]); bicara(r, [ENV("2b")]); goyang(r, tempo=.4); pose(r, "R", [(0, "jempol"), (p, "depan"), (B, "jempol")]); pose(r, "L", [(0, "samping"), (c, "muka"), (p, "angkat"), (B, "pinggang"), (B + .7, "dada")]); tatap(r, [(0, "kanan"), (c, "depan"), (p, "kiri"), (p + .5, "kanan"), (B, "depan")])
    q = papan("SIAPA\nYA?", (-1.1, -1.3, .95), 1.1, .8, "#ffffff", ukuran=.25); muncul(q, c - .1, p - .05)
    kebaya = empty((-.98, -1.2, 1.35)); cyl((0, 0, .35), .36, .8, "#e0457b", kebaya, r2=.24); cyl((0, 0, -.5), .62, 1.05, "#e0457b", kebaya, r2=.3); [tube([(v*.24, 0, .6), (v*.62, 0, .05)], .12, "#e0457b", kebaya) for v in (-1, 1)]; [ball((0, -.33, .5 - .22*i), (.06,)*3, EMAS, kebaya, line=.01) for i in range(3)]; muncul(kebaya, p + .15)
    kam([(0, 13.2, 0, 2.2), (p - .1, 13.6, 0, 2.2), (p + .2, 14, 0, 2.25), (B, 11.5, 0, 2.25), (DUR(), 10.6, 0, 2.3)])

@adegan(3)      # undangan biasa vs undangan yang minta dipasang
def tiga():
    b, p, u, a = TD("3a", "baca"), TD("3a", "pasang"), TD("3a", "buka"), TD("3a", "apli"); sinar("#8fe3e8", "#6fd0da", z=2.3); box((0, 0, -.1), (40, 14, .2), "#3f9aa8", bevel=0)
    k = empty((-1.1, -.6, 1.75), None, (0, 0, 6)); box((0, 0, 0), (1.7, .1, 2.3), "#ffffff", k, bevel=.05); box((0, -.06, 0), (1.5, .02, 2.1), "#fff3dc", k, bevel=.03, line=.012, shadow=False); hati((0, -.1, .62), 2.6, "#ff7aa8", k); [box((0, -.09, .1 - i*.22), (1.1 - .25*(i % 2), .02, .07), "#b79a7a", k, bevel=.01, **RATA) for i in range(4)]; box((-1.1, -.5, .3), (1.8, .7, .6), EMAS, bevel=.06)
    tanda("ok", (-.75, -1.3, 2.95), b, None, 1.0); w = papan("CUKUP DIBACA", (-1.05, -1.5, .32), 1.7, .42, "#ffffff", ukuran=.19); muncul(w, b - .1)
    r = undi((1.1, -.5, .9), -4, .88); K(r.root, "location", [(0, (1.1, -.5, .9)), (u + .12, (1.1, -.5, .9)), (u + .13, (1.1, 60, .9))], interp="CONSTANT"); ekspresi(r, [(0, "sinis"), (b, "biasa"), (p, "senang"), (u - .1, "panik")]); pose(r, "LR", [(0, "pinggang"), (p, "depan"), (u - .1, "kepala")]); goyang(r, tempo=.3, kuat=4); tatap(r, [(0, "kiri"), (p, "depan")])
    x = apli((1.1, -.5, .92), -4, .95); jauh(x, [(0, 0), (u + .13, 1)]); ekspresi(x, [(0, "kaget"), (a + .25, "sinis")]); pose(x, "LR", [(0, "kepala"), (a + .2, "pinggang")]); goyang(x, tempo=.35, kuat=3); tatap(x, [(0, "depan"), (a + .3, "kiri"), (a + .8, "depan")]); kepul(1.1, 2.0, u + .1)
    w = papan("MINTA DIPASANG", (1.12, -1.7, .32), 2.0, .42, "#ffd0d6", "#b3122a", .185); muncul(w, p)
    kam([(0, 15.8, 0, 2.2), (p, 15.6, 0, 2.2), (u, 15.0, .05, 2.2), (a, 15.0, .05, 2.2), (DUR(), 15.4, 0, 2.2)])

@adegan(4)      # tombol izin
def empat():
    i, p, B = TD("4a", "izin"), TD("4a", "pesan"), T0("4b"); grid("#ffd2a8", "#ffc18a", "#ee9f6a")
    kotak_surat((0, 1.4, 1.6), 1.0); box((0, 1.4, .85), (1.3, 1.2, 1.7), "#c9743f", bevel=.08)
    x = apli((1.25, -.5, .88), -8, .88); masuk(x, .02, 4, .4); ekspresi(x, [(0, "biasa"), (i, "senang"), (B, "senang"), (T1("4b") - .3, "sinis")]); bicara(x, [ENV("4b")], big=1.2); goyang(x, tempo=.35, kuat=4); pose(x, "L", [(0, "pinggang"), (i, "depan"), (p + .3, "dada"), (B, "angkat")]); pose(x, "R", [(0, "samping"), (i, "dada"), (B, "pinggang")]); tatap(x, [(0, "kiri"), (p, "kanan"), (B, "depan")])
    r = rahma((-1.3, -.5, 0), 10); ekspresi(r, [(0, "biasa"), (i, "curiga"), (p, "senang")]); goyang(r, tempo=.45); pose(r, "R", [(0, "samping"), (i, "depan"), (p, "tunjuk"), (B, "jempol")]); pose(r, "L", [(0, "pinggang")]); tatap(r, [(0, "kanan"), (B, "depan"), (B + .8, "kanan")])
    cyl((-.02, -1.8, .3), .5, .6, "#ffffff"); cyl((-.02, -1.8, .66), .55, .14, "#d9dde6"); t = empty((-.02, -1.8, .8)); cyl((0, 0, .05), .4, .28, HIJAU, t); K(t, "location", [(p, (-.02, -1.8, .8)), (p + .08, (-.02, -1.8, .66)), (p + .3, (-.02, -1.8, .8))])
    w = papan("IZINKAN", (-.02, -2.35, .3), 1.3, .42, HIJAU, "#ffffff", .22); tanda("!", (0, -1.2, 1.75), i - .05, p + .2, .9)
    kam([(0, 15, 0, 2.15), (p, 14.2, 0, 2.1), (B, 13.4, .15, 2.1), (DUR(), 12.8, .2, 2.1)])

@adegan(5)      # kode disalin ke penipu
def lima():
    k, s, g = TD("5a", "kode"), TD("5a", "salin"), TD("5a", "kirim"); grid(); E = DUR()
    kotak_surat((-1.4, .5, .55), .9)
    for i in range(3): e = surat((0, 0, 0), .8, "KODE"); z = 2.95 + i*.08; K(e, "location", [(0, (-1.4, .4, 2.4)), (k + i*.16, (-1.4, .1, 2.5)), (k + .3 + i*.16, (-1.7 + i*.62, -.5, 3.55 + .28*(i % 2))), (s + i*.15, (-1.7 + i*.62, -.5, 3.55 + .28*(i % 2))), (s + .3 + i*.15, (-.2, -1.5, 1.3 + i*.1))]); K(e, "scale", [(0, (.001,)*3), (k + i*.16, (.001,)*3), (k + .25 + i*.16, (1,)*3), (s + .3 + i*.15, (.8,)*3), (s + .5 + i*.15, (.001,)*3)])
    x = apli((.12, -.3, .74), 0, .74); ekspresi(x, [(0, "senang"), (s, "sinis"), (g, "senang")]); goyang(x, tempo=.22, kuat=5); pose(x, "L", [(0, "angkat"), (s, "depan"), (s + .35, "pegang"), (s + .7, "depan"), (g, "dada")], .15); pose(x, "R", [(0, "dada"), (s, "pegang"), (s + .35, "depan"), (s + .7, "pegang"), (g, "tunjuk")], .15); tatap(x, [(0, "kiri"), (s, "bawah"), (g, "kanan")])
    # penipu: gumpalan bayangan bertopeng di balik loket
    t = benda((1.55, .2, .82), -8, "bulat", 1.6, 2.3, "#6b7099", lengan="#565b82", kaki="#565b82", sepatu="#15131a", kelopak="#595e86", alis_="#0f0f18", pipi=None, tangan="#8a8fb0"); b = t.bd; t.root.scale = (.86,)*3
    box((0, -.32, 2.25), (1.25, .5, .2), "#15131a", b, bevel=.08); cyl((0, .05, 2.45), .55, .4, "#15131a", b, r2=.42); ekspresi(t, [(0, "curiga"), (k, "sinis"), (g, "senang")]); goyang(t, tempo=.4); pose(t, "LR", [(0, "dada"), (g, "depan"), (g + .6, "angkat")]); tatap(t, [(0, "kiri"), (g + .7, "depan")])
    w = papan("PENIPU", (1.35, -1.5, .3), 1.3, .44, "#ffd0d6", "#b3122a", .25)
    for i in range(4): e = surat((0, 0, 0), .8, "SALINAN"); a = g - .1 + i*.25; K(e, "location", [(0, (.2, -1.5, 1.4)), (a, (.2, -1.5, 1.4)), (a + .22, (.85, -1.6, 1.6)), (a + .45, (1.45, -1.2, .95))]); K(e, "scale", [(0, (.001,)*3), (a, (.001,)*3), (a + .1, (.8,)*3), (a + .4, (.7,)*3), (a + .5, (.001,)*3)])
    kam([(0, 15.6, 0, 2.3), (k, 15.4, 0, 2.35), (s, 15.6, 0, 2.3), (E, 15.2, .05, 2.25)])

@adegan(6)      # prasmanan tabungan
def enam():
    m, u, B = TD("6a", "menu"), TD("6a", "buka"), T0("6b"); E = DUR(); ruang("#ffb7a5", "#f2dcb0", "#d9694f", pola="garis", warna_pola="#ffab97")
    for i in range(9): ball((-2.4 + i*.6, 2.2, 4.35 + .1*abs(i - 4)), (.2, .12, .2), ("#ff6f91", "#ffffff", EMAS)[i % 3], line=.016)
    box((0, -.6, .62), (4.9, 1.5, 1.2), "#ffffff", bevel=.06); [ball((-2.2 + i*.55, -1.36, 1.1), (.28, .06, .2), "#ff9ccb", line=.014) for i in range(9)]
    r = rahma((-1.25, .75, .35), 8, True); ekspresi(r, [(0, "senang"), (u, "kaget"), (B, "panik")]); bicara(r, [ENV("6b")], big=1.2); goyang(r, tempo=.35); pose(r, "R", [(0, "jempol"), (m, "dada"), (u, "depan"), (B, "tunjuk")]); pose(r, "L", [(0, "angkat"), (u, "kepala")]); tatap(r, [(0, "kanan"), (B, "depan"), (B + .5, "kanan")])
    x = apli((1.45, .8, 1.15), -8, .85); ekspresi(x, [(0, "sinis"), (u, "senang")]); goyang(x, tempo=.3, kuat=4); pose(x, "L", [(0, "dada"), (m, "depan"), (u - .05, "angkat")]); pose(x, "R", [(0, "pinggang"), (u, "angkat")]); tatap(x, [(0, "kiri"), (u + .4, "depan")])
    cyl((.05, -.6, 1.26), .95, .08, "#dfe6ea", bevel=.03); e, b = celengan((.05, -.6, 1.28), .9); K(b, "rotation_euler", [(u + i*.1, (0, 7 if i % 2 else -7, 0)) for i in range(int((E - u)/.1))], deg=True)
    t = empty((.05, -.6, 1.3)); ball((0, 0, .3), (.92, .72, 1.15), "#c9d2dc", t); ball((0, 0, 1.56), (.13,)*3, EMAS, t); ball((-.38, -.6, .8), (.1, .04, .25), "#ffffff", t, rot=(0, 24, 0), **RATA)
    K(t, "location", [(m, (.05, -.6, 1.3)), (m + .1, (.05, -.6, 1.36)), (m + .2, (.05, -.6, 1.3)), (u - .02, (.05, -.6, 1.3)), (u + .22, (.3, -.9, 5)), (u + .5, (1, -.9, 9)), (u + .55, (1, -60, 40))])
    # lauk lain di meja
    for q, c in ((-1.75, "#7cc46a"), (1.85, "#ffb02e")): cyl((q, -.95, 1.28), .46, .1, "#ffffff"); [ball((q + .2*math.cos(i*1.3), -.95 + .1*math.sin(i*1.3), 1.4 + .03*i), (.15,)*3, c, line=.016) for i in range(5)]
    # koin kabur ke arah kotak aplikasi
    for i in range(9):
        a = u + .25 + i*.24; o = koin((0, 0, 0), 1.15); K(o, "location", [(0, (.05, -1.0, 2.2)), (a, (.05, -.7, 2.35)), (a + .2, (.5, -1.6, 3.2 - .1*(i % 2))), (a + .5, (1.4, -.2, 2.2))]); K(o, "scale", [(0, (.001,)*3), (a, (.001,)*3), (a + .08, (1,)*3), (a + .42, (1,)*3), (a + .52, (.001,)*3)]); K(o, "rotation_euler", [(a, (0, 0, 0)), (a + .5, (0, 0, 7))])
    kam([(0, 14.6, 0, 2.25), (m, 13.5, 0, 2.2), (u - .04, 12.4, .05, 2.15)] + guncang(u, .05, 2.15, 12.8, .1) + [(u + .45, 14, 0, 2.2), (E, 13.2, -.1, 2.25)])

@adegan(7)      # putuskan internet, buang aplikasi
def tujuh():
    p, h = TD("7a", "putus"), TD("7a", "hapus"); E = DUR(); ruang("#a8dcf5", "#f0cf9c", "#4a90b8", pola="ubin", warna_pola="#95d0ee"); c = p + .25
    # tiang internet dengan tuas
    cyl((-.1, 1.0, 1.1), .1, 2.2, "#5a6478"); box((-.15, 1.0, .1), (1.0, .7, .2), "#5a6478"); ball((-.1, .9, 2.35), (.15,)*3, "#2f7fe0")
    for i, R in enumerate((.4, .72, 1.04)): a = tube([(R*math.sin(q*math.pi/16), 0, R*math.cos(q*math.pi/16)) for q in range(-4, 5)], .085, "#2f7fe0", empty((-.1, .9, 2.35)), line=.02); K(a, "scale", [(0, (1,)*3), (c + .05*i, (1,)*3), (c + .12 + .05*i, (.001,)*3)])
    w = papan("INTERNET", (-.32, -1.5, .32), 1.3, .4, "#ffffff", ukuran=.2); tanda("x", (-.1, .2, 2.75), c + .15, None, 1.15)
    r = rahma((-1.35, -.5, 0), 8); ekspresi(r, [(0, "panik"), (p, "marah"), (h, "marah"), (h + .7, "senang")]); goyang(r, tempo=.35); pose(r, "R", [(0, "kepala"), (p - .1, "tunjuk"), (h, "angkat"), (h + .25, "tunjuk"), (h + .8, "jempol")], .2); pose(r, "L", [(0, "kepala"), (p, "pinggang")]); tatap(r, [(0, "depan"), (p - .1, "kanan"), (h + .9, "depan")])
    # tong sampah
    o = empty((1.38, -.6, 0)); cyl((0, 0, .65), .82, 1.3, "#58b56a", o, r2=1.0); [box((.62*math.sin(v*.5), -.93 + .2*abs(v*.5)**2, .65), (.07, .05, .9), "#3f9450", o, bevel=.02, line=0) for v in (-1, 0, 1)]; cyl((0, 0, 1.33), 1.06, .12, "#3f9450", o)
    K(o, "scale", [(h + .42, (1, 1, 1)), (h + .5, (1.14, 1.14, .8)), (h + .62, (.94, .94, 1.1)), (h + .75, (1, 1, 1))])
    x = apli((1.38, .05, 1.0), -6, .8); K(x.root, "location", [(0, (1.38, .5, 1.3)), (h - .05, (1.38, .5, 1.3)), (h + .2, (1.38, -.1, 3.0)), (h + .45, (1.38, -.45, .35)), (E, (1.38, -.45, .35))]); ekspresi(x, [(0, "sinis"), (c, "kaget"), (h, "panik"), (h + .6, "pusing")]); goyang(x, tempo=.25, kuat=4); pose(x, "LR", [(0, "pinggang"), (c, "depan"), (h, "angkat")]); tatap(x, [(0, "kiri"), (h, "depan")]); w = papan("HAPUS", (1.3, -1.75, .65), 1.15, .46, MERAH, "#ffffff", .27); muncul(w, h - .05)
    kam([(0, 14.6, 0, 2.15), (p, 14.6, -.1, 2.2), (h - .1, 14.4, 0, 2.2)] + guncang(h + .45, .1, 2.15, 14.2, .08) + [(E, 13.6, .1, 2.15)])

@adegan(8)      # bank + sandi baru dari ponsel lain
def delapan():
    n, g, l = TD("8a", "resmi"), TD("8a", "ganti"), TD("8a", "lain"); E = DUR(); luar("#a6e3ff", "#8fd07a", kota=False)
    b = empty((.95, 1.2, 0)); box((0, 0, .15), (2.9, 1.2, .3), "#e6ddc8", b); box((0, .2, 1.45), (2.5, .7, 2.4), "#fff6e0", b, bevel=.03); [cyl((q, -.3, 1.4), .17, 2.2, "#ffffff", b) for q in (-.98, -.38, .38, .98)]; box((0, -.05, 2.72), (2.8, 1.0, .34), "#e6ddc8", b, bevel=.04); text("BANK", (0, -.57, 2.72), .28, "#27407a", b)
    o = cyl((0, -.05, 3.15), 1.45, .55, "#4f8fd0", b, r2=.05, bevel=0); o.data.transform(Matrix.Diagonal((1, .35, 1, 1)))
    r = rahma((-1.2, -.7, 0), 8); ponsel(r, "R", 1.2, "#5dff9b"); ekspresi(r, [(0, "sedih"), (n, "biasa"), (g, "senang")]); goyang(r, tempo=.4); pose(r, "R", [(0, "kepala"), (g, "samping")]); pose(r, "L", [(0, "pinggang"), (n, "dada"), (g, "angkat"), (l, "jempol")]); tatap(r, [(0, "kanan"), (n + .5, "depan"), (g, "kanan"), (l + .5, "depan")])
    k = empty((.9, -1.4, 1.1)); box((0, 0, 0), (1.85, .1, 1.2), "#ffcf5a", k, bevel=.1); box((-.66, -.07, .22), (.36, .03, .26), "#fff3b0", k, bevel=.04, line=.014); text("NOMOR RESMI", (0, -.08, -.1), .185, TINTA, k); text("DI KARTU", (0, -.08, -.37), .2, TINTA, k); muncul(k, n - .1, g - .1)
    # ponsel lain + gembok baru
    e = empty((1.0, -1.5, 1.55)); box((0, 0, 0), (1.55, .2, 2.7), "#2b2b3a", e, bevel=.14); box((0, -.11, 0), (1.35, .04, 2.4), "#c9f2ff", e, bevel=.08, **RATA); q = empty((0, -.2, .2), e); box((0, 0, -.1), (.8, .2, .64), EMAS, q, bevel=.1); tube([(-.26, 0, .2), (-.26, 0, .5), (0, 0, .74), (.26, 0, .5), (.26, 0, .2)], .07, "#8c94a0", q); cyl((0, -.12, -.05), .09, .05, TINTA, q, rot=(90, 0, 0), line=0); box((0, -.12, -.2), (.07, .05, .2), TINTA, q, bevel=.01, line=0)
    for i in range(4): s = ball((-.42 + i*.28, -.16, -.72), (.09, .04, .09), "#27407a", e, **RATA); muncul(s, g + .2 + i*.14)
    muncul(e, g - .05); K(q, "rotation_euler", [(g + .3, (0, 0, 0)), (g + .45, (0, 14, 0)), (g + .6, (0, -14, 0)), (g + .75, (0, 0, 0))], deg=True); w = papan("PONSEL LAIN", (.95, -2.2, .35), 1.6, .42, "#ffffff", ukuran=.19); muncul(w, l - .05); tanda("ok", (1.4, -2.0, 2.6), l + .35, None, .9)
    kam([(0, 15.4, 0, 2.25), (n, 14.6, 0, 2.15), (g, 14, .05, 2.1), (E, 13.4, .1, 2.1)])

@adegan(9)      # tolak, telepon pengirimnya
def sembilan():
    t, p, B = TD("9a", "tolak"), TD("9a", "telepon"), T0("9b"); E = DUR()
    box((-5, 3, 4), (10, .1, 16), "#ffe07a", bevel=0, line=0, flat=True); box((5, 3, 4), (10, .12, 16), "#7fd6a8", bevel=0, line=0, flat=True); box((-5, -2, -.1), (10, 12, .2), "#e8b84a", bevel=0, line=0); box((5, -2, -.1), (10, 12, .2), "#4fae7e", bevel=0, line=0); box((0, 2.5, 4), (.12, .1, 16), "#ffffff", bevel=0, line=0, flat=True)
    r = rahma((-1.2, -.6, 0), 4); h = ponsel(r, "R", 1.2); muncul(h, p - .05, None, 1.2); ekspresi(r, [(0, "curiga"), (t, "marah"), (p, "biasa"), (B + .2, "kaget")]); goyang(r, tempo=.4); pose(r, "R", [(0, "samping"), (t - .1, "depan"), (p, "kepala")]); pose(r, "L", [(0, "dada"), (t, "pinggang"), (B, "muka")]); tatap(r, [(0, "kanan"), (p, "depan"), (B, "kanan")])
    f = empty((1.05, -.9, 2.0)); box((0, 0, 0), (1.75, .12, 2.3), "#ffffff", f, bevel=.08); box((0, -.07, .3), (1.3, .05, .85), PINK, f, bevel=.05, line=.018); [tube([(q*.6, -.11, .68), (0, -.12, .3)], .025, PINK2, f, line=0) for q in (-1, 1)]; hati((0, -.16, .28), 1.6, "#d92b5f", f); text("UNDANGAN", (0, -.09, -.42), .24, TINTA, f); text(".APK", (0, -.09, -.76), .36, "#c2203f", f)
    K(f, "location", [(0, (1.05, -.9, 2.0)), (p - .3, (1.05, -.9, 2.0)), (p - .05, (5.5, -.9, 2.6))]); x = tanda("x", (1.02, -1.5, 2.4), t, p - .25, 1.35)
    v = orang((1.2, -.6, 0), -4); masuk(v, max(.1, p), 4, .4); ponsel(v, "L", 1.2, "#5dff9b"); ekspresi(v, [(0, "biasa"), (B - .05, "kaget"), (B + .9, "panik")]); bicara(v, [ENV("9b")], big=1.2); goyang(v, tempo=.35); pose(v, "L", [(0, "kepala")]); pose(v, "R", [(0, "samping"), (B, "depan"), (B + .5, "angkat"), (B + 1.0, "depan")]); tatap(v, [(0, "kiri"), (B, "depan"), (B + 1.0, "kiri")])
    w = papan("PENGIRIM", (1.1, -2.0, .35), 1.5, .42, "#ffffff", ukuran=.23); muncul(w, p + .5)
    kam([(0, 14.6, 0, 2.2), (p, 14.6, 0, 2.2), (B - .1, 14.2, .05, 2.2), (B + .25, 13.4, .2, 2.25), (E, 12.9, .25, 2.25)])

@adegan(10)     # jomblo di tong sampah
def sepuluh():
    B, Z = T0("10b"), T1("10b"); E = DUR(); luar(waktu="sore", tanah="#c9a06a")
    for i in range(9): ball((-2.4 + i*.6, 3.0, 4.2 + .1*abs(i - 4)), (.16,)*3, "#ffe9a8", line=.014, flat=True, shadow=False)
    r = rahma((-1.2, -.5, 0), 8, True); ekspresi(r, [(0, "curiga"), (B, "biasa"), (Z - .4, "kaget"), (Z + .3, "sinis")]); bicara(r, [ENV("10a")]); goyang(r, tempo=.45); pose(r, "L", [(0, "pinggang")]); pose(r, "R", [(0, "depan"), (B, "pegang")]); tatap(r, [(0, "kanan"), (.9, "depan"), (B, "kanan"), (Z + .3, "depan")])
    g = empty((0, -.2, .12), r.hR); cyl((0, 0, 0), .34, .05, "#ffffff", g, line=.018); ball((0, 0, .1), (.22, .2, .14), "#fff3dc", g, line=.016); ball((.16, -.06, .12), (.11, .1, .08), "#c9743f", g, line=.014)
    o = empty((1.15, -.8, 0)); cyl((0, 0, .65), .82, 1.3, "#58b56a", o, r2=1.0); cyl((0, 0, 1.33), 1.06, .12, "#3f9450", o); papan("HAPUS", (1.15, -1.95, .7), 1.25, .46, MERAH, "#ffffff", .27)
    x = apli((1.15, -.55, .55), -6, .92); ekspresi(x, [(0, "sedih"), (B, "sedih"), (Z - .5, "panik"), (Z + .2, "sedih")]); bicara(x, [ENV("10b")], big=1.2); goyang(x, tempo=.5, kuat=3); pose(x, "L", [(0, "dada"), (B, "depan"), (Z - .5, "muka")]); pose(x, "R", [(0, "angkat"), (B, "dada"), (Z - .4, "kepala")]); tatap(x, [(0, "kiri"), (B, "depan"), (Z + .1, "bawah")])
    d = empty((.3, -1.2, 3.55)); K(d, "location", [(Z, (1.15, -1.2, 3.35)), (E, (1.25, -1.2, 3.75))]); [ball((v*.16, 0, .1), (.2, .08, .2), "#ff5f8a", d, line=.02, flat=True, shadow=False) for v in (-1, 1)]; box((0, 0, -.03), (.34, .1, .34), "#ff5f8a", d, rot=(0, 45, 0), bevel=.03, flat=True, shadow=False); tube([(.02, -.14, .26), (-.1, -.14, .1), (.08, -.14, -.02), (-.03, -.14, -.2)], .03, "#ffffff", d, line=.008, smooth=False, flat=True, shadow=False); muncul(d, Z + .05)
    kam([(0, 14.4, -.05, 2.2), (B - .1, 14, 0, 2.2), (B + .2, 12.8, .2, 2.2), (Z, 12.4, .25, 2.2), (Z + .3, 14, 0, 2.25), (E, 14.4, 0, 2.25)])

jalan()
