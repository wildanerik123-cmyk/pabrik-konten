import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
import bmesh
from studio import _gelap
EKS.update(senang=(-54, .09, 6), marah=(-30, -.02, -22), curiga=(-28, .02, -12), sinis=(-16, .03, -10), sedih=(-28, .04, 26), ngantuk=(-4, 0, 8))
RATA = dict(line=0, flat=True, shadow=False)
JINGGA, MUDA, EMAS, MARUN, BIRU = "#ff6a2a", "#ffd9e4", "#ffd23f", "#a3163f", "#2f7fe0"

def lempeng(pts, y0, y1, warna, parent=None, **k):
    """Lempeng dari titik (x, z), tebal dari y0 (depan) ke y1."""
    me = bpy.data.meshes.new("p"); b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; Z = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
    b.faces.new(A); b.faces.new(Z[::-1]); [b.faces.new((A[i], Z[i], Z[(i+1) % n], A[(i+1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); o = bpy.data.objects.new("p", me); S.collection.objects.link(o); return finish(o, warna, parent, smooth=False, **k)
def saklar(o, ks): K(o, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in ks], interp="CONSTANT")
def ayun(o, a=5, tempo=.5): K(o, "rotation_euler", [(i*tempo, (0, a if i % 2 else -a, 0)) for i in range(int(DUR()/tempo) + 2)], deg=True)
def zoom3(t, x, z, js=(13.5, 9.5, 6.4), d=.32):
    """Zoom kaget tiga kali ala sinetron."""
    return [q for i, j in enumerate(js) for q in ((t + i*d, j, x, z), (t + (i + 1)*d - .04, j*.97, x, z))]
def hati(loc, s=1.0, warna="#ff3b6b", parent=None):
    e = empty(loc, parent); P = [(16*math.sin(a)**3/34, (13*math.cos(a) - 5*math.cos(2*a) - 2*math.cos(3*a) - math.cos(4*a))/34) for a in (i*math.pi/16 for i in range(32))]
    m = empty((0, 0, 0), e); lempeng(P, -.07, .07, warna, m, line=.022); K(m, "scale", [(i*.35, (s*(1.14 if i % 2 else .92),)*3) for i in range(int(DUR()/.35) + 2)]); return e

def genset(loc, yaw=0, s=1.0, rusak=None):
    """Bang Genset: mesin jingga, rangka pipa hitam, jambul, kumis, knalpot berasap."""
    r = benda(loc, yaw, "kotak", 1.75, 1.8, JINGGA, lengan="#33333d", kaki="#33333d", sepatu="#17151c", kelopak="#d9521a", alis_="#17151c", pipi=None, muka=.66); b = r.bd
    tube([(-1.0, .2, .0), (-1.0, .2, 1.98), (1.0, .2, 1.98), (1.0, .2, 0)], .075, "#22222a", b, smooth=False)
    [box((x, -.37, .22), (.09, .03, .24), "#7a2408", b, bevel=.01, line=0) for x in (-.6, -.42, .42, .6)]
    for q in (-1, 1): ball((q*.2, r.fy - .1, r.fz - .37), (.25, .07, .08), "#17151c", b, rot=(0, q*12, 0), line=.014)
    for x, z, a, c in ((-.3, 2.02, .42, 0), (.1, 2.14, .46, 0), (.42, 2.26, .3, 0)): ball((x, -.18, z), (a, .34, .25), "#17151c", b, line=.02)
    tube([(.78, .35, 1.6), (.95, .35, 2.2), (1.2, .35, 2.45)], .1, "#8c94a0", b); r.asap = empty((1.25, .3, 2.5), b); steam(r.asap, 0, 3, 1.7, DUR() + 1)
    cyl((-.62, -.05, 2.06), .16, .14, "#e8483c", b)
    r.root.scale = (s,)*3; r.s = s; return r
def rumah(loc, yaw=0, s=1.0, nyala=((0, 1),)):
    """Neng Rumah: dinding merah muda, atap merah, jendela loteng = lampu (nyala = [(detik, 1/0)])."""
    r = benda(loc, yaw, "kotak", 1.8, 1.75, MUDA, lengan="#ff9dbb", kaki="#ff9dbb", sepatu=MARUN, kelopak="#f5a9c0", alis_="#6b2a3a", pipi="#ff8fae", bulu=True, muka=.61); b = r.bd
    lempeng([(-1.25, 1.62), (1.25, 1.62), (.12, 2.75), (-.12, 2.75)], -.62, .62, "#d8353f", b, line=.028); box((0, -.6, 1.64), (2.5, .1, .13), "#ffffff", b, bevel=.03)
    box((.72, .1, 2.4), (.3, .3, .7), "#b5563c", b, bevel=.02)
    cyl((0, -.64, 2.1), .3, .06, "#ffffff", b, rot=(90, 0, 0)); cyl((0, -.69, 2.1), .22, .04, "#2a2350", b, rot=(90, 0, 0), line=0, flat=True)
    g = empty((0, -.72, 2.1), b); cyl((0, 0, 0), .22, .04, "#ffe14a", g, rot=(90, 0, 0), **RATA); saklar(g, nyala); [box((0, -.76, 2.1), q, "#ffffff", b, bevel=0, line=0) for q in ((.44, .02, .04), (.04, .02, .44))]
    f = empty((-.82, -.68, 1.8), b); [ball((.13*math.cos(a), 0, .13*math.sin(a)), (.09, .05, .09), "#ff5a9a", f, line=.012) for a in (i*1.257 for i in range(5))]; ball((0, -.05, 0), (.07,)*3, EMAS, f, line=.01)
    r.root.scale = (s,)*3; r.s = s; return r
def tiang(loc, yaw=0, s=1.0):
    """Mas PLN: tiang listrik beton yang kalem, palang di kepala, dasi biru."""
    r = benda(loc, yaw, "tabung", 1.35, 2.9, "#c3ced6", lengan="#8a98a5", kaki="#8a98a5", sepatu="#26324a", kelopak="#9aa9b5", alis_="#3a4450", pipi=None, muka=.72); b = r.bd
    cyl((0, .1, 3.1), .16, .5, "#8a98a5", b); box((0, .1, 3.3), (2.3, .2, .17), "#8a5a3a", b, bevel=.03)
    for x in (-.95, 0, .95): cyl((x, .1, 3.5), .13, .24, "#a8552f", b, r2=.09); ball((x, .1, 3.66), (.1,)*3, "#e07a4a", b, line=.016)
    lempeng([(-.1, 1.02), (.1, 1.02), (.17, .42), (0, .24), (-.17, .42)], r.fy - .12, r.fy - .06, BIRU, b, line=.018); box((0, r.fy - .1, 1.06), (.24, .1, .14), "#1f5fb0", b, bevel=.03, line=.016)
    r.root.scale = (s,)*3; r.s = s; return r

def malam(X=0, langit="#3a2470", tanah="#5a3f8a", bulan=True, menyala=False, siluet="#2a1a58", z=0):
    """Kampung waktu mati lampu: semua jendela gelap, bintang, bulan besar."""
    box((X, 9, 6), (30, .1, 40), langit, bevel=0, **RATA); box((X, 0, z - .3), (30, 18, .6), tanah, bevel=0); random.seed(4)
    [ball((X + random.uniform(-3.6, 3.6), 8.8, random.uniform(2.6, 10)), (random.uniform(.025, .055),)*3, "#ffffff", **RATA) for _ in range(55)]
    if bulan: ball((X - 1.7, 8.7, 6.6), (.95, .05, .95), "#fff0b8", **RATA); [ball((X - 1.7 + a, 8.6, 6.6 + c), (q, .03, q), "#f2d98a", **RATA) for a, c, q in ((-.3, .3, .2), (.3, -.1, .14), (-.05, -.45, .17))]
    for i in range(-4, 5):
        h = 1.1 + .55*((i*7) % 3); box((X + i*1.35, 6.5, z + h/2), (1.2, .5, h), siluet, bevel=0, **RATA); lempeng([(X + i*1.35 - .8, z + h), (X + i*1.35 + .8, z + h), (X + i*1.35, z + h + .7)], 6.2, 6.6, siluet, **RATA)
        for a in (-.25, .25): box((X + i*1.35 + a, 6.15, z + h*.6), (.22, .04, .26), "#ffe14a" if menyala else "#1b1040", bevel=0, **RATA)

@adegan(1)      # judul sinetron: rebutan
def satu():
    d, k, J, D = TD("1a", "dua"), TD("1a", "setrum"), T0("1b"), DUR(); malam()
    r = rumah((0, -.5, .8), 0, .82); g = genset((-1.52, .2, .74), 10, .75); p = tiang((1.5, .3, .74), -8, .75)
    ekspresi(r, [(0, "biasa"), (d, "curiga"), (k, "panik"), (J + .6, "sedih")]); bicara(r, [ENV("1b")], big=1.3); goyang(r, tempo=.22, kuat=5); tatap(r, [(0, "kiri"), (d, "kanan"), (d + .5, "kiri"), (k, "depan")]); pose(r, "LR", [(0, "samping"), (k, "kepala"), (J + .9, "samping")])
    for q, a in ((g, "kanan"), (p, "kiri")): ekspresi(q, [(0, "senang"), (d, "marah"), (k, "kaget"), (J + .5, "marah")]); goyang(q, kuat=4, tempo=.33); tatap(q, [(0, a), (k, "depan"), (J, a)])
    pose(g, "R", [(0, "depan"), (d, "tunjuk"), (J, "pinggang")]); pose(g, "L", [(0, "pinggang")]); pose(p, "L", [(0, "depan"), (d, "tunjuk"), (J, "pinggang")]); pose(p, "R", [(0, "pinggang")])
    hati((-1.75, .1, 3.05), .8); hati((.55, .1, 3.85), .7, "#5ab0ff")
    w = empty((0, -1.9, .5)); saklar(w, [(0, 1), (J - .1, 0)]); box((0, 0, 0), (3.5, .1, .66), MARUN, w, bevel=.05); box((0, .05, 0), (3.66, .08, .8), EMAS, w, bevel=.05); text("CINTA SATU COLOKAN", (0, -.08, 0), .28, "#fff4d8", w)
    [petir(None, (x, 5, z), q, 3.2, min(D, k + .9), i, lo=k) for i, (x, z, q) in enumerate(((-.6, 5.6, 10), (1.6, 6.0, -14)))]
    kam([(0, 13.2, 0, 2.15), (.5, 15.6, 0, 2.4), (k, 15.2, 0, 2.4)] + guncang(k + .02, 0, 2.4, 15.2, .1) + [(J - .1, 15, 0, 2.4), (J + .25, 10.5, 0, 2.15), (D, 10, 0, 2.15)])

@adegan(2)      # mati lampu, Bang Genset datang
def dua():
    a, d, h, b, J, N, D = TD("2a", "padam"), TD("2a", "datang"), TD("2a", "gagah"), TD("2a", "bensin"), T0("2b"), T1("2b") + .05, DUR(); malam(langit="#1b2a5e", tanah="#3b4a86", siluet="#14204a")
    r = rumah((1.0, 0, .93), -6, .95, [(0, 1), (a, 0), (a + .1, 1), (a + .2, 0), (N, 1), (N + .08, 0), (N + .16, 1)])
    ekspresi(r, [(0, "senang"), (a, "panik"), (d + .4, "kaget"), (b, "curiga"), (J, "biasa"), (N, "senang")]); goyang(r, kuat=3, tempo=.4); tatap(r, [(0, "depan"), (a, "atas"), (d, "kiri"), (N + .2, "depan")]); pose(r, "LR", [(0, "samping"), (a, "muka"), (d + .5, "dada"), (b, "muka"), (J, "dada"), (N, "angkat")])
    g = genset((-1.1, -.4, .9), 8, .92); masuk(g, d, -5, .5); ekspresi(g, [(0, "senang"), (h, "sinis"), (J, "senang"), (N, "senang")]); bicara(g, [ENV("2b")], big=1.3); K(g.bd, "rotation_euler", [(i*.09, (0, 1.6 if i % 2 else -1.6, 0)) for i in range(int(D/.09) + 2)], deg=True)
    pose(g, "L", [(0, "pinggang"), (h, "angkat"), (h + .8, "pinggang")]); pose(g, "R", [(0, "pinggang"), (J, "dada"), (J + 1.0, "angkat")]); tatap(g, [(0, "kanan"), (h, "depan"), (J - .1, "kanan"), (J + .9, "depan")]); lompat(g, [h, N], .3)
    c = hati((-.05, -.9, 3.35), .85); muncul(c, N + .1)
    kam([(0, 10.4, .95, 2.35), (d - .1, 10.2, .95, 2.35), (d + .3, 15, -.05, 2.55), (J - .1, 14.6, -.05, 2.5), (J + .2, 13, -.3, 2.4), (N - .15, 12.8, -.3, 2.4), (N + .15, 14.8, -.05, 2.5), (D, 14.4, -.05, 2.5)])

@adegan(3)      # zoom kaget tiga kali
def tiga():
    s, u, J, D = TD("3a", "sambung"), TD("3a", "putus"), T0("3b"), DUR(); C = u - .32; malam(langit="#1b2a5e", tanah="#3b4a86", siluet="#14204a")
    r = rumah((.85, 0, .93), -5, .92); g = genset((-1.0, -.2, .86), 6, .86); ekspresi(r, [(0, "senang"), (s, "curiga")]); ekspresi(g, [(0, "senang")]); goyang(r, tempo=.3, kuat=5); goyang(g, tempo=.3, kuat=5); pose(r, "LR", [(0, "angkat"), (s, "dada")]); pose(g, "LR", [(0, "angkat")]); tatap(r, [(0, "kiri"), (s, "kanan")]); tatap(g, [(0, "kanan")]); hati((-.05, -.8, 3.3), .8)
    kabel([(1.6, .3, 2.5), (2.6, .6, 3.0), (4, 1, 3.6)], "#22222a", .06); w = panah((2.0, -.6, 3.35), 100, s, None, "#ff3b30", .8)
    X = 20; box((X, 5, 5), (20, .1, 24), "#5a1f6e", bevel=0, **RATA); box((X, 0, -.3), (20, 9, .6), "#3f1450", bevel=0)      # Mas PLN, lampu sorot
    lempeng([(X - .5, 9), (X + .5, 9), (X + 2.0, 0), (X - 2.0, 0)], 4.7, 4.75, "#8a3a9a", **RATA); cyl((X, 0, .01), 1.7, .03, "#c06ad0", **RATA)
    p = tiang((X, 0, .98), 0, 1.0); ekspresi(p, [(0, "biasa"), (u - .1, "marah"), (u + .4, "sedih")], kedip=False); goyang(p, kuat=1.5, tempo=.5); q = empty((0, -.12, .15), p.hR); tube([(0, 0, -.3), (0, 0, .25)], .03, "#3faf5f", q, line=.012); ball((0, 0, .33), (.16, .14, .15), "#ff3b5b", q); ball((0, -.1, .35), (.08, .08, .08), "#c81f44", q, line=.012)
    pose(p, "R", [(0, "muka"), (u + .2, "dada")]); pose(p, "L", [(0, "samping")]); [box((X + math.sin(i*5.3)*2.2, -1.6 + (i % 3), 0), (.02, .02, .45), "#bfa8f0", (lambda e: (K(e, "location", [(0, (0, 0, 7 - (i % 7)*.9)), (D, (0, 0, 7 - (i % 7)*.9 - 9))], interp="LINEAR"), e)[1])(empty((0, 0, 0))), bevel=0, **RATA) for i in range(26)]
    X2 = 40; box((X2, 5, 5), (20, .1, 24), "#ff8fae", bevel=0, **RATA); box((X2, 0, -.3), (20, 9, .6), "#e86a90", bevel=0); [lempeng([(X2, 2.4), (X2 + 9*math.cos(a), 2.4 + 9*math.sin(a)), (X2 + 9*math.cos(a + .2), 2.4 + 9*math.sin(a + .2))], 4.7, 4.75, "#ffb3c8", **RATA) for a in (i*.4189 for i in range(15))]
    n = rumah((X2, 0, .98), 0, 1.0); ekspresi(n, [(0, "panik")]); bicara(n, [ENV("3b")], big=1.4); goyang(n, kuat=4, tempo=.16); pose(n, "LR", [(0, "samping"), (J, "muka"), (J + .5, "kepala")])
    kam([(0, 14.6, 0, 2.5), (s, 14, .15, 2.5), (C - .04, 13.6, .3, 2.5)] + zoom3(C, X, 2.75) + [(max(C + 1.0, J - .12), 6.2, X, 2.8), (max(C + 1.04, J - .08), 12, X2, 2.3), (J + .4, 9.5, X2, 2.2), (D, 9, X2, 2.2)])

@adegan(4)      # listrik balik lewat trafo
def empat():
    b, t, v, J, D = TD("4a", "balik"), TD("4a", "trafo"), TD("4a", "ribuan"), T0("4b"), DUR()
    box((0, 6, 5), (30, .1, 26), "#0f8f8a", bevel=0, **RATA); box((0, 0, -.3), (30, 13, .6), "#0b6f70", bevel=0); [box((i*1.0, 5.9, 4), (.03, .02, 20), "#17a39c", bevel=0, **RATA) for i in range(-6, 7)]; [box((0, 5.9, i*1.0), (20, .02, .03), "#17a39c", bevel=0, **RATA) for i in range(0, 11)]
    r = rumah((-1.5, 0, .55), 8, .56); ekspresi(r, [(0, "curiga"), (b, "kaget"), (v, "panik")]); goyang(r, kuat=4, tempo=.3); tatap(r, [(0, "depan"), (b, (-14, 26))]); pose(r, "LR", [(0, "samping"), (v, "muka")])
    box((0, .75, 2.4), (.34, .34, 7), "#9aa3ab"); box((0, .5, 2.72), (1.5, .8, .14), "#6b7680")
    T = empty((0, .2, 3.35)); cyl((0, 0, 0), .56, 1.1, "#dfe6ea", T, bevel=.08); [box((x, -.52, 0), (.07, .14, .8), "#aab4bf", T, bevel=.02, line=.012) for x in (-.27, -.09, .09, .27)]; [(cyl((x, 0, .68), .09, .3, "#a8552f", T, r2=.06), ball((x, 0, .87), (.08,)*3, "#e07a4a", T, line=.014)) for x in (-.3, .3)]
    K(T, "scale", [(0, (1,)*3), (t, (1,)*3)] + [(t + .1 + i*.1, (1.09, 1.09, .94) if i % 2 else (.96, .96, 1.08)) for i in range(int((J - t)/.1))] + [(max(J, t + .2), (1,)*3)])
    A = [(-1.4, .1, 1.9), (-1.35, .1, 2.6), (-.95, .1, 3.0), (-.5, .1, 3.2)]; B = [(.3, .1, 4.2), (.9, .1, 4.05), (1.7, .1, 4.1), (3.2, .1, 4.3)]; tube(A, .055, "#22222a"); tube(B, .055, "#22222a")
    for i in range(16):      # rombongan elektron: kecil masuk, besar keluar
        s0 = b - .4 + i*.26; e = elektron(s=.15); ks = [(s0 + j*.28, (x, -.15, z)) for j, (x, y, z) in enumerate(A)] + [(s0 + 1.1, (0, .2, 3.3)), (s0 + 1.35, (.3, -.15, 4.2))] + [(s0 + 1.6 + j*.22, (x, -.15, z)) for j, (x, y, z) in enumerate(B[1:])]
        ks = [k for k in ks if k[0] > 0]
        if len(ks) < 2: continue
        K(e, "location", ks, interp="LINEAR"); f = s0 + 1.1; K(e, "scale", [q for q in [(0, (.001,)*3), (max(.02, s0), (1,)*3), (f - .1, (1,)*3), (f, (.001,)*3), (f + .25, (1.7,)*3), (s0 + 2.1, (.001,)*3)] if q[0] >= 0], interp="CONSTANT")
    w = papan("220 VOLT", (-1.3, -.7, 3.6), 1.3, .46, "#fff8e2", ukuran=.22); muncul(w, .3); w = papan("RIBUAN\nVOLT!", (1.27, -.7, 3.15), 1.4, .9, "#ff3b30", "#ffffff", .28); muncul(w, v)
    q = benda((.75, -1.3, .8), 0, "bulat", 1.6, 1.6, "#ffd91a", lengan="#e0b000", kaki="#e0b000", muka=.5, kelopak="#f0c400"); ball((0, .1, 1.45), (.64, .46, .36), "#ffffff", q.bd); box((0, -.3, 1.38), (.84, .3, .08), "#ffffff", q.bd, bevel=.03)
    K(q.root, "scale", [(0, (.5,)*3), (t, (.5,)*3), (v, (.62,)*3), (v + .16, (1.05,)*3), (v + .28, (.94,)*3)]); K(q.root, "location", [(0, (.75, -1.3, .5)), (t, (.75, -1.3, .5)), (v, (.75, -1.3, .6)), (v + .2, (.75, -1.3, .92))])
    ekspresi(q, [(0, "senang"), (t, "kaget"), (v, "marah"), (J, "kaget"), (T1("4b"), "marah")]); bicara(q, [ENV("4b")], big=1.4); goyang(q, tempo=.2, kuat=5); pose(q, "LR", [(0, "samping"), (t, "kepala"), (v, "angkat"), (J, "samping")]); [petir(None, (x, -1.6, z), a, 1.1, D, i, lo=v) for i, (x, z, a) in enumerate(((-.3, 2.0, -30), (1.95, 2.1, 25), (-.25, .7, 20), (1.95, .8, -30)))]
    kam([(0, 14.2, -.2, 2.55), (b, 14.8, 0, 2.6), (v, 15, 0, 2.6)] + guncang(v + .02, 0, 2.6, 15, .08) + [(J - .1, 14.6, 0, 2.55), (J + .2, 12.4, .4, 2.35), (D, 12.1, .4, 2.35)])

@adegan(5)      # petugas di keranjang
def lima():
    p, J, H, Q, D = TD("5a", "petugas"), T0("5b"), T1("5b") + .3, T0("5c"), DUR(); malam(langit="#24447e", tanah="#2c5a5e", siluet="#1a3260", bulan=False, z=-1.9)
    for z, y in ((3.75, .5), (4.25, .9)): kabel([(-8, y, z + .15), (0, y, z), (8, y, z + .15)], "#17151c", .06)
    box((1.85, .8, 1.4), (.36, .36, 9), "#9aa3ab"); box((1.85, .6, 3.55), (1.3, .2, .18), "#8a5a3a"); [cyl((1.4 + i*.45, .5, 3.7), .1, .22, "#a8552f") for i in range(3)]
    tube([(-2.6, .9, -2.6), (-1.5, .7, -1.2), (-.45, .4, .4)], .2, "#f2b01e", smooth=False); K_ = empty((-.35, 0, .25)); box((0, 0, .5), (1.7, 1.1, 1.0), "#ffc02e", K_, bevel=.08); box((0, 0, 1.02), (1.84, 1.24, .13), "#e09a10", K_, bevel=.04); [box((-.6 + i*.4, -.57, .5), (.18, .03, .7), "#22222a", K_, rot=(0, 28, 0), bevel=0, line=0) for i in range(4)]
    v = orang((-.35, 0, .55), 4, baju="#ff8a2a", celana="#27407a"); x = orang((-.35, 0, .55), 4, xray=True); f = [(H, 1), (H + .12, 0), (H + .24, 1), (H + .36, 0), (H + .48, 1), (H + .62, 0)]; tampil(x, [(0, 0)] + f); tampil(v, [(0, 1)] + [(a, 1 - b) for a, b in f])
    hm = empty((0, 0, 0), v.hd); ball((0, .02, .72), (.6, .54, .4), "#ffffff", hm); box((0, -.42, .68), (.8, .4, .07), "#ffffff", hm, bevel=.03); K(hm, "location", [(0, (0, 0, 0)), (H + .1, (0, 0, 0)), (H + .5, (.8, -.3, 1.7)), (H + 1.0, (2.0, -.5, .8)), (H + 1.7, (3.4, -.6, -5))]); K(hm, "rotation_euler", [(H, (0, 0, 0)), (H + 1.7, (0, 400, 0))], deg=True)
    v.hair.scale = (.001,)*3; saklar(v.af, [(0, 0), (H + .3, 1)])
    ekspresi(v, [(0, "biasa"), (J, "senang"), (H, "panik"), (H + 1.0, "pusing"), (Q, "marah")]); bicara(v, [ENV("5b"), ENV("5c")], big=1.3); goyang(v, kuat=2.5, tempo=.4); tatap(v, [(0, "atas"), (J - .2, "depan"), (H, "depan"), (Q - .5, "kiri"), (Q, "depan")])
    for r in (v, x): pose(r, "R", [(0, "angkat"), (J, "jempol"), (J + 1.3, "angkat"), (H + 1.0, "samping"), (Q, "tunjuk")]); pose(r, "L", [(0, "samping"), (J, "pinggang"), (H, "angkat"), (H + 1.0, "pinggang")])
    kn = empty((0, -.1, .1), v.hR); box((0, 0, .14), (.09, .07, .5), "#aab4bf", kn, bevel=.02, line=.016); saklar(kn, [(0, 1), (H, 0)]); a = empty((0, .05, 1.35), v.hd); muncul(a, H + .8); steam(a, 0, 3, 1.8, D + 1)
    [petir(None, (a_, -.9, z), q, 1.5, H + .9, i, lo=H) for i, (a_, z, q) in enumerate(((.75, 3.4, 15), (-1.5, 3.3, -25), (1.0, 2.2, 35), (-1.7, 2.1, -40), (-.3, 3.95, 5)))]
    w = papan("PETUGAS", (-.35, -.75, .74), 1.35, .42, "#ffffff", BIRU, .22); muncul(w, p)
    kam([(0, 16.5, .3, 2.6), (p + .3, 13.6, .05, 2.65), (H - .05, 11.8, -.2, 2.75)] + guncang(H, -.2, 2.75, 12.8, .18, 9) + [(Q - .2, 11.5, -.3, 2.75), (Q + .2, 9.8, -.35, 2.75), (D, 9.4, -.35, 2.75)])

@adegan(6)      # PLN pulang, tabrakan di ruang tamu
def enam():
    n, k, J, D = TD("6a", "nyala"), TD("6a", "tabrak"), T0("6b"), DUR(); H = k + .3
    ruang("#ff9fb5", "#d98a5a", lis="#a8425a", pola="wainscot", warna_pola="#f27f9b"); box((0, 2.45, 4.1), (1.3, .08, 1.0), EMAS, bevel=.03); box((0, 2.4, 4.1), (1.1, .06, .8), "#fff4d8", bevel=.02); hati((0, 2.3, 4.1), .55)
    r = rumah((0, 1.0, .72), 0, .72); ekspresi(r, [(0, "biasa"), (n - .1, "kaget"), (k, "panik"), (J, "sedih")]); goyang(r, kuat=4, tempo=.3); pose(r, "LR", [(0, "dada"), (n, "muka"), (k, "kepala"), (J, "muka")]); tatap(r, [(0, "kiri"), (n, "kanan"), (H, "depan"), (J, "kiri")])
    g = genset((-1.15, -.6, .8), 14, .82); p = tiang((1.3, -.4, .8), -12, .8); x, y, z = p.root.location; K(p.root, "location", [(0, (x + 4, y, z)), (n - .1, (x + 4, y, z)), (n + .3, (x - .06, y, z)), (n + .42, (x, y, z)), (H - .2, (x + .3, y, z)), (H, (x - .45, y, z)), (H + .25, (x + .15, y, z))])
    x, y, z = g.root.location; K(g.root, "location", [(0, (x, y, z)), (H - .25, (x - .3, y, z)), (H, (x + .4, y, z)), (H + .18, (x - .3, y, z + .7)), (H + .42, (x - .1, y, z - .28))]); K(g.root, "rotation_euler", [(0, (0, 0, 14)), (H, (0, 0, 14)), (H + .42, (0, -13, 14))], deg=True)
    ekspresi(g, [(0, "senang"), (n + .2, "marah"), (H, "panik"), (H + .7, "pusing"), (J, "sedih")]); bicara(g, [ENV("6b")], big=1.1); goyang(g, kuat=2.5, tempo=.25); pose(g, "L", [(0, "pinggang"), (H, "angkat"), (J - .3, "samping")]); pose(g, "R", [(0, "pinggang"), (n + .2, "tunjuk"), (H, "angkat"), (J - .3, "dada")]); tatap(g, [(0, "kanan"), (H, "depan")])
    ekspresi(p, [(0, "marah"), (H, "kaget"), (J, "sinis")]); goyang(p, kuat=2, tempo=.3); pose(p, "L", [(0, "tunjuk"), (H + .3, "pinggang")]); pose(p, "R", [(0, "pinggang")]); tatap(p, [(0, "kiri")])
    b = empty((.1, -1.5, 2.3)); [lempeng([((q*(1 if i % 2 else .55))*math.cos(i*math.pi/9), (q*(1 if i % 2 else .55))*math.sin(i*math.pi/9)) for i in range(18)], yy, yy + .04, c, b, line=.02) for q, yy, c in ((1.5, 0, "#ff5a2a"), (1.0, -.1, EMAS))]; muncul(b, H - .08, H + .55)
    [petir(None, (a, -1.3, zz), q, 1.3, H + .1, i, lo=n + .5) for i, (a, zz, q) in enumerate(((-.35, 2.0, 80), (.45, 2.3, 100)))]
    for i, (a, c, d) in enumerate(((-.45, 1.45, .22), (.5, 1.6, .18), (.62, .7, .2), (-.65, .55, .17))): e = empty((a, g.fy - .02, c), g.bd); ball((0, 0, 0), (d, .02, d*.8), "#3a2a2a", e, **RATA); muncul(e, H + .1)
    e = empty((-.45, -.1, 1.95), g.bd); tube([(.13*math.cos(i*.8), .13*math.sin(i*.8), i*.045) for i in range(26)], .03, "#dfe6ea", e, line=.012); muncul(e, H + .1); e = empty((.2, -.3, 2.4), g.bd); muncul(e, H + .3); steam(e, 0, 3, 2.2, D + 1)
    kam([(0, 13.5, -.4, 2.3), (n - .1, 13.4, -.3, 2.3), (n + .3, 15.6, 0, 2.45), (H - .05, 15, 0, 2.4)] + guncang(H, 0, 2.4, 15.4, .2, 10) + [(J - .15, 14.6, 0, 2.35), (J + .2, 10.6, -.85, 2.05), (D, 10.1, -.9, 2.05)])

@adegan(7)      # saklar pemindah raksasa
def tujuh():
    s, a, b, n, J, D = TD("7a", "saklar"), TD("7a", "pln"), TD("7a", "genset"), TD("7a", "nggak"), T0("7b"), DUR()
    ruang("#5b3fb0", "#e8c07a", lis="#3a2580", pola="garis"); cyl((0, .2, .05), 2.5, .2, "#ffe9b0", bevel=.03)
    B = empty((0, .9, 4.0)); box((0, 0, 0), (3.7, .3, 1.5), "#f4f6f8", B, bevel=.1); box((0, -.14, .47), (3.3, .06, .36), "#22222a", B, bevel=.04); text("SAKLAR PEMINDAH", (0, -.19, .47), .25, EMAS, B)
    L = []; K(B, "location", [(0, (0, .9, 4.0)), (J - .15, (0, .9, 4.0)), (J + .2, (0, .9, 7.5))])
    for x, t, c in ((-1.25, "PLN", BIRU), (1.25, "GENSET", JINGGA)): box((x, -.16, -.25), (1.0, .06, .62), "#c9d0d6", B, bevel=.04); g = empty((x, -.2, -.25), B); box((0, 0, 0), (1.0, .06, .62), c, g, bevel=.04); L.append(g); text(t, (x, -.27, -.25), .2, "#ffffff", B)
    saklar(L[0], [(0, 0), (a, 1), (b, 0)]); saklar(L[1], [(0, 0), (b, 1), (n + .1, 0)])
    cyl((0, -.2, -.42), .24, .16, "#6b7680", B, rot=(90, 0, 0)); h = empty((0, -.32, -.42), B); box((0, 0, .26), (.13, .1, .56), "#22222a", h, bevel=.03); ball((0, -.03, .56), (.15,)*3, "#ff3b30", h)
    ks = [(0, 0), (a - .1, 0), (a + .06, -62), (b - .1, -62), (b + .06, 62), (n, 62), (n + .14, 0), (n + .4, -30), (n + .6, 30), (n + .8, -20), (n + 1.0, 0)]; K(h, "rotation_euler", [(t, (0, v, 0)) for t, v in ks], deg=True)
    p = tiang((-1.55, -.2, .7), 8, .58); g = genset((1.5, -.3, .74), -8, .62); r = rumah((0, -.8, .78), 0, .72, [(0, 0), (a, 1), (b - .1, 0), (b + .06, 1), (n + .1, 0), (J, 1)])
    ekspresi(p, [(0, "biasa"), (a, "senang"), (b, "sedih"), (n, "marah")]); ekspresi(g, [(0, "biasa"), (a, "marah"), (b, "senang"), (n, "sedih")]); lompat(p, [a, a + .5], .25); lompat(g, [b, b + .5], .25); [goyang(q, kuat=4, tempo=.35) for q in (p, g, r)]
    pose(p, "LR", [(0, "samping"), (a, "angkat"), (b, "samping"), (n, "pinggang")]); pose(g, "LR", [(0, "samping"), (b, "angkat"), (n, "pinggang")]); tatap(p, [(0, "atas"), (a, "depan"), (b, "kanan")]); tatap(g, [(0, "atas"), (a, "kiri"), (b, "depan"), (n, "kiri")])
    ekspresi(r, [(0, "biasa"), (s, "kaget"), (a, "senang"), (n, "sedih"), (J, "senang")]); bicara(r, [ENV("7b")], big=1.3); pose(r, "LR", [(0, "samping"), (s, "kepala"), (a, "samping"), (n, "dada")]); tatap(r, [(0, "depan"), (s, "atas"), (a, "kiri"), (b, "kanan"), (n, "atas"), (J - .1, "depan")])
    [tanda("x", (q, .2, 4.0), n + .25, J - .2, .8) for q in (-1.25, 1.25)]
    kam([(0, 14.6, 0, 2.6), (s, 16.2, 0, 2.65), (J - .15, 15.8, 0, 2.65), (J + .2, 10.8, 0, 2.0), (D, 10.4, 0, 2.0)])

@adegan(8)      # teknisi, lalu Bang Genset tidur di luar
def delapan():
    k, g0, j, u, J, N, D = TD("8a", "teknisi"), TD("8a", "genset"), TD("8a", "jauh"), TD("8a", "racun"), T0("8b"), T1("8b"), DUR(); N += .05
    ruang("#bfe6c8", "#d9a878", lis="#5f8a6a", pola="ubin"); o = orang((-.85, -.3, 0), 6, baju="#2f7fe0", celana="#27407a", sandal="#22222a"); ball((0, .02, .72), (.6, .54, .4), EMAS, o.hd); box((0, -.42, .68), (.8, .4, .07), EMAS, o.hd, bevel=.03); o.hair.scale = (.001,)*3
    ekspresi(o, [(0, "senang")]); goyang(o, kuat=3, tempo=.35); pose(o, "L", [(0, "pinggang")]); pose(o, "R", [(0, "tunjuk"), (k + .5, "jempol")]); tatap(o, [(0, "kanan"), (k, "depan")])
    B = empty((1.05, 1.6, 2.6)); box((0, 0, 0), (1.35, .3, 1.7), "#f4f6f8", B, bevel=.07); box((0, -.17, .5), (1.05, .05, .3), BIRU, B, bevel=.03, line=.014); text("PLN", (0, -.21, .5), .19, "#ffffff", B); box((0, -.17, -.52), (1.05, .05, .3), JINGGA, B, bevel=.03, line=.014); text("GENSET", (0, -.21, -.52), .17, "#ffffff", B); cyl((0, -.2, 0), .17, .1, "#6b7680", B, rot=(90, 0, 0)); box((0, -.3, .16), (.1, .1, .4), "#ff3b30", B, bevel=.03)
    w = papan("BERSERTIFIKAT", (0, -1.4, .42), 2.4, .52, BIRU, "#ffffff", .26); muncul(w, k + .3); tanda("ok", (1.3, -.6, 1.35), k + .6, None, .9)
    X = 20; malam(X, langit="#152a52", tanah="#2f6a4a", siluet="#0f2144"); r = rumah((X + 1.75, 5, .78), -10, .8); ekspresi(r, [(0, "senang"), (J, "tidur")]); goyang(r, kuat=2)
    g = genset((X - .7, -.4, 1.02), 4, .9); ekspresi(g, [(0, "curiga"), (j, "sedih"), (u, "kaget"), (J, "sedih"), (N, "sinis")]); bicara(g, [ENV("8b")], big=1.3); goyang(g, kuat=2.5, tempo=.45); pose(g, "LR", [(0, "samping"), (u, "muka"), (J, "pinggang")]); tatap(g, [(0, "depan"), (j, "kanan"), (u, "atas"), (J, "depan")]); lompat(g, [g0 + .15], .3)
    [box((X - 1.75 + .35*i, -.4, .06), (.35, 1.5, .16), "#8ab6ff" if i % 2 else "#ffffff", bevel=.02) for i in range(7)]      # kasur lipat dan topi tidur
    c = empty((.05, -.1, 2.4), g.bd, (0, 14, 0)); muncul(c, J - .1); cyl((0, 0, .35), .5, .85, "#5a8af0", c, r2=.05, bevel=.02); cyl((0, 0, -.05), .56, .2, "#ffffff", c, bevel=.06); ball((0, 0, .82), (.15,)*3, "#ffffff", c)
    m = empty((X + 1.05, -1.0, .75)); muncul(m, j, u); box((0, 0, 0), (1.0, .06, .1), "#ffe14a", m, bevel=.01, flat=True, shadow=False); [cyl((q*.6, 0, 0), .17, .28, "#ffe14a", m, r2=.01, rot=(0, q*90, 0), bevel=0, flat=True, shadow=False) for q in (-1, 1)]; text("JAUH", (0, -.05, .28), .3, "#ffffff", m)
    w = papan("ASAPNYA BERACUN", (X, -1.6, .3), 2.9, .52, "#ff3b30", "#ffffff", .25); muncul(w, u, J - .1)
    w = empty((X, -1.9, .4)); box((0, .05, 0), (3.1, .08, .78), EMAS, w, bevel=.05); box((0, 0, 0), (2.94, .1, .62), MARUN, w, bevel=.05); text("BERSAMBUNG...", (0, -.08, 0), .32, "#fff4d8", w); muncul(w, N)
    kam([(0, 13.4, .05, 2.4), (g0 - .1, 12.6, .05, 2.4), (g0 - .06, 15.2, X, 2.5), (J - .1, 14.4, X, 2.45), (J + .2, 12.2, X - .4, 2.35), (N, 11.8, X - .4, 2.35)] + [(N + .04, 11.4, X - .15, 2.2), (N + .3, 11.2, X - .15, 2.2), (D, 11, X - .15, 2.2)])

jalan()
