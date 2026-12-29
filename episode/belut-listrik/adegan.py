import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
import bmesh
from studio import _gelap
EKS.update(senang=(-56, .09, 6), marah=(-30, -.02, -22), curiga=(-28, .02, -12), sinis=(-16, .03, -10), sedih=(-32, .04, 26), ngantuk=(-4, 0, 8))
ZAITUN, PERUT, KORAL = "#a5c23c", "#ffa552", "#ff6b4a"
RATA = dict(line=0, flat=True, shadow=False)

def lempeng(pts, y0, y1, warna, parent=None, **k):
    """Lempeng dari titik (x, z), tebal dari y0 (depan) ke y1."""
    me = bpy.data.meshes.new("p"); b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; Z = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
    b.faces.new(A); b.faces.new(Z[::-1]); [b.faces.new((A[i], Z[i], Z[(i+1) % n], A[(i+1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); o = bpy.data.objects.new("p", me); S.collection.objects.link(o); return finish(o, warna, parent, smooth=False, **k)
def lingkar(r, tebal, warna, parent=None, loc=(0, 0, 0), **k):
    e = empty(loc, parent); tube([(r*math.cos(i*math.pi/18), 0, r*math.sin(i*math.pi/18)) for i in range(37)], tebal, warna, e, **k); return e
def saklar(o, ks): K(o, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in ks], interp="CONSTANT")
def gelembung(X=0, n=14, y=1.5):
    random.seed(11)
    for i in range(n):
        x, r, v, z0 = X + random.uniform(-2.8, 2.8), random.uniform(.05, .13), random.uniform(.7, 1.3), random.uniform(-.5, 7); yy = y + .3*(i % 3); o = ball((0, 0, 0), (r,)*3, "#d4f4ff", line=.014, flat=True, shadow=False); P = []
        for j in range(int(DUR()/.2) + 2): P.append((j*.2, (x + .1*math.sin(j*.7 + i), yy, -.5 + (z0 + .5 + v*j*.2) % 8)))
        K(o, "location", P, interp="CONSTANT" if DUR() > 60 else "LINEAR"); K(o, "scale", [(0, (1,)*3)] + [(t, (.001,)*3) for (t, p), (_, q) in zip(P[:-1], P[1:]) if q[2] < p[2]] + [(t + .2, (1,)*3) for (t, p), (_, q) in zip(P[:-1], P[1:]) if q[2] < p[2]], interp="CONSTANT")
POSE["capit"] = ((.34, -.15, -.12), (.42, -.4, .42))
def bawah_air(X=0, w=("#1577a8", "#1c8abf", "#2a9fd2"), pasir="#ecd39a"):
    """Dasar air: tiga lapis biru, berkas cahaya, pasir, rumput laut, karang, gelembung."""
    box((X, 7, 5), (30, .1, 30), w[0], bevel=0, **RATA)
    for i, z in enumerate((3.0, 5.6)): lempeng([(X - 9 + k*.5, z + .22*math.sin(k*.9 + i*2)) for k in range(37)] + [(X + 9, 16), (X - 9, 16)], 6.8 - i*.2, 6.9 - i*.2, w[i + 1], **RATA)
    for i, x in enumerate((-2.6, -.4, 1.9)): lempeng([(X + x, 14), (X + x + .8, 14), (X + x + .1, 1), (X + x - 1.1, 1)], 6.3, 6.35, _gelap(w[2], 1.07 if i != 1 else 1.04), **RATA)
    box((X, -1, -.3), (30, 14, .6), pasir, bevel=0); [ball((X + x, 3.2, -.1), (s*1.6, .7, s), _gelap(pasir, .93)) for x, s in ((-2.7, .7), (.3, .4), (2.8, .8))]
    for i, (x, h, c) in enumerate(((-2.55, 2.3, "#2fae6b"), (-2.15, 1.5, "#58c96b"), (2.35, 2.0, "#2fae6b"), (2.7, 2.7, "#58c96b"))):
        e = empty((X + x, 2.4, 0)); tube([(.14*math.sin(k*1.5 + i), 0, k*h/6) for k in range(7)], .1, c, e); K(e, "rotation_euler", [(t*.9, (0, 7 if (t + i) % 2 else -7, 0)) for t in range(int(DUR()/.9) + 2)], deg=True)
    for x, s in ((-1.6, .3), (1.55, .36)): [tube([(X + x, 2.6, 0), (X + x + a*s, 2.6, s*1.2), (X + x + a*s*1.5, 2.6, s*2.2)], .09, "#ff7f9f") for a in (-1, 0, 1)]
    gelembung(X)

def belo(loc, yaw=0, s=1.0, arah=1, dasi=True, ekor=True):
    """Belo: belut zaitun berperut jingga, berdasi, ekor meliuk ke sisi `arah`. Dasar ekor .86*s di bawah root."""
    r = benda(loc, yaw, "bulat", 1.45, 2.5, ZAITUN, lengan=ZAITUN, tangan=PERUT, kelopak="#8ea831", alis_="#3b4712", pipi="#ff9a7a", berkaki=False, muka=.72); b = r.bd
    ball((0, -.09, .72), (.5, .43, .74), PERUT, b, line=0)
    for k in range(5): ball((0, .1 + k*.09, 2.5 - k*.13), (.07, .2, .2), "#6f8a22", b, line=.018)
    if dasi: lempeng([(-.13, 1.02), (.13, 1.02), (.08, .88), (.19, .38), (0, .18), (-.19, .38), (-.08, .88)], -.62, -.55, "#e2384d", b, line=.02); [lempeng([(0, 1.0), (q*.34, 1.14), (q*.3, .92)], -.6, -.5, "#ffffff", b, line=.018) for q in (-1, 1)]
    r.root.scale = (s,)*3; bpy.context.view_layer.update()
    if ekor:
        T = [(0, .12, .55), (-.12*arah, .2, -.1), (.45*arah, .26, -.5), (1.05*arah, .3, -.42), (1.5*arah, .3, .12)]; E = [empty(p, r.root) for p in T]; bpy.context.view_layer.update()
        o = tube([e.matrix_world.translation for e in E], .4*s, ZAITUN, hooks=E); [setattr(p, "radius", q) for p, q in zip(o.data.splines[0].bezier_points, (1.35, 1.1, .85, .55, .16))]
        for i in (3, 4): x, y, z = T[i]; K(E[i], "location", [(t*.35, (x, y, z + (.14 if t % 2 else -.08)*(i - 2))) for t in range(int(DUR()/.35) + 2)])
        r.free = [o]
    r.s = s; return r
def kepi(loc, yaw=0, s=1.0, kaki=True):
    """Bu Kepi: kepiting koral, kacamata, kalung mutiara, capit."""
    r = benda(loc, yaw, "bulat", 1.8, 1.4, KORAL, lengan=KORAL, tangan=KORAL, kelopak="#e2573a", alis_="#7a2416", pipi="#ffb09a", berkaki=False, muka=.62, bulu=True); b = r.bd
    for q in (-1, 1):
        lingkar(.32, .035, "#2b2546", b, (q*.348, -.68, r.fz), line=.01); h = r.hL if q < 0 else r.hR; ball((0, 0, .14), (.23, .17, .2), KORAL, h); [tube([(a*.12, 0, .24), (a*.24, 0, .42), (a*.05, 0, .6)], .085, KORAL, h) for a in (-1, 1)]
        if kaki: [tube([(q*.6, .1, .3), (q*(1.0 + k*.12), .1, .12 - k*.1), (q*(1.0 + k*.16), .1, -.32)], .075, _gelap(KORAL), r.root) for k in range(3)]
    r.root.scale = (s,)*3; return r
def meja_hrd(x, y=-.7):
    e = empty((x, y, 0)); box((0, 0, .42), (1.75, .7, .84), "#9a6a4a", e, bevel=.08); box((0, 0, .9), (2.0, .9, .13), "#c98f62", e, bevel=.05); papan("HRD", (0, -.42, .45), .95, .42, "#fff8e2", ukuran=.27, parent=e); return e
def lampu(loc, s, t_nyala=None, lama=.16, sadar=False):
    """Lampu yang tidur; menyala sekejap di t_nyala."""
    r = benda(loc, 0, "bohlam", 1.5, 1.9, "#fff1b0", kelopak="#ead68c", berkaki=False, pipi="#ffc27a"); [cyl((0, .02, .1 + k*.13), .43 - .02*k, .07, "#6d7884", r.bd) for k in range(4)]; r.root.scale = (s,)*3; [K(o, "scale", [(0, (.001,)*3)]) for o in (r.eL, r.hL, r.eR, r.hR)]
    for o in list(bpy.data.objects):
        if o.type == "CURVE" and o.modifiers and any(m.type == "HOOK" and m.object in (r.eL, r.eR) for m in o.modifiers): o.hide_render = True
    if t_nyala is not None:
        g = empty((0, 0, 0), r.root); ball((0, .75, r.fz), (1.5, .05, 1.5), "#fff6b0", g, **RATA); ball((0, .7, r.fz), (1.05, .05, 1.05), "#ffe14a", g, **RATA); saklar(g, [(0, 0), (t_nyala, 1), (t_nyala + lama, 0)])
    return r
def ikan(loc, warna="#ffd23f", s=1.0, tulang=False, a=-1):
    root = empty(loc); b = empty((0, 0, 0), root); w = "#1a1d4f" if tulang else warna; ball((0, 0, 0), (.6, .36, .46), w, b, flat=tulang); ball((a*.72, .1, .16), (.24, .08, .2), w, b, rot=(0, -35*a, 0), flat=tulang); ball((a*.72, .1, -.16), (.24, .08, .2), w, b, rot=(0, 35*a, 0), flat=tulang)
    if tulang:
        box((a*.12, -.5, 0), (.85, .04, .06), "#f4fbff", b, bevel=0, **RATA); [box((a*(.1 + k*.17), -.5, 0), (.05, .04, .42 - k*.08), "#f4fbff", b, bevel=0, **RATA) for k in range(4)]; ball((-.3*a, -.5, .04), (.2, .04, .2), "#f4fbff", b, **RATA); ball((-.33*a, -.55, .06), (.07, .03, .08), w, b, **RATA); looks = lids = brows = []; mo = None
    else: looks, lids, brows = eyes(b, (min(-.34*a, .02*a), max(-.34*a, .02*a)), -.33, .08, .16, _gelap(warna, .9), bw=.22); mo = ball((-.18*a, -.38, -.17), (.1, .05, .07), "#5a1620", b, line=.014)
    root.scale = (s,)*3; return Rig(root=root, bd=b, looks=looks, lids=lids, brows=brows, mo=mo, ms=None, half=-38, wide=-68, mw=(1, .5), free=[])
def percik(x, z, t0, t1, n=4, r=1.0, s=.9): [petir(None, (x + r*math.cos(a), -1.3, z + r*math.sin(a)), i*53 % 90 - 45, s, t1, i, lo=t0) for i, a in enumerate(math.radians(20 + k*320/max(1, n - 1)) for k in range(n))]

@adegan(1)      # pelamar kerja masuk kantor bawah air
def satu():
    k, l, J = TD("1a", "kerja"), TD("1a", "listrik"), T0("1b"); D = DUR(); bawah_air(); b = belo((.95, 0, .85), -4, .95); q = kepi((-1.15, .3, .98), 6, .82, kaki=False); meja_hrd(-1.15)
    m = empty((-.02, -.32, .1), b.hL); box((0, 0, 0), (.62, .08, .8), "#fff8e2", m, bevel=.03); text("CV", (0, -.06, .14), .26, "#22222a", m); [box((0, -.05, -.08 - i*.1), (.42, .02, .03), "#8a93a0", m, bevel=0, line=0) for i in range(3)]
    ekspresi(b, [(0, "senang"), (k, "sinis"), (J, "senang")]); bicara(b, [ENV("1b")], big=1.3); goyang(b, kuat=3, tempo=.4); pose(b, "L", [(0, "pegang"), (J - .1, "pegang")]); pose(b, "R", [(0, "angkat"), (.9, "pinggang"), (J - .1, "jempol")]); tatap(b, [(0, "depan"), (k + .2, "kiri"), (J, "kiri"), (J + .8, "depan")]); masuk(b, 0, .7, .4)
    ekspresi(q, [(0, "ngantuk"), (J, "sinis")]); goyang(q, kuat=1.5, tempo=.9); pose(q, "LR", [(0, "samping")]); tatap(q, [(0, "kanan"), (J + .5, "depan")])
    p = papan("LOWONGAN KERJA\nPEMBANGKIT LISTRIK", (0, 1.4, 3.92), 3.1, .92, "#ffe14a", ukuran=.25); muncul(p, k); percik(.95, 2.1, l, l + .6, 5, 1.05)
    kam([(0, 9.6, .85, 2.5), (k - .25, 9.2, .85, 2.5), (k + .1, 15.6, 0, 2.55), (J, 15, 0, 2.55), (D, 14.2, 0, 2.5)])

@adegan(2)      # panggung tinggi badan tegangan: 220 V lawan 860 V
def dua():
    r, d, v, J, e, s = TD("2a", "rekor"), TD("2a", "delapan"), TD("2a", "volt"), T0("2b"), TD("2b", "empat"), TD("2b", "stop"); D = DUR(); bawah_air(w=("#126a78", "#188795", "#25a3ab")); X = 1.15
    t = empty((X, .2, 0)); box((0, 0, .5), (1.15, .9, 1), "#ffd23f", t, bevel=0); A = [(0, .3), (d - .1, .3), (v, 2.02), (v + .1, 2.0), (D, 2.0)]; K(t, "scale", [(a, (1, 1, z)) for a, z in A])
    b = belo((X, .1, .8), -4, .58); K(b.root, "location", [(a, (X, .1, z + .46)) for a, z in A]); ekspresi(b, [(0, "senang"), (d, "kaget"), (v + .3, "senang")]); goyang(b, kuat=3, tempo=.35); pose(b, "LR", [(0, "pinggang"), (d, "angkat")]); tatap(b, [(0, "depan"), (d, "bawah"), (v + .3, "depan"), (J + .3, "kiri"), (e, "depan")]); percik(X, 3.0, v, v + .8, 5, .85, .7)
    muncul(papan("REKOR", (X, -.6, 1.3), 1.1, .42, "#e2384d", "#ffffff", .25), v + .15); y = empty((X, -.6, .72)); box((0, 0, 0), (1.25, .1, .56), "#22222a", y, bevel=.05); angka((0, -.07, 0), [(0, "0 V"), (d, "130 V"), (d + (v - d)*.25, "390 V"), (d + (v - d)*.5, "610 V"), (d + (v - d)*.75, "790 V"), (v, "860 V")], .32, "#ffe14a", y); muncul(y, r - .1)
    box((-.28, .2, .235), (1.0, .9, .47), "#dfe6ea", bevel=.03); c = stopkontak((-.28, -.05, .92), .95); muncul(papan("220 V", (-.28, -.6, .24), .95, .38, "#4aa8e8", "#ffffff", .24), s - .1); K(c, "rotation_euler", [(i*.5, (0, 5 if i % 2 else -5, 0)) for i in range(int(D/.5) + 2)], deg=True)
    q = kepi((-1.55, -.5, .4), 8, .62); masuk(q, max(.1, J - .4), -2.4, .4); ekspresi(q, [(0, "sinis"), (v, "kaget"), (J, "sinis"), (s, "curiga")]); bicara(q, [ENV("2b")], big=1.2); goyang(q, kuat=2, tempo=.6); pose(q, "R", [(0, "samping"), (s - .2, "capit")]); pose(q, "L", [(0, "samping"), (e, "angkat")]); tatap(q, [(0, "kanan"), (v, (-14, 24)), (J - .1, "depan"), (s, "kanan"), (s + .8, "depan")])
    kam([(0, 10.5, .95, 1.75), (d - .1, 10.5, .95, 1.8), (v, 12.5, .7, 2.3), (J - .2, 12.8, .6, 2.3), (J + .2, 15.3, -.1, 2.15), (D, 14.6, -.15, 2.1)])

def sel(p, warna, i):
    """Satu sel: keping baterai kecil berwajah."""
    e = empty(p); b = empty((0, 0, 0), e); box((0, 0, .3), (.52, .4, .6), warna, b, bevel=.1); box((.29, 0, .3), (.09, .22, .24), "#dfe6ea", b, bevel=.02, line=.016); g = empty((0, 0, 0), b); box((0, -.02, .3), (.53, .41, .61), "#ffe11a", g, bevel=.1, line=0, flat=True, shadow=False)
    for x in (-.12, .12): ball((x, -.23, .38), (.075, .04, .085), "#ffffff", b, line=.012); ball((x, -.27, .38), (.036, .02, .045), "#17151c", b, **RATA)
    ball((0, -.23, .19), (.07, .03, .045), "#5a1620", b, line=0); return e, b, g
@adegan(3)      # di dalam badan belut: barisan sel seperti baterai
def tiga():
    r, a, n, j = TD("3a", "ribuan"), TD("3a", "baterai"), TD("3a", "bareng"), TD("3a", "jumlah"); D = DUR(); X = 20
    bawah_air(X, w=("#1577a8", "#1c8abf", "#2a9fd2")); b = belo((X, 0, .9), -3, 1.0); ekspresi(b, [(0, "sinis"), (.4, "senang")]); goyang(b, kuat=3, tempo=.35); pose(b, "R", [(0, "samping")]); pose(b, "L", [(0, "dada")]); tatap(b, [(0, "depan"), (.5, "bawah")])
    box((0, 3, 4), (30, .1, 24), "#7d2f45", bevel=0, **RATA)      # dinding dalam badan
    for z, h in ((4.55, .5), (-.75, .7)): lempeng([(-6 + k*.4, z - h*.3 + .14*math.sin(k*1.1)) for k in range(31)] + ([(6, z + 9), (-6, z + 9)] if z > 0 else [(6, z - 6), (-6, z - 6)]), .8, 1.4, "#a5c23c", line=.03)
    for i in range(6): lingkar(1.9 + i*.75, .05, "#93405a", loc=(0, 2.8, 2.1), **RATA)
    C = ("#ff8f6a", "#ffb35a", "#ff7a8f")
    for q in range(3):
        z = .02 + q*1.12; tube([(-6, .1, z - .08), (6, .1, z - .08)], .05, "#5a1f33", line=.012)
        for i in range(9):
            x0 = (i - 4)*.78 + (q % 2)*.2 - .1; e, bb, g = sel((0, 0, 0), C[q], i); ar = 1 if q % 2 else -1; t1 = r + .7 + q*.12; langkah = [(0, (x0 + ar*4.6, 0, z))] + [(.3 + k*(t1 - .3)/8, (x0 + ar*4.6*(1 - (k + 1)/9), 0, z + (.09 if k % 2 == 0 else 0))) for k in range(9)]; K(e, "location", langkah)
            K(bb, "location", [(0, (0, 0, 0)), (n - .05, (0, 0, 0)), (n + .1, (0, 0, .2)), (n + .24, (0, 0, 0))] + [(j - .05, (0, 0, 0)), (j + .1, (0, 0, .2)), (j + .24, (0, 0, 0))]); K(bb, "rotation_euler", [(t1 + .1 + k*.4, (0, 5 if (k + i) % 2 else -5, 0)) for k in range(int((D - t1)/.4) + 1)], deg=True)
            saklar(g, [(0, 0)] + [(n + k*.16, k % 2 == 0) for k in range(5)] + [(j, 1), (j + .3, 0), (j + .45, 1), (j + .7, 0)])
    for i in range(5): petir(None, ((i - 2)*.85, -1, .85 + (i % 3)*1.1), 90 + i*20, .9, D, i, lo=n)
    y = empty((0, -1.4, -.32)); box((0, 0, 0), (2.1, .12, .68), "#22222a", y, bevel=.06); angka((0, -.09, 0), [(0, "+ + +"), (j - .5, "90 V"), (j - .1, "340 V"), (j + .25, "620 V"), (j + .55, "860 V")], .42, "#ffe14a", y); muncul(y, n + .1)
    c = min(r - .1, 1.0); kam([(0, 12.5, X, 2.45), (c - .04, 7.0, X, 1.75), (c, 11.5, 0, 1.75), (a, 13.6, 0, 1.85), (n, 14.6, 0, 1.85), (j, 14, 0, 1.8), (D, 13.4, 0, 1.75)])

@adegan(4)      # tes kerja: lampu menyala sekejap
def empat():
    l, J, s = TD("4a", "lampu"), T0("4b"), TD("4b", "siap"); H = T1("4b") + .1; D = DUR(); bawah_air(w=("#174f8a", "#1f63a5", "#2b78bd"))
    ball((-.08, .3, .25), (.62, .5, .5), "#8a93a0"); L = lampu((-.08, 0, .66), .62, H); ekspresi(L, [(0, "tidur"), (H, "panik"), (H + .22, "tidur")], kedip=False)
    q = kepi((-1.42, .1, .55), 8, .66); ekspresi(q, [(0, "ngantuk"), (l, "sinis"), (H, "panik"), (H + .5, "sinis")]); bicara(q, [ENV("4a")], big=1.2); goyang(q, kuat=2, tempo=.6); pose(q, "R", [(0, "samping"), (l - .2, "capit"), (J, "samping"), (H - .1, "muka"), (H + .5, "samping")]); pose(q, "L", [(0, "samping"), (H - .1, "angkat"), (H + .5, "samping")]); tatap(q, [(0, "depan"), (l, "kanan"), (l + .7, "depan"), (J, "kanan"), (H + .55, "depan")])
    b = belo((1.3, 0, .75), -8, .82); ekspresi(b, [(0, "curiga"), (J, "senang"), (s, "marah"), (H, "panik"), (H + .45, "senang")]); bicara(b, [ENV("4b")], big=1.3); goyang(b, kuat=3, tempo=.35); pose(b, "L", [(0, "dada"), (J - .1, "jempol"), (s, "depan")]); pose(b, "R", [(0, "pinggang"), (s, "angkat"), (H + .4, "pinggang")]); tatap(b, [(0, "kiri"), (J, "depan"), (s + .1, "kiri"), (H + .45, "depan")])
    percik(1.3, 1.9, s + .2, H, 4, 1.0, .7); [petir(None, (.75 - i*.28, -1.2, 1.7 + .12*(i % 2)), 90, 1.1, H + .25, i, lo=H) for i in range(3)]
    kam([(0, 15.2, 0, 2.2), (J, 14.6, 0, 2.2), (H - .05, 14.4, .05, 2.15)] + guncang(H, 0, 2.15, 15, .16, 9) + [(D, 14.6, 0, 2.1)])

@adegan(5)      # lampu balik tidur, mata raksasa, lampu mendengkur
def lima():
    m, s, d, k, l, J = TD("5a", "mati"), TD("5a", "sekali"), TD("5a", "dua"), TD("5a", "kedip"), TD("5a", "lama"), T0("5b"); D = DUR(); X = 20
    bawah_air(X, w=("#174f8a", "#1f63a5", "#2b78bd")); ball((X + .65, .3, .25), (.85, .5, .6), "#8a93a0"); L = lampu((X + .65, 0, .78), .95, .02, m - .15); ekspresi(L, [(0, "kaget"), (m, "ngantuk"), (m + .5, "tidur")], kedip=False); K(L.bd, "rotation_euler", [(i*.7, (0, 5 if i % 2 else -5, 0)) for i in range(int(D/.7) + 2)], deg=True)
    q = kepi((X - 1.05, -.1, .6), 8, .85); ekspresi(q, [(0, "kaget"), (m + .2, "sinis"), (J - .2, "ngantuk"), (J + .9, "sinis")]); bicara(q, [ENV("5b")], big=1.2); goyang(q, kuat=2, tempo=.6); pose(q, "R", [(0, "angkat"), (m, "samping"), (J, "capit")]); pose(q, "L", [(0, "samping")]); tatap(q, [(0, "kanan"), (m + .3, "depan"), (J - .1, "kanan"), (J + .8, "depan")])
    for i in range(3): z = empty((X - .1 - i*.24, -.6, 2.45 + i*.3)); text("Z", (0, 0, 0), .32 + i*.08, "#ffffff", z); text("Z", (.02, .04, -.02), .38 + i*.08, "#15131a", z); K(z, "scale", [(0, (.001,)*3), (J - .3, (.001,)*3)] + [(J - .2 + a*.35, (1.1 if (a + i) % 3 else .3,)*3) for a in range(int((D - J)/.35) + 2)])
    # mata raksasa (kulit memenuhi layar)
    box((0, 3, 3), (24, .1, 24), "#c98a5b", bevel=0, **RATA); Z = 2.6; ball((0, 1.35, Z), (1.75, .5, 1.45), "#b87a4d", line=.03); lo, li, br = eyes(empty((0, 0, 0)), (0,), .9, Z, 1.2, "#b87a4d", brow="#1d1a22", bw=2.0); R = Rig(looks=lo, lids=li, brows=br, half=-52, wide=-68)
    br[0].scale = (1, 2, 3)
    mata(R, [(0, "h"), (d, "w"), (k + .1, "w"), (k + .55, 78), (l - .1, 78), (l + .35, "h")]); alis(R, [(0, 0, 0), (d, .1, 8), (k + .5, -.12, 0), (l + .3, .05, 0)]); lihat(R, [(0, 0, 0), (s + .2, 0, 0), (d - .1, 14, -14), (d + .5, 14, -14), (d + .7, 0, 0)])
    # dua batang waktu, skala sama (2 lawan 100 milidetik)
    box((0, -.9, .62), (3.0, .06, .3), "#7a4a2e", bevel=.02); box((-1.47, -.96, .62), (.06, .06, .3), "#ffe11a", bevel=0, line=0, flat=True); f = empty((-1.5, -.96, -.28)); box((1.5, .04, 0), (3.0, .06, .3), "#7a4a2e", f, bevel=.02); g = empty((0, -.03, 0), f); box((.5, 0, 0), (1, .06, .3), "#7df9ff", g, bevel=0, line=0, flat=True); K(g, "scale", [(0, (.001, 1, 1)), (k, (.001, 1, 1)), (l + .2, (3.0, 1, 1))], interp="LINEAR")
    muncul(papan("SETRUM: 2 ms", (-.4, -1.0, 1.02), 2.2, .42, "#ffe11a", ukuran=.24), d - .1); muncul(papan("KEDIP: 100 ms LEBIH", (-.1, -1.0, .13), 2.8, .42, "#7df9ff", ukuran=.22), k); panah((-1.47, -1.1, 1.5), 90, d + .1, k, "#e2384d", .8)
    kam([(0, 11.6, X, 2.05), (s - .16, 11, X, 2.05), (s - .12, 11.8, 0, 2.35), (d - .2, 14, 0, 1.95), (l, 14, 0, 1.9), (J - .24, 13.8, 0, 1.9), (J - .2, 12.4, X - .1, 2.05), (D, 11.6, X - .1, 2.05)])

@adegan(6)      # tabung volt/energi, lalu kincir siang malam
def enam():
    v, e, p, u, J = TD("6a", "volt"), TD("6a", "energi"), TD("6a", "padahal"), TD("6a", "terus"), T0("6b"); D = DUR(); X = 20; bawah_air(X, w=("#4b3f9a", "#5a4db3", "#6d60c9"))
    b = belo((X, .3, .85), 0, .7); ekspresi(b, [(0, "senang"), (e, "kaget"), (e + .7, "sedih")]); goyang(b, kuat=3, tempo=.35); pose(b, "L", [(0, "angkat"), (e, "samping")]); pose(b, "R", [(0, "pinggang"), (e, "muka")]); tatap(b, [(0, "kiri"), (e - .1, "kanan"), (e + .9, "depan")])
    for x, h, c, n, t in ((-1.42, 2.1, "#ffe11a", "VOLT", v), (1.42, .16, "#ff5a4a", "ENERGI", e)):
        box((X + x, -.2, 1.85), (.72, .3, 2.4), "#22222a", bevel=.1); g = empty((X + x, -.42, .75)); box((0, 0, .5), (.5, .06, 1), c, g, bevel=0, line=0, flat=True); K(g, "scale", [(0, (1, 1, .02)), (max(.02, t), (1, 1, .02)), (t + .45, (1, 1, h*1.05)), (t + .6, (1, 1, h))]); papan(n, (X + x, -.5, .4), 1.2, .42, "#fff8e2", ukuran=.23)
    # kincir
    box((0, 7, 5), (30, .1, 30), "#2a9fd2", bevel=0, **RATA); mm = empty((0, 0, 0)); box((0, 6.6, 5), (30, .1, 30), "#141c4a", mm, bevel=0, **RATA); random.seed(2); [ball((random.uniform(-3, 3), 6.4, random.uniform(.5, 7)), (.05,)*3, "#ffffff", mm, **RATA) for _ in range(30)]; box((0, -1, -.3), (30, 14, .6), "#ecd39a", bevel=0)
    su, bu = empty((1.55, 5.8, 4.5)), empty((-1.6, 5.8, 4.5)); ball((0, 0, 0), (.55, .06, .55), "#ffe14a", su, line=.03, flat=True, shadow=False); [box((.82*math.cos(a), 0, .82*math.sin(a)), (.26, .05, .09), "#ffe14a", su, rot=(0, -math.degrees(a), 0), bevel=0, line=.014, flat=True, shadow=False) for a in (i*math.pi/4 for i in range(8))]; ball((0, 0, 0), (.55, .06, .55), "#fff2b8", bu, **RATA); ball((.24, -.1, .12), (.46, .06, .46), "#141c4a", bu, **RATA)
    N = [(p - .1 + i*.62, i % 2) for i in range(int((J - p)/.62) + 1)]; saklar(mm, [(0, 0)] + N + [(J - .1, 0)]); saklar(bu, [(0, 0)] + N + [(J - .1, 0)]); saklar(su, [(0, 1)] + [(t, 1 - w) for t, w in N] + [(J - .1, 1)])
    w = lingkar(1.62, .11, "#c98b4e", loc=(0, .5, 1.95)); lingkar(1.4, .05, "#a8703a", w); [tube([(0, .25, 0), (1.62*math.cos(a), .25, 1.62*math.sin(a))], .05, "#a8703a", w) for a in (i*math.pi/4 for i in range(8))]; [box((1.62*math.cos(a), -.1, 1.62*math.sin(a)), (.16, 1.0, .1), "#e0a868", w, rot=(0, -math.degrees(a), 0), bevel=.02) for a in (i*math.pi/8 for i in range(16))]; K(w, "rotation_euler", [(0, (0, 0, 0)), (p - .2, (0, 0, 0)), (u, (0, 520, 0)), (J - .2, (0, 760, 0)), (J + .8, (0, 800, 0)), (D, (0, 790, 0))], deg=True)
    for q in (-1, 1): tube([(0, 1.2, 1.95), (q*1.3, 1.2, 0)], .1, "#7a4a2e")
    c = belo((0, -.1, 1.3), 0, .68, ekor=True); ekspresi(c, [(0, "senang"), (p, "marah"), (u, "panik"), (J - .2, "pusing"), (J + .8, "sedih")]); bicara(c, [ENV("6b")], big=1.3); G = [(p + i*.16, (0, 11 if i % 2 else -11, 0)) for i in range(int((J - .3 - p)/.16))]; K(c.bd, "rotation_euler", [(0, (0, 0, 0))] + G + [(J - .1, (0, 0, 0)), (J + .25, (0, 34, 0)), (J + 1.0, (0, 28, 0)), (D - .4, (0, 32, 0)), (D, (0, 50, 0))], deg=True)
    pose(c, "L", [(p - .3 + i*.32, "angkat" if i % 2 else "depan") for i in range(max(2, int((J - p)/.32)))] + [(J, "muka")], .14); pose(c, "R", [(p - .3 + i*.32, "depan" if i % 2 else "angkat") for i in range(max(2, int((J - p)/.32)))] + [(J, "samping")], .14); tatap(c, [(0, "depan"), (J - .1, "atas"), (J + .5, "depan")])
    kam([(0, 15.2, X, 2.3), (e, 14.6, X, 2.3), (p - .16, 14.4, X, 2.3), (p - .12, 15.4, 0, 2.5), (J - .2, 14.4, 0, 2.45), (J + .2, 11, .1, 2.25), (D, 10.2, .1, 2.2)])

def rumah(X, d="#ffdca8"):
    box((X, 2.6, 4), (12, .1, 14), d, bevel=0, line=0); box((X, -3, -.06), (12, 11.2, .12), "#c98f62", bevel=0); box((X, 2.48, .14), (12, .1, .28), "#a8703a", bevel=.03); [box((X + i*1.2, 2.54, 4), (.5, .02, 8), _gelap(d, .95), bevel=0, line=0) for i in range(-5, 6)]
def ombak(X, ks, y=-1.7, tebal=4.0):
    """Air banjir naik; ks = [(detik, tinggi)]"""
    e = empty((X, 0, 0)); g = empty((0, 0, 0), e)
    lempeng([(-6 + k*.2, .07*math.sin(k*.8)) for k in range(61)] + [(6, -7), (-6, -7)], y, y + .1, "#3aa6e0", g, line=.03, flat=True, shadow=False); h = empty((0, 0, 0), e); lempeng([(-6 + k*.2, .1 + .07*math.sin(k*.8 + 2)) for k in range(61)] + [(6, -7), (-6, -7)], y + tebal, y + tebal + .05, "#6cc4ee", h, line=.02, flat=True, shadow=False)
    K(e, "location", [(t, (X, 0, z)) for t, z in ks]); [K(o, "location", [(i*.6, (.25*q if i % 2 else -.25*q, 0, 0)) for i in range(int(DUR()/.6) + 2)]) for o, q in ((g, 1), (h, -1))]; return e
@adegan(7)      # rumah: MCB dimatikan selagi kering, stopkontak terendam, telepon
def tujuh():
    l, bj, m, kr, R, j, p = TD("7a", "listrik"), TD("7a", "banjir"), TD("7a", "mati"), TD("7a", "kering"), T0("7b"), TD("7b", "jangan"), TD("7b", "pln"); D = DUR(); F = m + .35
    rumah(0); k = empty((.95, 2.3, 3.05)); box((0, 0, 0), (1.3, .3, 1.5), "#f4f0e6", k, bevel=.08); text("MCB", (0, -.18, .53), .26, "#22222a", k); box((0, -.17, -.1), (.5, .06, .8), "#3a4350", k, bevel=.04); tu = empty((0, -.2, -.1), k); box((0, -.12, .17), (.26, .24, .34), "#ff5a3a", tu, bevel=.05); K(tu, "rotation_euler", [(0, (0, 0, 0)), (F - .06, (0, 0, 0)), (F + .04, (0, 180, 0))], deg=True)
    for w, c, a in (("ON", "#33c95a", [(0, 1), (F, 0)]), ("OFF", "#e23b32", [(0, 0), (F, 1)])): y = papan(w, (.95, 1.9, 2.02), .85, .4, c, "#ffffff", .26); saklar(y, a)
    bohlam((-.9, .8, 3.7), [(0, 1), (F, 0)], .8); o = orang((-.35, .6, 0), 14, baju="#e2584a", celana="#3a4a6a"); ekspresi(o, [(0, "biasa"), (l, "curiga"), (bj, "kaget"), (m, "biasa"), (F + .2, "senang")]); goyang(o, kuat=1.5); tatap(o, [(0, "depan"), (l, "atas"), (bj, "kiri"), (m - .1, "kanan"), (F + .4, "depan")]); pose(o, "L", [(0, "samping"), (F + .4, "jempol")])
    A = [(0, (.9, -.3, 1.3)), (m - .15, (.9, -.3, 1.3)), (F - .15, (1.12, 1.1, 3.1)), (F + .02, (1.12, 1.1, 2.75)), (F + .5, (.95, -.3, 1.4))]; K(o.hR, "location", A); K(o.eR, "location", [(t, ((x + .5)/2 + .12, y*.4 - .1, (z + 1.9)/2 - .1)) for t, (x, y, z) in A])
    ombak(0, [(0, -1.6), (bj, -1.6), (bj + .9, -.85), (D, -.75)], y=-3.2, tebal=.5)
    X = 20; rumah(X, "#cfe3d8"); s = stopkontak((X, 2.3, 1.95), 1.5); G = [(0, .3), (R - .1, .5), (j - .1, 1.75), (D, 1.95)]; ombak(X, G, y=-4.6, tebal=2.6); e = empty((X - 1.35, -.6, 0)); ball((0, 0, .1), (.42, .3, .27), "#ffd23f", e); ball((-.25, 0, .5), (.24, .22, .23), "#ffd23f", e); cyl((-.52, 0, .47), .08, .16, "#ff7a2a", e, rot=(0, -90, 0), r2=.03); ball((-.33, -.2, .56), (.045, .02, .055), "#17151c", e, **RATA); K(e, "location", [(t, (X - .95, -2.6, z + .12)) for t, z in G]); K(e, "rotation_euler", [(i*.45, (0, 9 if i % 2 else -9, 0)) for i in range(int(D/.45) + 2)], deg=True)
    percik(X, 2.1, R + .3, p, 5, 1.0, .9); tanda("x", (X + .26, -5, 2.2), j, None, 1.15); muncul(papan("JANGAN DISENTUH", (X + .27, -5, 1.2), 2.05, .44, "#e23b32", "#ffffff", .2), j + .1)
    Y = 40; box((Y, 9, 6), (30, .1, 40), "#8a9fc0", bevel=0, **RATA); box((Y, -1, -.3), (30, 18, .6), "#7cc46a", bevel=0); [box((Y + x, 6, h/2), (1.5, .5, h), c, bevel=.02) for x, h, c in ((-2.4, 2.2, "#e8d9c0"), (-.6, 2.8, "#d8b4a0"), (1.2, 2.0, "#c9d8b0"), (2.9, 2.6, "#e0c4d0"))]; [ball((Y + x, 8, z), (r, .2, r*.6), "#e8eef6", **RATA) for x, z, r in ((-1.7, 5.9, .9), (-.8, 6.1, .8), (1.6, 5.5, .9))]
    a = orang((Y - .95, 0, 0), 8, baju="#e2584a", celana="#3a4a6a"); ekspresi(a, [(0, "biasa"), (p + .5, "senang")]); goyang(a, kuat=2); K(a.hL, "location", [(0, (-.6, -.42, 2.5))]); K(a.eL, "location", [(0, (-1.0, -.3, 2.05))]); hp = box((0, -.05, .12), (.16, .1, .42), "#22222a", a.hL, bevel=.04); pose(a, "R", [(0, "samping"), (p, "tunjuk")]); tatap(a, [(0, "depan"), (p + .2, "kanan"), (p + 1.1, "depan")]); muncul(papan("PLN\n123", (Y + .95, 0, 2.5), 1.7, 1.45, "#2f7fe0", "#ffffff", .52), p)
    kam([(0, 14.8, .1, 2.35), (bj, 14.2, .1, 2.3), (F, 13.2, .3, 2.45), (R - .16, 13, .3, 2.45), (R - .12, 13.8, X, 2.35), (j, 12.8, X, 2.2), (p - .12, 12.6, X, 2.2), (p - .08, 14.2, Y - .05, 2.35), (D, 13.4, Y - .05, 2.35)])

@adegan(8)      # ditolak, lalu jadi bel pintu
def delapan():
    t, c, J, a = TD("8a", "tolak"), TD("8a", "bel"), T0("8b"), TD("8b", "aduh"); D = DUR(); H = a - .25; bawah_air(); q = kepi((-1.15, .3, .98), 6, .82, kaki=False); meja_hrd(-1.15); b = belo((.98, 0, .85), -4, .92)
    ekspresi(q, [(0, "ngantuk"), (t, "sinis"), (c, "curiga")]); bicara(q, [ENV("8a")], big=1.2); goyang(q, kuat=1.5, tempo=.7); pose(q, "R", [(0, "samping"), (c + .1, "tunjuk")]); pose(q, "L", [(0, "samping"), (t - .15, "angkat"), (t + .3, "samping")]); tatap(q, [(0, "depan"), (t - .1, "kanan"), (c, "depan"), (c + .5, "kanan")])
    ekspresi(b, [(0, "senang"), (t + .1, "kaget"), (t + .7, "sedih"), (c + .7, "curiga")]); goyang(b, kuat=2.5, tempo=.45); pose(b, "LR", [(0, "dada"), (t + .1, "kepala"), (c + .5, "samping")]); tatap(b, [(0, "kiri"), (t + .3, "depan"), (c + .3, "kiri")]); x = empty((0, -1.2, 3.65), rot=(0, -7, 0)); papan("DITOLAK", (0, 0, 0), 2.7, .85, "#e23b32", "#ffffff", .5, x); muncul(x, t, c + .1)
    X = 20; bawah_air(X, w=("#0f6f6a", "#17897f", "#22a596")); box((X - .55, 1.2, 1.75), (2.3, .5, 3.5), "#e88aa0", bevel=.3); box((X - .55, .9, 1.45), (1.55, .2, 2.9), "#8a4c2c", bevel=.2); lingkar(.33, .07, "#ffd23f", loc=(X - .55, .75, 2.15)); ball((X - .05, .72, 1.3), (.1,)*3, "#ffd23f"); papan("KELUARGA KEPITING", (X - .55, .8, 3.25), 2.0, .4, "#fff8e2", ukuran=.15)
    box((X + 1.3, .9, 2.0), (1.25, .2, 2.3), "#fff8e2", bevel=.15); r = belo((X + 1.3, .35, 1.3), -6, .62, ekor=False, dasi=False); z = cyl((0, -.5, .55), .2, .14, "#e2384d", r.bd, rot=(90, 0, 0)); papan("BEL", (X + 1.3, .2, .95), .8, .36, "#e2384d", "#ffffff", .22)
    ekspresi(r, [(0, "sinis"), (J, "senang"), (H, "panik"), (a + .8, "sedih")]); bicara(r, [ENV("8b")], big=1.3); goyang(r, kuat=5, tempo=.25); pose(r, "LR", [(0, "samping"), (J, "angkat"), (a + .3, "muka")]); tatap(r, [(0, "depan"), (J, "kiri"), (J + .4, "depan"), (a, "kiri"), (a + 1.2, "depan")])
    P = [(0, (X - 1.7, -.9, 1.3)), (J - .1, (X - 1.4, -.9, 1.4)), (H - .1, (X + .35, -.9, 1.6)), (H + .1, (X + .35, -.9, 1.6)), (a + .6, (X - .1, -.9, 1.55)), (D, (X - .35, -.9, 2.1))]; W = [(H, 0), (H + .1, 1), (H + .2, 0), (H + .32, 1), (H + .45, 0), (H + .6, 1)]
    i1, i2 = ikan((0, 0, 0), "#ffb02e", .85), ikan((0, 0, 0), s=.85, tulang=True)
    for o, n in ((i1, 0), (i2, 1)): o.root.scale = (1,)*3; o.root.location = P[0][1]; K(o.root, "location", P); K(o.bd, "scale", [(0, (.001 if n else .85,)*3)] + [(tt, (.85 if v == n else .001,)*3) for tt, v in [(t, 1 - w) for t, w in W]], interp="CONSTANT"); K(o.root, "rotation_euler", [(0, (0, 0, 0)), (H + .6, (0, 0, 0)), (D, (0, -150, 0))], deg=True)
    ekspresi(i1, [(0, "senang"), (H, "panik"), (a + .5, "pusing")]); percik(X + .4, 1.7, H, a + .25, 5, .8, .8)
    kam([(0, 15, 0, 2.5), (t, 14.4, 0, 2.55), (J - .16, 14, 0, 2.5), (J - .12, 14, X + .15, 2.25), (H, 13.2, X + .2, 2.2)] + guncang(H + .02, X + .2, 2.2, 13.2, .1, 6) + [(D, 12, X + .35, 2.15)])

# SEMENTARA: geser waktu contoh gambar
import studio
class _G:
    def __getattr__(q, n): return getattr(S, n)
    def __setattr__(q, n, v): setattr(S, n, v)
    def frame_set(q, f): S.frame_set(max(1, f - round(_D_*2.5)))
_D_ = DUR(); studio.S = _G()
jalan()
