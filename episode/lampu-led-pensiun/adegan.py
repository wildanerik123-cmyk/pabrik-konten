import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
import bmesh
from studio import _gelap
EKS.update(senang=(-54, .09, 6), marah=(-30, -.02, -22), curiga=(-28, .02, -12), sinis=(-16, .03, -10), sedih=(-28, .04, 26), ngantuk=(-4, 0, 8))
RATA = dict(line=0, flat=True, shadow=False)
KRIM, MERAH, BIRU, EMAS = "#fff4d8", "#e8483c", "#38c6e8", "#ffd23f"

def lempeng(pts, y0, y1, warna, parent=None, **k):
    """Lempeng dari titik (x, z), tebal dari y0 (depan) ke y1."""
    me = bpy.data.meshes.new("p"); b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; Z = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
    b.faces.new(A); b.faces.new(Z[::-1]); [b.faces.new((A[i], Z[i], Z[(i+1) % n], A[(i+1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); o = bpy.data.objects.new("p", me); S.collection.objects.link(o); return finish(o, warna, parent, smooth=False, **k)
def saklar(o, ks): K(o, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in ks], interp="CONSTANT")
def ayun(o, a=5, tempo=.5, x=0): K(o, "rotation_euler", [(i*tempo, (x, a if i % 2 else -a, 0)) for i in range(int(DUR()/tempo) + 2)], deg=True)
def halo(loc, r, warna, parent=None, tempo=.6, kuat=.07):
    """Cahaya bundar dua lapis yang berdenyut."""
    e = empty(loc, parent); ball((0, .12, 0), (r, .04, r), warna[0], e, **RATA); ball((0, 0, 0), (r*.72, .04, r*.72), warna[1], e, **RATA)
    K(e, "scale", [(i*tempo, (1 + (kuat if i % 2 else -kuat),)*3) for i in range(int(DUR()/tempo) + 2)]); return e
PANAS_, DINGIN_ = ("#ffb45a", "#ffe08a"), ("#9fe9ff", "#e6fbff")

def pijar(loc, yaw=0, s=1.0, selempang=True):
    """Pak Pijar: bohlam kaca kuning, kumis dan alis putih, ulir kuningan, selempang PENSIUN."""
    r = benda(loc, yaw, "bohlam", 1.65, 2.5, "#ffd98a", lengan="#8a5a3a", kaki="#8a5a3a", sepatu="#4a2c20", kelopak="#f0bd62", alis_="#ffffff", pipi="#ff9a6a"); b = r.bd
    [cyl((0, .02, .1 + k*.17), .46 - .005*k, .09, "#c9963e", b, line=.02) for k in range(5)]
    for q in (-1, 1): ball((q*.2, r.fy - .1, r.fz - .36), (.25, .08, .09), "#ffffff", b, rot=(0, q*16, 0), line=.018)
    [tube([(q*.1, .1, 2.47), (q*.28, .08, 2.58 + .03*q), (q*.5, .06, 2.5)], .045, "#ffffff", b, line=.014) for q in (-1, 1)]
    if selempang: lempeng([(-.62, .98), (-.42, 1.14), (.55, .3), (.4, .1)], -.5, -.44, MERAH, b, line=.02)
    r.root.scale = (s,)*3; r.s = s; return r
def ledi(loc, yaw=0, s=1.0):
    """Ledi: lampu LED, kubah susu, badan putih bersirip, headphone toska."""
    r = benda(loc, yaw, "bohlam", 1.5, 2.3, "#f7fdff", lengan="#2f7f9a", kaki="#2f7f9a", sepatu="#ff5a9a", kelopak="#a9e6f2", alis_="#1f4a66", pipi="#ffb3cc", bulu=True); b = r.bd
    cyl((0, .02, .62), .4, .72, "#ffffff", b, r2=.64, line=.024); [box((x, -.52 + abs(x)*.35, .66), (.05, .06, .55), "#b9d3de", b, rot=(-14, 0, 0), bevel=.01, line=0) for x in (-.3, -.1, .1, .3)]; cyl((0, .02, .14), .34, .26, "#9aa7b4", b)
    for q in (-1, 1): ball((q*.78, 0, r.fz + .02), (.14, .24, .26), BIRU, b); ball((q*.88, 0, r.fz + .02), (.08, .15, .16), "#ff5a9a", b, line=.016)
    tube([(.8*math.cos(a), .02, r.fz + .86*math.sin(a)) for a in (math.radians(12 + i*15.6) for i in range(11))], .06, BIRU, b)
    r.root.scale = (s,)*3; r.s = s; return r
def tamu(loc, warna, yaw=0, s=.55, bentuk="kotak"):
    r = benda(loc, yaw, bentuk, 1.4, 1.7, warna, lengan=_gelap(warna, .75), kaki=_gelap(warna, .75), kelopak=_gelap(warna, .9)); r.root.scale = (s,)*3; return r
def balon(x, y, z, c, i):
    e = empty((x, y, z)); ball((0, 0, 0), (.34, .3, .42), c, e); tube([(0, 0, -.42), (.06, 0, -.9), (-.04, 0, -1.5)], .015, "#ffffff", e, line=.008, shadow=False); K(e, "location", [(t*.8, (x + (.05 if (t + i) % 2 else -.05), y, z + (.1 if (t + i) % 2 else -.06))) for t in range(int(DUR()/.8) + 2)]); return e
def aula(X=0, spanduk=True):
    """Aula kantor hijau pupus: lis kayu, bendera segitiga, balon."""
    box((X, 2.6, 4), (16, .1, 14), "#7fcfb0", bevel=0, line=0); box((X, -3, -.06), (16, 11.2, .12), "#e6b98a", bevel=0); box((X, 2.5, .7), (16, .08, 1.4), "#5fb394", bevel=0, line=.02); box((X, 2.44, .14), (16, .1, .28), "#a8623a", bevel=.03)
    for i in range(-7, 8): lempeng([(X + i*.62 - .26, 5.75 - .02*i*i*.4), (X + i*.62 + .26, 5.75 - .02*i*i*.4), (X + i*.62, 5.2 - .02*i*i*.4)], 2.3, 2.33, (MERAH, EMAS, BIRU, "#ff8fc0")[i % 4], line=.016)
    [balon(X + x, 1.9, z, c, i) for i, (x, z, c) in enumerate(((-2.2, 3.1, MERAH), (-1.85, 2.5, EMAS), (2.2, 3.0, "#ff8fc0"), (1.9, 2.35, BIRU)))]
    if spanduk:
        e = empty((X, 1.7, 4.0)); box((0, 0, 0), (3.5, .06, .78), MERAH, e, bevel=.03); text("SELAMAT PENSIUN", (0, -.06, 0), .32, "#ffffff", e); return e
def asap_banyak(r, t0, z=2.6):
    e = empty((0, -.1, z), r.bd); muncul(e, t0); [steam(empty((x, 0, 0), e), 0, 2, 1.7, DUR() + 1) for x in (-.4, .35)]

@adegan(1)      # acara perpisahan
def satu():
    p, h, J = TD("1a", "pensiun"), TD("1a", "panas"), T0("1b"); D = DUR(); aula(); halo((0, .9, 2.75), 1.45, PANAS_)
    r = pijar((0, -.1, .98), 3); ekspresi(r, [(0, "senang"), (p, "kaget"), (h, "sedih"), (J, "sedih"), (T1("1b"), "senang")]); bicara(r, [ENV("1b")], big=1.3); goyang(r, kuat=3, tempo=.45); tatap(r, [(0, "depan"), (p, "kiri"), (p + .5, "kanan"), (h, "atas"), (J - .1, "depan")])
    k = empty((-.36, -.35, .05), r.hL); box((0, 0, 0), (1.0, .55, .62), "#c98b4e", k, bevel=.03); box((0, -.29, .0), (.5, .02, .2), KRIM, k, bevel=.01, line=.01); [ball((x, 0, .38), (.12, .12, .16), c, k) for x, c in ((-.25, "#5fd08a"), (.2, "#ff8fc0"))]
    pose(r, "L", [(0, "pegang")]); pose(r, "R", [(0, "angkat"), (.7, "samping"), (h, "kepala"), (J - .1, "dada")]); asap_banyak(r, h - .1)
    for i, (x, c, b) in enumerate(((-1.65, "#ff9f6a", "kotak"), (1.65, "#8ab6ff", "tabung"))):
        q = tamu((x, -.7, .55), c, -10 if x > 0 else 10, .56, b); ekspresi(q, [(0, "senang"), (h, "kaget"), (J, "biasa")]); goyang(q, kuat=5, tempo=.3); tatap(q, [(0, "kanan" if x < 0 else "kiri"), (h + .6, "depan")]); pose(q, "LR", [(j*.24, "dada" if j % 2 else "depan") for j in range(max(2, int(h/.24)))] + [(h, "muka")], .12)
    kam([(0, 9.5, 0, 2.75), (p - .15, 9.2, 0, 2.75), (p + .2, 15.4, 0, 2.55), (J - .1, 14.8, 0, 2.55), (J + .2, 11.4, 0, 2.6), (D, 10.8, 0, 2.6)])

def koin(warna, parent=None):
    e = empty((0, 0, 0), parent); cyl((0, 0, 0), .4, .16, warna, e, line=.022); m = empty((0, 0, 0), e, (-90, 0, 0)); lempeng([(.08, .26), (-.16, -.02), (0, -.02), (-.08, -.26), (.16, .05), (.01, .05)], -.1, -.08, "#ffffff", m, line=.01); return e
@adegan(2)      # rapor sepuluh koin: sembilan panas, satu cahaya
def dua():
    s, n, a, u, J = [TD("2a", x) for x in ("sepuluh", "sembilan", "panas", "satu")] + [T0("2b")]; D = DUR()
    ruang("#4a3b7a", "#c9a27a", lis="#2f2554", pola="garis"); halo((0, 1.2, 2.8), 1.5, PANAS_)
    r = pijar((0, .2, .98), 0, .96); m = (0, -.75, 2.2); ekspresi(r, [(0, "curiga"), (s, "senang"), (n - .1, "kaget"), (u + .3, "sedih"), (J, "senang")]); bicara(r, [ENV("2b")], big=1.3); goyang(r, kuat=3, tempo=.35); pose(r, "LR", [(0, "samping"), (s, "pinggang"), (n - .1, "angkat"), (u, "samping"), (J, "dada")]); tatap(r, [(0, "kanan"), (n - .1, "kiri"), (u, "kanan"), (J, "depan")])
    K(r.mo, "scale", [(0, (.8, 1, .14)), (s - .05, (.8, 1, .14)), (s + .1, (1.1, 1, 1.5)), (n + .9, (1.1, 1, 1.5)), (n + 1.0, (.8, 1, .14)), (u, (1.1, 1, 1.5)), (u + .25, (.8, 1, .14))])
    for x, t, c in ((-1.4, "PANAS", "#ff5a2a"), (1.4, "CAHAYA", "#ffb400")): box((x, -.6, .4), (1.12, 1.0, .8), "#fff4d8", bevel=.05); papan(t, (x, -1.18, .42), 1.12, .42, c, "#ffffff", .22)
    for i in range(10):      # masuk ke mulut dari kanan
        c = koin(EMAS); t = s + i*max(.06, (n - .35 - s)/10); P = [(0, (2.9, -1.2, 2.5)), (max(.01, t - .3), (2.9, -1.2, 2.5)), (t - .12, (1.3, -1.3, 3.0)), (t + .05, m)]; K(c, "location", P); K(c, "rotation_euler", [(0, (90, 0, 0)), (max(.02, t - .3), (90, 0, 0)), (t, (90, 200, 0))], deg=True); K(c, "scale", [(0, (.8,)*3), (t - .06, (.8,)*3), (t + .06, (.001,)*3)])
    for i in range(10):      # keluar
        pn = i < 9; c = koin("#ff6a3a" if pn else "#ffe14a"); t = n + i*.1 if pn else u + .1; x, z = (-1.4, .89 + i*.17) if pn else (1.4, .89)
        K(c, "scale", [(0, (.001,)*3), (t, (.001,)*3), (t + .1, (1,)*3)]); K(c, "location", [(t, m), (t + .2, (x*.6, -1.1, 3.2)), (t + .4, (x, -.6, z)), (t + .46, (x, -.6, z + .05)), (t + .52, (x, -.6, z))]); K(c, "rotation_euler", [(t, (90, 0, 0)), (t + .36, (360, 0, 0))], deg=True)
    e = empty((-1.4, -.7, 2.55)); muncul(e, a); [steam(empty((q, 0, 0), e), 0, 2, 1.5, D + 1) for q in (-.2, .2)]
    g = halo((1.4, .1, 1.1), .75, ("#ffe98a", "#fffbe0"), kuat=.12); h = empty((0, 0, 0)); g.parent = h; saklar(h, [(0, 0), (u + .5, 1)])
    kam([(0, 12.6, 0, 2.6), (s, 14.4, 0, 2.4), (u, 14.2, 0, 2.35), (J - .1, 14, 0, 2.35), (J + .2, 12.2, -.1, 2.45), (D, 11.8, -.1, 2.45)])

def eltokoh(loc, yaw=0, s=1.0):
    """Elektron berhelm sebagai tokoh."""
    r = benda(loc, yaw, "bulat", 1.6, 1.6, "#ffd91a", lengan="#e0b000", kaki="#e0b000", muka=.5, kelopak="#f0c400"); ball((0, .1, 1.45), (.64, .46, .36), "#ffffff", r.bd); box((0, -.3, 1.38), (.84, .3, .08), "#ffffff", r.bd, bevel=.03); r.root.scale = (s,)*3; return r
@adegan(3)      # di dalam kawat pijar
def tiga():
    b, k, sp, d, J = TD("3a", "bara"), TD("3a", "kawat"), TD("3a", "sampai"), TD("3a", "dua"), T0("3b"); D = DUR(); box((0, 4, 3), (30, .1, 30), "#4a1a2a", bevel=0, **RATA)
    for i, (r0, c) in enumerate(((3.1, "#6a2430"), (2.4, "#8f3430"), (1.7, "#b84a2e"))): g = empty((0, 3.8 - i*.15, 2.3)); ball((0, 0, 0), (r0, .03, r0), c, g, **RATA); K(g, "scale", [(0, (.6,)*3), (b, (.7,)*3), (d + .3, (1.15,)*3)] + [(d + .3 + (j + 1)*.3, (1.22 if j % 2 else 1.12,)*3) for j in range(int((D - d)/.3) + 1)])
    # kaca bohlam: lengkung kilau di pinggir
    for q in (-1, 1): tube([(q*2.05, .8, .2), (q*2.35, .8, 2.3), (q*1.7, .8, 4.2)], .05, "#ffe9c9", **RATA)
    N, TURN = 120, 13; pts = [(-2.9 + 5.8*i/N, -.34*math.cos(i/N*TURN*2*math.pi), 2.35 + .4*math.sin(i/N*TURN*2*math.pi)) for i in range(N + 1)]
    C = [(0, "#8a4030"), (b, "#d8402a"), (k, "#ff6a2a"), (sp, "#ffa22e"), (d, "#ffe14a"), (d + .45, "#fffbe0")]
    for i, (t, c) in enumerate(C): o = tube(pts, .085, c, flat=i > 0, line=.026); saklar(o, ([(0, 0)] if t else []) + [(t, 1)] + ([(C[i+1][0], 0)] if i + 1 < len(C) else []))
    for j in range(9):      # elektron berlari di lilitan
        e = elektron(s=.17); t0 = j*.55 - 4.4; v = 4.6; ks = [(t0 + v*i/60, (pts[i*2][0], pts[i*2][1] - .16, pts[i*2][2] + .05)) for i in range(61)]
        while ks[-1][0] < D + .1: ks += [(ks[-1][0] + .02 + v*i/60, (pts[i*2][0], pts[i*2][1] - .16, pts[i*2][2] + .05)) for i in range(61)]
        ks = [q for q in ks if q[0] >= 0]; K(e, "location", ks, interp="LINEAR")
    r = eltokoh((0, -1.2, .55), 0, .92); ekspresi(r, [(0, "senang"), (b, "curiga"), (sp, "kaget"), (d, "panik"), (J, "marah"), (T1("3b") - .2, "pusing")]); bicara(r, [ENV("3b")], big=1.3); goyang(r, kuat=5, tempo=.22); pose(r, "LR", [(0, "pinggang"), (b, "samping"), (sp, "kepala"), (J - .1, "samping")]); tatap(r, [(0, "depan"), (b, "atas"), (d, "depan")]); lompat(r, [i*.5 + d for i in range(max(1, int((J - d - .2)/.5)))], .22)
    w = papan("LEBIH DARI 2.000 °C", (0, -1.0, 3.32), 3.1, .6, "#22222a", EMAS, .27); muncul(w, d - .1)
    e = empty((0, -.1, 1.75), r.bd); muncul(e, d); steam(e, 0, 3, 1.8, D + 1)
    kam([(0, 9.5, 0, 1.8), (b, 11, 0, 1.95), (k, 13.8, 0, 2.1), (d, 14, 0, 2.1), (J - .1, 13.6, 0, 2.1), (J + .15, 11.6, 0, 1.95), (D, 11, 0, 1.9)])

@adegan(4)      # pintu didobrak
def empat():
    H = T1("4a") + .12; J = T0("4b"); n = TD("4b", "nggak"); D = DUR(); sp = aula(); X = .95
    K(sp, "rotation_euler", [(0, (0, 0, 0)), (H, (0, 0, 0)), (H + .2, (0, 20, 0)), (H + .4, (0, 11, 0)), (H + .6, (0, 15, 0))], deg=True)
    box((X, 2.5, 1.65), (1.95, .12, 3.3), "#a8623a", bevel=.03); box((X, 2.42, 1.6), (1.6, .06, 3.1), "#dffaff", bevel=0, **RATA)
    dp = empty((X + .8, 2.3, 0)); box((-.8, 0, 1.6), (1.6, .1, 3.1), "#c98b4e", dp, bevel=.03); [box((-.8, -.06, z), (1.1, .04, 1.0), "#b5763c", dp, bevel=.03, line=.014) for z in (.9, 2.3)]; ball((-1.4, -.12, 1.55), (.1,)*3, EMAS, dp); K(dp, "rotation_euler", [(0, (0, 0, 0)), (H - .06, (0, 0, 0)), (H + .06, (0, 0, 118)), (H + .2, (0, 0, 100)), (H + .35, (0, 0, 108))], deg=True)
    r = pijar((-1.1, -.2, .92), 6, .84); ekspresi(r, [(0, "senang"), (H - .5, "curiga"), (H, "panik"), (J, "kaget"), (n, "sinis")]); goyang(r, kuat=3, tempo=.4); pose(r, "LR", [(0, "samping"), (H - .05, "angkat"), (J, "dada")]); tatap(r, [(0, "depan"), (H - .5, "kanan"), (n + .4, "depan")]); lompat(r, [H], .45)
    l = ledi((X, -.2, .98), -5, .96); K(l.root, "location", [(0, (X, 1.7, .98)), (H + .05, (X, 1.7, .98)), (H + .3, (X, .4, 1.7)), (H + .55, (X, -.2, .98)), (H + .62, (X, -.2, .92)), (H + .7, (X, -.2, .98))]); K(l.root, "scale", [(0, (.001,)*3), (H, (.96,)*3)], interp="CONSTANT")
    for o in list(bpy.data.objects):      # lengan bukan anak root: sembunyikan sampai pintu terbuka
        if o.type == "CURVE" and any(m.type == "HOOK" and m.object in (l.eL, l.eR) for m in o.modifiers): K(o, "hide_render", [(0, True), (H, False)], interp="CONSTANT")
    ekspresi(l, [(0, "senang"), (n, "sinis"), (n + .8, "senang")]); bicara(l, [ENV("4b")], big=1.3); goyang(l, kuat=4, tempo=.32); pose(l, "R", [(0, "angkat"), (J + .9, "pinggang")]); pose(l, "L", [(0, "pinggang"), (n, "jempol")]); tatap(l, [(0, "depan"), (n, "kiri"), (n + .7, "depan")])
    g = empty((0, 0, 0)); q = halo((X, .9, 2.55), 1.3, DINGIN_, g); saklar(g, [(0, 0), (H + .55, 1)])
    random.seed(4)
    for i in range(26): o = box((0, 0, 0), (.12, .03, .12), (MERAH, EMAS, BIRU, "#ff8fc0", "#ffffff")[i % 5], bevel=0, line=.01, flat=True, shadow=False); a = random.uniform(-2.2, 2.2); K(o, "location", [(0, (X, 2.2, -9)), (H, (X, 1.8, 1.8)), (H + .3, (a, -1.2, 3.2 + random.random())), (H + 2.6, (a*1.1, -1.2, .03))]); K(o, "rotation_euler", [(H, (0, 0, 0)), (H + 2.6, (5, 9 + i, 3))])
    kam([(0, 14.6, 0, 2.5), (H - .05, 14, .1, 2.5)] + guncang(H, 0, 2.5, 14.8, .18, 9) + [(J - .1, 14.6, 0, 2.5), (J + .3, 13.4, .2, 2.4), (D, 12.8, .2, 2.4)])

@adegan(5)      # di dalam keping LED: melompat turun, tenaga jadi cahaya
def lima():
    m, k, c = TD("5a", "lompat"), TD("5a", "keping"), TD("5a", "cahaya"); D = DUR(); box((0, 4, 3), (30, .1, 30), "#152a5e", bevel=0, **RATA); [box((i*.8, 3.9, 3), (.02, .02, 20), "#23407f", bevel=0, **RATA) for i in range(-6, 7)]; [box((0, 3.9, i*.8), (20, .02, .02), "#23407f", bevel=0, **RATA) for i in range(-3, 10)]
    A, B = 2.0, .55      # tinggi teras
    box((-2.35, .4, A/2 - 2), (3.9, 2.4, A + 4), "#3f6fd8", bevel=.08); box((2.0, .4, B/2 - 2), (4.8, 2.4, B + 4), "#ff7fb0", bevel=.08); box((-2.35, -.85, A - .1), (3.9, .1, .16), "#8fb4ff", bevel=.02, line=0); box((2.0, -.85, B - .1), (4.8, .1, .16), "#ffc0d8", bevel=.02, line=0)
    w = papan("KEPING LED", (.35, -1.0, -.12), 2.2, .55, "#ffffff", "#22222a", .28); muncul(w, k - .1)
    s = .8; r = eltokoh((-1.25, -.2, A + .95*s), 6, s); L = m + .75; ekspresi(r, [(0, "senang"), (m, "kaget"), (L, "senang")]); pose(r, "LR", [(0, "pinggang"), (m - .1, "angkat"), (L + .3, "samping"), (c, "angkat")]); goyang(r, kuat=5, tempo=.25); tatap(r, [(0, "depan"), (m - .4, "kanan"), (m, "bawah"), (L, "depan"), (c, "atas"), (c + .8, "depan")])
    zA, zB = A + .95*s, B + .95*s; K(r.root, "location", [(0, (-1.25, -.2, zA)), (max(.05, m - .1), (-1.25, -.2, zA)), (m + .02, (-1.2, -.2, zA - .1)), (m + .3, (-.1, -.3, zA + .75)), (L, (1.0, -.3, zB)), (L + .07, (1.0, -.3, zB - .1)), (L + .16, (1.0, -.3, zB)), (c, (1.0, -.3, zB)), (c + .2, (1.0, -.3, zB + .4)), (c + .4, (1.0, -.3, zB)), (c + .6, (1.0, -.3, zB + .3)), (c + .8, (1.0, -.3, zB))])
    g = halo((1.0, 1.2, B + 1.4), 1.35, ("#ffe98a", "#fffbe0"), kuat=.1); h = empty((1.0, 0, 0)); g.parent = h; g.location.x = 0; saklar(h, [(0, 0), (c - .1, 1)])
    for i in range(12):      # sinar di sekitar tokoh
        a = i*math.pi/6; e = empty((1.0 + 1.6*math.cos(a), 1.0, B + 1.4 + 1.6*math.sin(a)), rot=(0, -math.degrees(a), 0)); box((0, 0, 0), (.34, .05, .09), "#ffe14a", e, bevel=0, line=.012, flat=True, shadow=False); muncul(e, c + (i % 3)*.08)
    for i in range(int(D/.38) + 6):      # elektron kecil melompat, foton terbang ke atas
        t = i*.38 - 1.4; e = elektron(s=.2); y = -.7 + (i % 3)*.25; q = [(t, (-3.2, y, A + .2)), (t + .9, (-.7, y, A + .2)), (t + 1.1, (-.25, y, A + .55)), (t + 1.45, (.3, y, B + .2)), (t + 3.0, (3.4, y, B + .2))]
        q = [(a, v) for a, v in q if a >= 0]
        if not q: continue
        K(e, "location", ([(0, (-3.2, y, -9))] if t > 0 else []) + q, interp="LINEAR"); u = t + 1.45
        if u > .05: f = ball((0, 0, 0), (.15,)*3, "#fff27a", line=.02, flat=True, shadow=False); K(f, "location", [(0, (.3, -1.0, B + .4)), (u, (.3, -1.0, B + .4))] + [(u + j*.18, (.3 + .14*(1 if j % 2 else -1), -1.0, B + .4 + j*.55)) for j in range(1, 8)]); K(f, "scale", [(0, (.001,)*3), (u, (1.4,)*3), (u + 1.2, (.001,)*3)], interp="CONSTANT")
    kam([(0, 11.5, -.8, 2.9), (m - .15, 11.8, -.75, 2.85), (L, 14.2, 0, 2.25), (c, 14, .1, 2.2), (D, 13, .25, 2.2)])

@adegan(6)      # prasmanan watt: 60 lawan 9 potong
def enam():
    a, b, l, n, J = TD("6a", "terang"), TD("6a", "enam"), TD("6a", "led"), TD("6a", "sembilan"), T0("6b"); D = DUR(); ruang("#ff9f8a", "#c9a27a", lis="#8a3f3a", pola="garis")
    box((0, -.55, .56), (4.6, 1.1, 1.12), "#ffffff", bevel=.05); [ball((-2.1 + i*.6, -1.12, 1.0), (.3, .05, .2), BIRU, line=.016) for i in range(8)]; [cyl((x, -.55, 1.16), .62, .07, "#e9f0f4") for x in (-1.08, 1.08)]
    P = pijar((-1.08, .55, 1.38), 4, .86, selempang=False); L = ledi((1.08, .55, 1.45), -4, .86)
    for x, w in ((-1.08, PANAS_), (1.08, DINGIN_)): g = empty((x, 0, 0)); halo((0, 1.5, 2.95), 1.05, w, g); saklar(g, [(0, 0), (a - .1, 1)])
    ekspresi(P, [(0, "senang"), (b, "senang"), (n, "kaget"), (J, "sinis"), (J + 1.0, "marah")]); ekspresi(L, [(0, "senang"), (b, "kaget"), (l, "senang"), (J, "sinis")]); bicara(P, [ENV("6b")], big=1.3); goyang(P, kuat=3, tempo=.35); goyang(L, kuat=3, tempo=.4); tatap(P, [(0, "depan"), (b, "bawah"), (l, "kanan"), (J, "depan")]); tatap(L, [(0, "depan"), (b, "kiri"), (l, "bawah"), (n + .7, "depan"), (J, "kiri")])
    pose(P, "L", [(0, "samping"), (a, "angkat"), (b, "samping")]); pose(P, "R", [(0, "samping"), (J, "angkat")]); pose(L, "R", [(0, "samping"), (a, "angkat"), (b, "samping"), (n, "jempol")]); pose(L, "L", [(0, "samping")])
    u, i = .165, 0
    for z, (nx, ny) in enumerate(((5, 4), (4, 4), (4, 3), (3, 2), (2, 2), (2, 1))):      # 60 potong
        for x in range(nx):
            for y in range(ny): o = box((-1.08 + (x - (nx - 1)/2)*u, -.6 + (y - (ny - 1)/2)*u, 1.28 + z*u), (.155,)*3, ("#ffb02e", "#ff7a3a", EMAS)[i % 3], bevel=.02, line=.012); muncul(o, b - .1 + i*.016); i += 1
    for i in range(9): o = box((1.08 + (i % 3 - 1)*u, -.6 + (i//3 - 1)*u, 1.28), (.155,)*3, (BIRU, "#7fe0c0", "#8ab6ff")[i % 3], bevel=.02, line=.012); muncul(o, n - .1 + i*.05)
    t = papan("SAMA TERANG", (0, -1.3, .5), 2.4, .6, EMAS, ukuran=.29); muncul(t, a - .1, b - .3)
    muncul(papan("60 WATT", (-1.08, -1.3, .5), 1.6, .56, "#ff5a2a", "#ffffff", .28), b); muncul(papan("±9 WATT", (1.08, -1.3, .5), 1.6, .56, "#189ab8", "#ffffff", .28), n)
    kam([(0, 14.6, 0, 2.45), (a, 14.9, 0, 2.4), (J - .1, 14.5, 0, 2.4), (J + .2, 11.6, -.55, 2.5), (D, 11, -.6, 2.5)])

@adegan(7)      # belanja lampu, lalu cara mengganti
def tujuh():
    w, l, R, m, d, p = TD("7a", "watt"), TD("7a", "lumen"), T0("7b"), TD("7b", "mati"), TD("7b", "dingin"), TD("7b", "putar"); D = DUR()
    ruang("#bfe3f2", "#e0c49a", lis="#4f8fa8"); [box((0, 2.3, z), (9, .5, .1), "#ffffff", bevel=.02) for z in (3.75, 2.55, 1.35)]; [box((-2.4 + i*.55, 2.2, z + .3), (.4, .3, .5), (MERAH, EMAS, BIRU, "#5fd08a")[(i + int(z*2)) % 4], bevel=.02, line=.014) for z in (3.8, 2.6, 1.4) for i in range(10)]
    o = orang((-1.0, -.2, 0), 10, baju="#7a5af0", celana="#3a3a55", hijab="#ffb3c7"); ekspresi(o, [(0, "biasa"), (w, "curiga"), (l, "senang")]); goyang(o, kuat=2, tempo=.5); pose(o, "L", [(0, "samping"), (w, "muka"), (l, "pinggang")]); pose(o, "R", [(0, "samping"), (l - .15, "tunjuk"), (l + 1.4, "jempol")]); tatap(o, [(0, "kanan"), (w - .2, "depan"), (w + .4, "kanan"), (l + 1.0, "depan")])
    box((.95, -.1, .3), (1.8, 1.1, .6), "#4f8fa8", bevel=.05); e = empty((.95, -.2, .6)); box((0, 0, 1.35), (1.6, .8, 2.7), "#ffffff", e, bevel=.05); box((0, -.41, 2.0), (1.4, .03, 1.15), "#d6f7ff", e, bevel=.03, line=.014); ball((0, -.45, 2.12), (.36, .05, .36), "#fff27a", e, line=.022, flat=True); box((0, -.45, 1.68), (.26, .06, .3), "#9aa7b4", e, bevel=.02, line=.016)
    for z, s0, t, c1, c2 in ((1.1, "9 WATT", w - .15, "#dfe3e6", "#22222a"), (.48, "800 LUMEN", l - .1, EMAS, "#22222a")):
        g = empty((0, -.47, z), e); box((0, 0, 0), (1.4, .06, .48), c1, g, bevel=.03, line=.018); text(s0, (0, -.05, 0), .22, c2, g); K(g, "scale", [(0, (1,)*3), (t, (1,)*3), (t + .15, (1.28,)*3), (t + .6, (1.12,)*3)] + ([(l, (1,)*3)] if t < l - .7 else []))
    [panah((1.98, -.8, 1.08), 180, l + .1, None, MERAH, .7)]
    # ganti lampu
    X = 20; box((X, 2.6, 4), (12, .1, 14), "#ffe3a8", bevel=0, line=0); box((X, -3, -.06), (12, 11.2, .12), "#c98f62", bevel=0); box((X, 2.48, .14), (12, .1, .28), "#a8623a", bevel=.03); F = m + .2
    q = orang((X - .62, -.1, .55), 12, baju="#2f9f6a", celana="#4a3a5a"); box((X - .62, 0, .5), (1.2, .9, .12), "#a8623a", bevel=.03); [box((X - .62 + a, b, .22), (.12, .12, .45), "#8a4c2c", bevel=.02) for a in (-.45, .45) for b in (-.3, .3)]
    la = bohlam((X + .72, -.35, 3.35), [(0, 1), (F, 0)], 1.15); st = empty((X + .72, -.5, 3.75)); muncul(st, F, p); steam(st, 0, 2, 1.8, D + 1); ps = empty((X + .72, -.35, 2.88)); K(la, "rotation_euler", [(0, (0, 0, 0)), (p + .15, (0, 0, 0)), (D, (0, 0, 720))], deg=True, interp="LINEAR")
    [box((X + .72, -.35, 3.62), (.36, .36, .1), "#ff5a4a", bevel=.02)]
    ekspresi(q, [(0, "biasa"), (d, "ngantuk"), (p, "senang")]); goyang(q, kuat=1.5); tatap(q, [(0, "depan"), (m, "kanan"), (d + .2, "depan"), (p, (-18, 26))]); pose(q, "R", [(0, "samping"), (p, ((.75, -.2, .7), (1.55, -.35, 1.75)))]); pose(q, "L", [(0, "samping"), (d, "pinggang")])
    k = empty((X + 1.6, 2.45, 2.2)); box((0, 0, 0), (.62, .1, .8), "#ffffff", k, bevel=.05); t = empty((0, -.07, 0), k); box((0, -.05, 0), (.3, .12, .46), "#dfe6ea", t, bevel=.03); K(t, "rotation_euler", [(0, (16, 0, 0)), (F - .05, (16, 0, 0)), (F + .03, (-16, 0, 0))], deg=True); y = papan("MATI", (X + 1.6, 2.2, 1.55), .85, .38, MERAH, "#ffffff", .22); muncul(y, F)
    for i, (s0, c, t0, t1) in enumerate((("1. SAKLAR MATI", MERAH, m - .1, d - .12), ("2. TUNGGU DINGIN", "#189ab8", d, p - .12), ("3. BARU DIPUTAR", "#2f9f6a", p, None))): muncul(papan(s0, (X, -1.5, .42), 2.9, .6, c, "#ffffff", .28), t0, t1)
    kam([(0, 13.4, 0, 2.2), (l, 12.8, .1, 2.15), (R - .18, 12.4, .2, 2.15), (R - .14, 14.6, X + .1, 2.5), (D, 13.6, X + .1, 2.5)])

@adegan(8)      # kerja baru: menghangatkan anak ayam
def delapan():
    k, J, b = TD("8a", "kerja"), T0("8b"), TD("8b", "butuh"); D = DUR(); box((0, 2.6, 4), (16, .1, 14), "#6a3f2c", bevel=0, line=0); [box((i*.8, 2.5, 4), (.72, .06, 14), "#8a5638" if i % 2 else "#7d4c32", bevel=.02, line=.014) for i in range(-6, 7)]; box((0, -3, -.06), (16, 11.2, .12), "#e6bd5a", bevel=0); random.seed(8)
    for i in range(60): x, y = random.uniform(-2.6, 2.6), random.uniform(-3, 2); box((x, y, .03), (.5, .04, .04), ("#ffe08a", "#d9a63c")[i % 2], rot=(0, random.uniform(-14, 14), random.uniform(0, 180)), bevel=0, line=.008)
    halo((0, 1.6, 2.7), 2.1, ("#c9702e", "#ffab4a")); halo((0, 1.3, 2.75), 1.1, PANAS_)
    r = pijar((0, .1, .98), 0, 1.0, selempang=False); ekspresi(r, [(0, "kaget"), (k, "sedih"), (J, "senang")]); bicara(r, [ENV("8b")], big=1.3); goyang(r, kuat=4, tempo=.4); pose(r, "LR", [(0, "samping"), (J - .1, "dada"), (b, "angkat")]); tatap(r, [(0, "kiri"), (.5, "kanan"), (J - .1, "bawah"), (J + .4, "depan")])
    e = papan("KANDANG AYAM", (0, 2.2, 4.05), 2.7, .6, "#ffe9b8", "#6a2f1c", .3)
    for i, (x, y, s) in enumerate(((-1.35, -.6, .62), (1.3, -.7, .6), (-.85, -1.4, .55), (.8, -1.5, .56), (-1.75, -1.6, .5), (1.75, -1.7, .5), (0, -1.9, .5))):
        c = burung((x, y, .02), 12 if x < 0 else -12, "#ffe14a", "#fff4b8", "#ff8a2a", s); q = -1 if x < 0 else 1; g = .25 + i*.12; ks = [(0, (x + q*3.2, y, .02))] + [(g + j*.16, (x + q*3.2*(1 - (j + 1)/6), y, .02 + (.22 if j % 2 == 0 else 0))) for j in range(6)]; t = g + 1.0
        while t < D: ks += [(t + (i % 3)*.12, (x, y, .02)), (t + .14 + (i % 3)*.12, (x, y, .3)), (t + .28 + (i % 3)*.12, (x, y, .02))]; t += .75
        K(c.root, "location", ks); ekspresi(c, [(0, "biasa"), (J, "senang")]); tatap(c, [(0, "kanan" if x < 0 else "kiri"), (b + .3, "depan")]); [K(o, "rotation_euler", [(j*.14, (0, z*(38 if j % 2 else 5), 0)) for j in range(int(D/.14) + 2)], deg=True) for o, z in ((c.sL, 1), (c.sR, -1))]
    c = burung((0, 0, 2.52), 0, "#ffe14a", "#fff4b8", "#ff8a2a", .5); c.root.parent = r.bd; ekspresi(c, [(0, "senang")]); goyang(c, kuat=6, tempo=.3); K(c.root, "scale", [(0, (.001,)*3), (J - .1, (.001,)*3), (J + .05, (.62,)*3), (J + .15, (.5,)*3)])
    kam([(0, 11, 0, 2.6), (.5, 11.2, 0, 2.55), (k, 14.8, 0, 2.25), (J, 14.4, 0, 2.25), (b, 13, 0, 2.3), (D, 12.2, 0, 2.35)])

jalan()
