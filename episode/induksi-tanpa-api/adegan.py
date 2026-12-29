import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
import bmesh
from studio import _gelap
EKS.update(senang=(-56, .09, 6), marah=(-30, -.02, -22), curiga=(-28, .02, -12), sinis=(-16, .03, -10), sedih=(-32, .04, 26))
UNGU, KACA, EMAS, BAJA, ALU = "#7a68ea", "#23212e", "#ffd23f", "#8f9aa6", "#d3dce2"

def prisma(pts, y0, y1, warna, parent=None, bevel=.03, **k):
    """Lempeng dari titik (x, z), tebal dari y0 (depan) ke y1."""
    me = bpy.data.meshes.new("p"); b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; Z = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
    b.faces.new(A); b.faces.new(Z[::-1]); [b.faces.new((A[i], Z[i], Z[(i+1) % n], A[(i+1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); o = bpy.data.objects.new("p", me); S.collection.objects.link(o); return finish(o, warna, parent, bevel=bevel, **k)
def cincin(r, tebal, warna, parent=None, loc=(0, 0, 0), a0=0, a1=360, rz=None, **k):
    """Lingkaran/busur menghadap kamera."""
    e = empty(loc, parent); n = 36; tube([(r*math.cos(math.radians(a0 + (a1 - a0)*i/n)), 0, (rz or r)*math.sin(math.radians(a0 + (a1 - a0)*i/n))) for i in range(n + 1)], tebal, warna, e, **k); return e
def panas(objs, ks):
    """Warna datar yang berubah menurut waktu ks = [(detik, warna)]."""
    m = bpy.data.materials.new("panas"); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); o, e = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeEmission"); m.node_tree.links.new(e.outputs[0], o.inputs[0])
    for t, c in ks: e.inputs[0].default_value = lin(c); e.inputs[0].keyframe_insert("default_value", frame=t*FPS + 1)
    for q in objs: q.data.materials[0] = m
def dinding(X, warna, lantai, pola=None):
    box((X, 2.6, 4), (14, .1, 14), warna, bevel=0, line=0); box((X, -3, -.06), (14, 11.2, .12), lantai, bevel=0); box((X, 2.48, .14), (14, .1, .28), _gelap(warna, .7), bevel=.03)
    if pola: [box((X + i*.8, 2.54, 4), (.03, .02, 8), _gelap(warna, .92), bevel=0, line=0) for i in range(-8, 9)]; [box((X, 2.54, k*.8), (14, .02, .03), _gelap(warna, .92), bevel=0, line=0) for k in range(1, 10)]
def panggung():
    """Panggung sulap: tirai toska, lampu sorot, lampu kaki, bintang kerlip."""
    box((0, 2.9, 4), (18, .1, 16), "#0f4a56", bevel=0, line=0); box((0, -3, -.06), (18, 11.2, .12), "#a8623a", bevel=0); [box((i*.9, -3, .003), (.025, 11, .01), "#8a4c2c", bevel=0, line=0) for i in range(-8, 9)]
    for i in range(-8, 9): ball((i*.62, 2.45, 4), (.36, .22, 7), "#1b7c88" if i % 2 else "#166a76", line=.02)
    cyl((0, .1, .01), 2.3, .03, "#ffe9b8", line=0, flat=True, shadow=False)
    for i in range(-3, 4): ball((i*.85, -2.9, .02), (.17, .17, .17), "#fff2a8", line=.022, flat=True, shadow=False)
    random.seed(4)
    for i in range(16): o = ball((0, 0, 0), (.05, .02, .05), "#fff2b8", line=0, flat=True, shadow=False); o.location = (random.uniform(-2.6, 2.6), 2.0, random.uniform(3.2, 7)); K(o, "scale", [(t*.5, (1.6 if (t + i) % 2 else .3,)*3) for t in range(int(DUR()/.5) + 2)])
def master(loc, yaw=0, s=1.0, kaki=True, atas=True, tongkat=True):
    """Master Induksi: badan kompor ungu, kaca hitam di kepala (r.kaca, puncak z=1.84), jubah merah, dasi kupu-kupu, kumis, tongkat."""
    r = benda(loc, yaw, "kotak", 2.2, 1.7, UNGU, lengan="#2b2546", kaki="#2b2546", sepatu="#17151c", kelopak="#6353cc", alis_="#17151c", muka=.68, berkaki=kaki); b = r.bd
    prisma([(-1.1, 1.62), (1.1, 1.62), (1.65, -.7), (-1.65, -.7)], .52, .6, "#e2384d", b); [prisma([(q*.95, 1.0), (q*1.5, 1.75), (q*1.1, .75)], .3, .5, "#e2384d", b) for q in (-1, 1)]
    for q in (-1, 1): prisma([(0, .17), (q*.32, .31), (q*.32, .03)], -.5, -.4, "#e2384d", b); tube([(q*.03, -.52, r.fz - .36), (q*.22, -.52, r.fz - .42), (q*.42, -.48, r.fz - .33), (q*.46, -.46, r.fz - .2)], .04, "#17151c", b, line=.01)
    ball((0, -.5, .17), (.09, .07, .09), EMAS, b, line=.016)
    r.kaca = g = empty((0, 0, 1.7), b); box((0, 0, .02), (2.5, 1.25, .1), "#cfd3dc", g, bevel=.03); box((0, 0, .1), (2.4, 1.2, .07), KACA, g, bevel=.02)
    if tongkat: t = empty((0, -.12, 0), r.hR, (0, 12, 0)); tube([(0, 0, -.15), (0, 0, .75)], .045, "#17151c", t, line=.014); tube([(0, 0, .68), (0, 0, .86)], .052, "#ffffff", t, line=.014); r.tongkat = t
    r.root.scale = (s,)*3; return r
def alumi(loc, yaw=0, s=1.0, kaki=True, tutup=True):
    """Neng Alumi: panci aluminium, kuping pegangan, tutup dengan pita."""
    r = benda(loc, yaw, "tabung", 1.6, 1.5, ALU, lengan="#9fb0bb", kaki="#9fb0bb", sepatu="#ff7ab0", kelopak="#b4c0c8", alis_="#4a5560", pipi="#ff9fc0", bulu=True, muka=.66, berkaki=kaki); b = r.bd
    o = cyl((0, .06, 1.48), .84, .09, "#eef3f6", b); o.data.transform(Matrix.Diagonal((1, .64, 1, 1)))
    for q in (-1, 1): tube([(q*.78, .06, 1.3), (q*1.02, .06, 1.25), (q*1.02, .06, 1.02), (q*.78, .06, .98)], .06, "#5a6670", b)
    if tutup:
        r.tutup = t = empty((0, .06, 1.53), b); ball((0, 0, .02), (.76, .5, .2), "#eef3f6", t); ball((0, 0, .26), (.1, .1, .1), "#ff7ab0", t)
        for q in (-1, 1): ball((.4 + q*.15, -.4, .12), (.16, .07, .11), "#ff7ab0", t, rot=(0, q*-20, 0), line=.018)
        ball((.4, -.46, .12), (.07, .06, .07), "#ff4f93", t, line=.012)
    r.root.scale = (s,)*3; return r
def panci(parent, loc, r=.72, h=.6, warna="#e8584a", tutup=True):
    e = empty(loc, parent); cyl((0, 0, h/2), r, h, warna, e, bevel=.06); cyl((0, 0, h), r*1.05, .07, "#eef3f6", e)
    for q in (-1, 1): tube([(q*r, 0, h*.8), (q*(r + .22), 0, h*.75), (q*r, 0, h*.5)], .05, "#22222a", e)
    if tutup: t = empty((0, 0, h + .04), e); ball((0, 0, 0), (r*.97, r*.97, .17), "#dfe6ea", t); ball((0, 0, .2), (.09,)*3, "#22222a", t); e2 = t
    else: e2 = None
    return e, e2
def telur(parent, loc, s=1.0):
    """Kuning telur bermata: r.ki (sisi matang), r.ka (sisi mentah)."""
    e = empty(loc, parent); e.scale = (s,)*3; b = empty((0, 0, 0), e); ball((0, 0, 0), (.62, .34, .62), "#ffc22e", b); A = []
    for x in (-.24, .24): lo, li, br = eyes(b, (x,), -.31, .1, .19, "#eda91c", brow="#7a4a10", bw=.27); A.append(Rig(looks=lo, lids=li, brows=br, half=-38, wide=-68))
    mo = ball((0, -.35, -.22), (.13, .05, .08), "#5a1620", b, line=.016); return Rig(root=e, bd=b, ki=A[0], ka=A[1], mo=mo, mw=(1, .5), ms=None)
def dari_atas(X=0, Z=2.3):
    """Tampak atas: kaca kompor, wajan terbelah di kiri, telur separuh matang di kiri dan mentah di kanan."""
    box((X, 1.6, 4), (14, .1, 16), "#f2c27a", bevel=0, line=0, flat=True, shadow=False); [box((X + i*1.1, 1.52, 4), (.03, .02, 16), "#dba85c", bevel=0, line=0, flat=True, shadow=False) for i in range(-6, 7)]
    box((X, 1.2, Z), (5.0, .3, 5.4), "#cfd3dc", bevel=.12); box((X, 1.05, Z), (4.8, .2, 5.2), KACA, bevel=.1); cincin(1.95, .025, "#6d69a0", loc=(X, .92, Z), line=0, flat=True, shadow=False); cincin(.7, .02, "#6d69a0", loc=(X, .92, Z), line=0, flat=True, shadow=False)
    w = empty((X, 0, Z)); H = [(1.75*math.cos(math.radians(a)), 1.75*math.sin(math.radians(a))) for a in range(90, 271, 6)]; badan = prisma(H, .55, .85, BAJA, w, .02); dalam = prisma([(x*.88 - .02, z*.88) for x, z in H], .47, .56, "#6d7884", w, .01, line=.014); cincin(1.72, .09, "#dfe6ea", w, (0, .5, 0), 90, 270); tube([(-1.7, .5, 0), (-2.2, .45, -.1), (-3.6, .4, -.35)], .17, "#22222a", w)
    def tepi(a, b, k): return [((a + b*math.sin(q*5 + k))*math.cos(q), (a + b*math.sin(q*5 + k))*math.sin(q)) for q in (math.radians(g) for g in range(90, 271, 6))]
    M = tepi(1.24, .07, 1); prisma([(x*1.05 - .02, z*1.05) for x, z in M], .36, .46, "#c9803a", w, .02); prisma(M, .24, .4, "#ffffff", w, .05)
    R = [(-x, z) for x, z in tepi(1.36, .1, 2)]; prisma(R, .62, .84, "#c3d6e2", w, .06); prisma([(x*.72 + .02, z*.72) for x, z in R], .56, .66, "#d8e6ee", w, .03, line=0)
    t = telur(w, (0, -.02, .02)); random.seed(7)
    for i in range(14):      # gelembung minyak di sisi matang
        a, q = math.radians(random.uniform(105, 255)), random.uniform(.72, 1.42); o = ball((q*math.cos(a), .16, q*math.sin(a)), (.07, .04, .07), "#fff6d8", w, line=.012, shadow=False); K(o, "scale", [(j*.22 + i*.05, (1.25 if (i + j) % 2 else .15,)*3) for j in range(int(DUR()/.22) + 1)])
    for i in range(2): e = empty((-.75 - i*.45, -.2, .9), w); steam(e, 0, 2, 1.1, DUR() + 1)
    t.badan, t.dalam, t.w = badan, dalam, w; return t
def kumparan(parent, loc, r=.8, n=5):
    """Kumparan tembaga spiral menghadap kamera."""
    e = empty(loc, parent); N = n*14; tube([((.16 + (r - .16)*i/N)*math.cos(i*2*math.pi/14), 0, (.16 + (r - .16)*i/N)*math.sin(i*2*math.pi/14)) for i in range(N + 1)], .05, "#e8843c", e, line=.016); return e
def getar(o, ks): K(o, "rotation_euler", ks, deg=True)

@adegan(1)      # telur matang separuh, lalu pesulapnya
def satu():
    k, p, J = TD("1a", "kok"), TD("1a", "separuh"), T0("1b"); X = 20; t = dari_atas(X); ekspresi(t.ki, [(0, "biasa"), (k, "senang")]); ekspresi(t.ka, [(0, "curiga"), (k, "kaget")]); [tatap(q, [(0, "depan"), (.7, "kiri"), (k, "kanan"), (p, "depan")]) for q in (t.ki, t.ka)]; getar(t.bd, [(i*.25, (0, 4 if i % 2 else -4, 0)) for i in range(int(DUR()/.25) + 2)])
    a = papan("MATANG", (X - .82, -.5, .72), 1.45, .5, "#ff7a3a", "#ffffff", .28); muncul(a, k); b = papan("MENTAH", (X + .82, -.5, .72), 1.45, .5, "#4aa8e8", "#ffffff", .28); muncul(b, p)
    panggung(); r = master((0, 0, .98), 4); e, u = panci(r.kaca, (0, 0, .14)); ekspresi(r, [(0, "senang")]); bicara(r, [ENV("1b")], big=1.3); goyang(r, tempo=.3, kuat=4); pose(r, "L", [(0, "samping")]); pose(r, "R", [(0, "angkat")]); lompat(r, [J + .05, J + .7], .25)
    kam([(0, 9.5, X, 2.5), (k, 12, X, 2.5), (J - .2, 12.6, X, 2.5), (J - .16, 15.5, 0, 2.7), (DUR(), 13.6, 0, 2.7)])

@adegan(2)      # tanpa api, air mendidih
def dua():
    a, d, J, n = TD("2a", "api"), TD("2a", "didih"), T0("2b"), TD("2b", "intip"); panggung(); r = master((.15, 0, .98), -3); e, u = panci(r.kaca, (0, 0, .14))
    ekspresi(r, [(0, "sinis"), (a, "senang"), (d, "kaget"), (J, "senang"), (n, "curiga")]); bicara(r, [ENV("2b")], big=1.3); goyang(r, tempo=.45, kuat=3); pose(r, "L", [(0, "pinggang"), (a - .15, "angkat"), (d, "pinggang"), (n, "dada")]); pose(r, "R", [(0, "samping"), (d - .1, "angkat"), (J, "samping")]); tatap(r, [(0, "depan"), (a - .1, "kiri"), (d, "atas"), (J - .1, "depan"), (n, "bawah"), (n + .7, "depan")])
    api((-1.5, -.5, 3.1), a - .15, d + .1, .95); tanda("x", (-1.5, -1.0, 3.5), a + .25, d + .1, 1.0)
    K(u, "location", [(0, (0, 0, .64)), (d - .3, (0, 0, .64))] + [(d - .2 + i*.09, (0, 0, .82 if i % 2 else .66)) for i in range(int((DUR() - d)/.09) + 2)]); K(u, "rotation_euler", [(0, (0, 0, 0)), (d - .3, (0, 0, 0))] + [(d - .2 + i*.13, (0, 9 if i % 2 else -9, 0)) for i in range(int((DUR() - d)/.13) + 2)], deg=True)
    g = empty((0, -.2, .8), e); steam(g, 0, 3, 1.8, DUR() + 1)
    kam([(0, 14.6, 0, 2.6), (d, 14, 0, 2.7), (J - .1, 14, 0, 2.7), (J + .2, 13, .1, 2.75), (DUR(), 12.2, .15, 2.75)])

@adegan(3)      # kaca melayang, kumparan terlihat
def tiga():
    q, m, b, p = (TD("3a", x) for x in ("kumparan", "medan", "bolak", "puluhan")); panggung(); box((0, .1, .15), (3.0, 1.6, .3), "#7a3fa0", bevel=.06); r = master((0, 0, .32), 0, kaki=False); D = DUR()
    ekspresi(r, [(0, "curiga"), (q, "kaget"), (m, "senang"), (b, "kaget"), (p + .8, "senang")]); goyang(r, tempo=.6, kuat=1); tatap(r, [(0, "depan"), (.5, "atas"), (m, "depan"), (b, "atas"), (p, "depan")]); pose(r, "LR", [(0, "samping"), (.15, "angkat")])
    e, u = panci(r.kaca, (0, 0, .14), .68, .5); naik = [(0, 1.7), (.2, 1.7), (1.0, 3.45)] + [(1.0 + i*.6, 3.45 + (.07 if i % 2 else 0)) for i in range(1, int(D/.6) + 1)]; K(r.kaca, "location", [(t, (0, 0, z)) for t, z in naik])
    k = kumparan(None, (0, -.1, 2.86)); K(k, "scale", [(0, (.001,)*3), (.5, (.001,)*3), (1.0, (1,)*3), (q, (1,)*3), (q + .12, (1.22,)*3), (q + .3, (1,)*3)]); K(k, "rotation_euler", [(0, (80, 0, 0)), (.6, (80, 0, 0)), (1.2, (0, 0, 0)), (D, (0, 25, 0))], deg=True)
    for i in range(9):      # listrik mengalir di kumparan
        o = ball((0, 0, 0), (.075,)*3, "#ffe11a", line=.014, flat=True, shadow=False); P = []
        for j in range(int(D/.08) + 1): f = (j*.08*.22 + i/9) % 1; g = f*5*2*math.pi; R = .16 + .64*f; P.append((j*.08, (R*math.cos(g), -.23, 2.86 + R*math.sin(g))))
        K(o, "location", P, interp="CONSTANT"); K(o, "scale", [(0, (.001,)*3), (m - .8, (1,)*3)], interp="CONSTANT")
    for i, (x, w, h) in enumerate(((-.75, .62, 1.0), (.75, .62, 1.0), (-.95, .95, 1.4), (.95, .95, 1.4))):      # medan magnet
        c = cincin(w, .035, "#7df9ff", loc=(x, -.35, 2.95), rz=h, line=0, flat=True, shadow=False); K(c, "scale", [(0, (.001,)*3), (m - .1 + .15*(i//2), (.001,)*3), (m + .2 + .15*(i//2), (1,)*3)] + [(t, ((1.06 if j % 2 else .9),)*3) for j, t in enumerate([m + .7 + v*.22 for v in range(int((D - m - .7)/.22) + 1)])])
    for i, x in enumerate((-1.75, 1.75)):      # arah bolak-balik
        for w, c, s in ((0, "#7df9ff", -90), (1, "#ff7ab0", 90)): a = panah((x, -.6, 2.95), s, 0, None, c, 1.0); a.animation_data_clear(); K(a, "scale", [(0, (.001,)*3)] + [(b + j*.17, (1.05 if (j + w + i) % 2 else .001,)*3) for j in range(int((D - b)/.17) + 1)], interp="CONSTANT")
    v = papan("PULUHAN RIBU KALI\nPER DETIK", (0, -1.7, .52), 2.7, .72, "#ffe14a", ukuran=.2); muncul(v, p)
    kam([(0, 13, 0, 2.3), (1.0, 15.6, 0, 2.85), (m, 15, 0, 2.85), (D, 14.6, 0, 2.85)])

@adegan(4)      # di dalam dasar panci: elektron berputar
def empat():
    n, e, m, J = TD("4a", "nembus"), TD("4a", "elektron"), TD("4a", "muter"), T0("4b"); D = DUR(); Z = 2.15; box((0, 4, 4), (40, .1, 30), "#2a2350", bevel=0, line=0, flat=True, shadow=False)
    for i in range(3): cincin(2.6 + i*.7, .05, "#3a3170", loc=(0, 3.8, Z), line=0, flat=True, shadow=False)
    H = ("#8f9aa6", "#b07f86", "#e8604a", "#ff7a2a"); tube([(1.4, 1.2, Z - 1.4), (2.0, 1.1, Z - 2.0), (3.6, 1.0, Z - 3.6)], .24, "#22222a"); cyl((0, 1.2, Z), 2.08, .3, "#dfe6ea", rot=(90, 0, 0)); d = cyl((0, 1.0, Z), 1.92, .2, H[0], rot=(90, 0, 0)); panas([d], [(0, H[0]), (e, H[0]), (m, H[1]), (J, H[2]), (D, H[3])])
    for R in (.62, 1.1, 1.58): c = cincin(R, .02, "#dfe6ea", loc=(0, .88, Z), line=0, flat=True, shadow=False)
    for i in range(4): c = cincin(1.9, .05, "#7df9ff", loc=(0, .5, Z), line=0, flat=True, shadow=False); s = n - .3 + i*.35; K(c, "scale", [(0, (.001,)*3), (max(.02, s), (.02,)*3), (s + .75, (1,)*3), (s + .8, (.001,)*3)])
    random.seed(3)
    def sudut(t): return 0 if t < e else (25*(t - e)**2 if t < m else 25*(m - e)**2 + 190*(t - m))
    for i in range(27):
        R = (.86, 1.34, 1.72)[i % 3]; w = (1.25, 1, .85)[i % 3]; a0 = i//3*40 + (i % 3)*15; o = elektron(s=(.15, .16, .15)[i % 3]); j = random.uniform(-.05, .05); K(o, "location", [(t*.1, ((R + j)*math.cos(math.radians(a0 - w*sudut(t*.1))), .55, Z + (R + j)*math.sin(math.radians(a0 - w*sudut(t*.1))))) for t in range(int(D/.1) + 2)], interp="LINEAR")
    r = benda((0, -.2, Z - .6), 0, "bulat", 1.15, 1.15, "#ffd91a", lengan="#e0b000", berkaki=False, muka=.52, kelopak="#f0c400"); ball((0, .1, 1.02), (.5, .38, .28), "#ffffff", r.bd); box((0, -.22, .98), (.62, .24, .07), "#ffffff", r.bd, bevel=.03); r.root.scale = (.9,)*3
    ekspresi(r, [(0, "biasa"), (n, "kaget"), (m, "panik"), (J, "pusing"), (J + 1.0, "sedih")]); bicara(r, [ENV("4b")], big=1.3); pose(r, "LR", [(0, "samping"), (m, "angkat"), (J + .8, "kepala")]); tatap(r, [(0, "depan"), (n, "kiri"), (n + .5, "kanan"), (m, "atas"), (m + .4, "kanan"), (J - .1, "depan")]); K(r.bd, "rotation_euler", [(0, (0, 0, 0)), (m, (0, 0, 0)), (J - .1, (0, 360, 0))] + [(J + .1 + i*.25, (0, 360 + (9 if i % 2 else -9), 0)) for i in range(int((D - J)/.25) + 1)], deg=True)
    g = empty((0, -.4, .9), r.bd); steam(g, .2, 2, 1.3, D + 1); K(g, "scale", [(0, (.001,)*3), (J, (1,)*3)], interp="CONSTANT")
    muncul(papan("DASAR PANCI", (0, -.8, -.42), 2.1, .46, "#ffffff", ukuran=.25), .1, J - .2)
    kam([(0, 16, 0, 2.55), (n, 15.2, 0, 2.5), (J - .2, 15, 0, 2.5), (J + .15, 10.8, 0, 2.4), (D, 10.2, 0, 2.4)])

@adegan(5)      # kembali ke telur: jawabannya
def lima():
    p, l, m = TD("5a", "panas"), TD("5a", "luar"), TD("5a", "mentah"); t = dari_atas(0); D = DUR(); panas([t.dalam], [(0, "#6d7884"), (p - .2, "#6d7884"), (p + .3, "#ff6a3a"), (p + .9, "#e0483a"), (p + 1.5, "#ff6a3a"), (D, "#e0483a")])
    ekspresi(t.ki, [(0, "biasa"), (p, "senang")]); ekspresi(t.ka, [(0, "biasa"), (p, "curiga"), (l, "sedih"), (m, "kaget")]); [tatap(q, [(0, "depan"), (p - .1, "kiri"), (l - .1, "kanan"), (m, "depan")]) for q in (t.ki, t.ka)]; getar(t.bd, [(i*.2, (0, 3 if i % 2 else -3, 0)) for i in range(int(D/.2) + 2)])
    a = papan("PANAS", (-.8, -.6, .72), 1.3, .5, "#ff5a3a", "#ffffff", .3); muncul(a, p); panah((-.8, -.6, 1.25), -90, p + .1, None, "#ffe14a", .75); b = papan("DINGIN", (.8, -.6, .72), 1.3, .5, "#4aa8e8", "#ffffff", .3); muncul(b, l); panah((.8, -.6, 1.25), -90, l + .1, None, "#ffe14a", .75)
    for i in range(6):      # kristal es kecil di sisi mentah
        f = empty((.75 + .3*(i % 3), .1, 3.45 - .35*(i//3) - .12*(i % 3))); [box((0, 0, 0), (.24, .03, .035), "#e8fbff", f, rot=(0, k*60, 0), bevel=0, line=.01, flat=True, shadow=False) for k in range(3)]; muncul(f, l + .1 + i*.08)
    kam([(0, 12.6, 0, 2.5), (p, 12, -.15, 2.5), (l - .1, 12, -.1, 2.5), (l + .2, 12, .05, 2.5), (m, 11.8, 0, 2.45), (D, 11.2, 0, 2.45)])

@adegan(6)      # Neng Alumi audisi: TARAAA, lalu sepi
def enam():
    E, J, C = T1("6a"), T0("6b"), T0("6c"); b, h, s = TD("6c", "bukan"), TD("6c", "hambat"), TD("6c", "susah"); H = E + .8; D = DUR(); panggung(); r = master((0, 0, .5), 0, .92, kaki=False); box((0, .1, .22), (2.7, 1.5, .5), "#7a3fa0", bevel=.06)
    a = alumi((0, -.1, 2.2), 0, .86, kaki=False); zt = 2.2; K(a.root, "location", [(0, (3.6, -.1, .3)), (.08, (3.6, -.1, .3)), (.3, (1.8, -.1, 3.3)), (.5, (0, -.1, zt)), (H - .02, (0, -.1, zt)), (H + .1, (0, -.1, zt + .55)), (H + .3, (0, -.1, zt))]); K(a.bd, "scale", [(0, (1,)*3), (.5, (1,)*3), (.58, (1.15, 1, .8)), (.75, (1,)*3)]); getar(a.bd, [(.8 + i*.4, (0, 4 if i % 2 else -4, 0)) for i in range(int((D - .8)/.4) + 1)])
    ekspresi(a, [(0, "senang"), (E + .1, "kaget"), (H + .4, "senang"), (J - .5, "curiga"), (C, "sedih")]); bicara(a, [ENV("6a")], big=1.3); pose(a, "LR", [(0, "angkat"), (E, "muka"), (H, "angkat"), (J - .5, "samping"), (s, "muka")]); tatap(a, [(0, "depan"), (J - .55, "kiri"), (J - .2, "kanan"), (J + .3, "bawah"), (C, "depan"), (b, "kiri"), (h, "depan")])
    ekspresi(r, [(0, "senang"), (E, "marah"), (H, "senang"), (J - .4, "kaget"), (C, "sedih"), (h, "curiga")]); bicara(r, [ENV("6b")], big=1.3); goyang(r, 0, D, 2, .5); pose(r, "L", [(0, "samping"), (E, "angkat"), (J - .3, "samping"), (C, "pinggang")]); pose(r, "R", [(0, "samping"), (E, "angkat"), (H - .2, "samping"), (H, "angkat"), (J - .3, "samping")]); tatap(r, [(0, "atas"), (E, "depan"), (J - .4, "atas"), (J + .5, "depan"), (C + .4, "atas"), (h, "depan")]); getar(r.tongkat, [(0, (0, 12, 0))] + [(E + i*.1, (0, 40 if i % 2 else -25, 0)) for i in range(9)] + [(J, (0, 12, 0))])
    random.seed(9); W = ("#ff5a8a", "#ffe14a", "#7df9ff", "#ffffff", "#9af07a")      # kembang api kertas
    for i in range(34):
        o = box((0, 0, 0), (.13, .03, .1), W[i % 5], bevel=0, line=.01, flat=True, shadow=False); g, v = random.uniform(20, 160), random.uniform(1.2, 2.6); x, z = v*math.cos(math.radians(g)), v*math.sin(math.radians(g)); q = random.uniform(1.3, 2.0); K(o, "location", [(0, (0, -1.4, -9)), (H - .03, (0, -1.4, 2.6)), (H + .28, (x, -1.5, 2.4 + z)), (H + .28 + q, (x*1.15, -1.5, .05))]); K(o, "rotation_euler", [(H, (0, 0, 0)), (H + 2.4, (9, 12 + i, 5))], interp="LINEAR")
    t = empty((1.6, -.8, 2.4)); box((0, .06, .35), (.5, .08, 2.1), "#ffffff", t, bevel=.1); tube([(0, -.04, -.35), (0, -.04, 1.2)], .1, "#dfe6ea", t, line=.014); ball((0, -.06, -.45), (.19, .1, .19), "#4aa8e8", t); m = empty((0, -.12, -.4), t); box((0, 0, .5), (.12, .08, 1.0), "#4aa8e8", m, bevel=0, line=0, flat=True, shadow=False); K(m, "scale", [(0, (1, 1, .22)), (H, (1, 1, .22)), (H + .3, (1, 1, .5)), (J - .5, (1, 1, .2)), (D, (1, 1, .22))]); [box((.17, -.05, -.1 + k*.28), (.12, .02, .03), "#22222a", t, bevel=0, line=0, flat=True, shadow=False) for k in range(5)]; muncul(t, E - .2)
    u = papan("BUKAN BAHAN MAGNET", (0, -1.8, .32), 2.7, .5, "#ffe14a", ukuran=.21); muncul(u, b, h - .15); v = papan("HAMBATAN KECIL", (0, -1.8, .32), 2.4, .5, "#7df9ff", ukuran=.23); muncul(v, h, s - .15); w = papan("SUSAH PANAS", (0, -1.8, .32), 2.1, .5, "#4aa8e8", "#ffffff", .25); muncul(w, s)
    kam([(0, 15.5, 0, 2.55), (E, 15, 0, 2.55), (H - .05, 14, 0, 2.6)] + guncang(H, 0, 2.6, 15.6, .14, 8) + [(J - .3, 15.2, 0, 2.6), (C, 14.6, 0, 2.6), (D, 14.2, .1, 2.6)])

@adegan(7)      # tes magnet, lalu kaca yang masih panas
def tujuh():
    m, n, c, B, k, j = TD("7a", "magnet"), TD("7a", "nempel"), TD("7a", "cocok"), T0("7b"), TD("7b", "kaca"), TD("7b", "jangan"); D = DUR(); dinding(0, "#a8e0cf", "#d9a878", True)
    w = empty((.6, 1.2, 2.45)); tube([(0, .1, 1.1), (.05, .1, 2.0), (.1, .1, 3.6)], .17, "#22222a", w); cyl((0, .1, 0), 1.35, .3, "#e8584a", w, rot=(90, 0, 0)); cyl((0, -.08, 0), 1.18, .06, "#aab4bf", w, rot=(90, 0, 0)); [cincin(R, .022, "#8f9aa6", w, (0, -.13, 0), line=0, flat=True, shadow=False) for R in (.4, .75, 1.05)]; getar(w, [(0, (0, 0, 0)), (n, (0, 0, 0)), (n + .08, (0, -7, 0)), (n + .2, (0, 5, 0)), (n + .34, (0, -2, 0)), (n + .5, (0, 0, 0))]); d = papan("DASAR PANCI", (.55, -.6, .55), 1.9, .44, "#ffffff", ukuran=.22); muncul(d, .15)
    g = empty((-1.6, .5, 2.0)); b = empty((0, 0, 0), g); tube([(-.42, 0, -.55), (-.42, 0, .1), (0, 0, .52), (.42, 0, .1), (.42, 0, -.55)], .19, "#ff3b4a", b); [cyl((q*.42, 0, -.62), .2, .28, "#f4f6f2", b) for q in (-1, 1)]; lo, li, br = eyes(b, (-.17, .17), -.2, .42, .16, "#d62a38", bw=.24); R = Rig(looks=lo, lids=li, brows=br, half=-38, wide=-68, bd=b); ekspresi(R, [(0, "biasa"), (m, "senang"), (n - .3, "kaget"), (n + .2, "senang")]); tatap(R, [(0, "depan"), (m, "kanan"), (c, "depan")])
    K(g, "location", [(0, (-3.4, .5, 1.9)), (m - .4, (-3.4, .5, 1.9)), (m, (-1.3, .3, 1.9)), (n - .25, (-1.25, .3, 2.0)), (n, (.55, .85, 2.4))]); getar(g, [(0, (0, 0, 0)), (m, (0, 12, 0)), (m + .5, (0, -8, 0)), (n - .2, (0, 25, 0)), (n, (0, 0, 0))]); tanda("ok", (1.35, -.7, 1.55), c, None, 1.15)
    X = 20; dinding(X, "#ffd9a0", "#b9856a", True); r = master((X - .75, .2, .98), 4, .84, tongkat=False); Q = [box((0, 0, .15), (2.2, 1.05, .05), "#ff5a2a", r.kaca, bevel=.02, line=0)]; panas(Q, [(0, "#ff5a2a")] + [(B + i*.4, "#ff8a3a" if i % 2 else "#ff3f22") for i in range(int((D - B)/.4) + 1)]); g2 = empty((-.35, -.2, .25), r.kaca); steam(g2, 0, 3, 1.5, D + 1)
    ekspresi(r, [(0, "senang"), (k, "pusing"), (j, "panik")]); goyang(r, tempo=.3, kuat=2.5); pose(r, "L", [(0, "samping"), (j, "angkat")]); pose(r, "R", [(0, "samping")]); tatap(r, [(0, "depan"), (k, "atas"), (j - .1, "kanan")])
    o = orang((X + 1.35, .1, 0), -10, baju="#33a06a", celana="#3a4a5a", kulit="#b87a4d", rambut="#2a1c18", sandal="#22222a"); ekspresi(o, [(0, "senang"), (j, "kaget")]); goyang(o, kuat=1.5); pose(o, "R", [(0, "samping"), (j + .1, "angkat")]); tatap(o, [(0, "kiri"), (j + .4, "depan")]); T = [(0, (-.55, -.45, 1.75)), (k, (-.55, -.45, 1.9)), (j - .15, (-.72, -.45, 2.95)), (j + .1, (-.4, -.5, 2.6)), (j + .3, (-.35, -.6, 2.2))]; K(o.hL, "location", T); K(o.eL, "location", [(t, (x*.5 - .35, -.25, (z + 1.9)/2 - .25)) for t, (x, y, z) in T])
    tanda("x", (X + .25, -1.0, 3.25), j, None, 1.05); v = papan("KACA MASIH PANAS", (X, -1.5, .32), 2.7, .5, "#e23b32", "#ffffff", .23); muncul(v, k)
    kam([(0, 14, 0, 2.6), (n - .05, 12.8, .1, 2.6), (n + .1, 13.4, .1, 2.6), (B - .16, 12.8, .1, 2.6), (B - .12, 15.8, X, 2.5), (D, 14.8, X, 2.5)])

@adegan(8)      # balikan sama kompor gas
def delapan():
    J, L, s = T0("8b"), T0("8c"), TD("8c", "sini"); D = DUR(); F = min(T1("8c") - .5, L + 1.2); dinding(0, "#23507a", "#c98b5e")
    G = empty((.98, 0, 0)); b = empty((0, 0, 0), G); box((0, .1, .75), (1.75, 1.0, 1.5), "#f4f0e6", b, bevel=.1); box((0, 0, 1.53), (1.85, 1.15, .08), "#5a6670", b, bevel=.02); lo, li, br = eyes(b, (-.32, .32), -.42, 1.02, .22, "#ddd6c6", bw=.32); K_ = Rig(looks=lo, lids=li, brows=br, half=-38, wide=-68, bd=b); ball((0, -.44, .62), (.2, .05, .12), "#5a1620", b, line=.018); [cyl((q*.55, -.45, .32), .13, .1, "#e2384d", b, rot=(90, 0, 0)) for q in (-1, 1)]; ekspresi(K_, [(0, "senang"), (J, "curiga"), (L, "senang")]); tatap(K_, [(0, "atas"), (J, "kiri"), (L, "atas"), (F + .3, "depan")]); getar(b, [(i*.5, (0, 2 if i % 2 else -2, 0)) for i in range(int(D/.5) + 2)])
    for i in range(7): f = empty(((i - 3)*.2, -.3, 1.57), b); cyl((0, 0, .15), .095, .32, "#4aa8ff", f, r2=.005, bevel=0, line=.016, flat=True, shadow=False); cyl((0, -.06, .09), .05, .17, "#d8f4ff", f, r2=.005, bevel=0, line=0, flat=True, shadow=False); K(f, "scale", [(t*.1, (1, 1, 1.25 if (t + i) % 2 else .8)) for t in range(int(D/.1) + 2)])
    [box((q*.6, .05, 1.72), (.1, .7, .3), "#22222a", b, bevel=.02) for q in (-1, 1)]
    a = alumi((.98, .05, 1.88), -4, .8, kaki=False, tutup=False); ekspresi(a, [(0, "senang"), (J, "sinis"), (L, "senang"), (F, "kaget"), (F + .5, "senang")]); bicara(a, [ENV("8a"), ENV("8c")], big=1.3); goyang(a, tempo=.4, kuat=3); pose(a, "L", [(0, "dada"), (s, "depan"), (s + .5, "angkat")]); pose(a, "R", [(0, "pinggang"), (F, "angkat")]); tatap(a, [(0, "depan"), (1.0, "bawah"), (1.8, "depan"), (J, "kiri"), (L - .1, "depan"), (L + .6, "kiri"), (F + .3, "depan")])
    r = master((-1.12, .1, .82), 5, .72, tongkat=False); ekspresi(r, [(0, "sedih"), (J, "panik"), (L, "senang"), (F, "kaget")]); bicara(r, [ENV("8b")], big=1.3); goyang(r, tempo=.45, kuat=2.5); pose(r, "LR", [(0, "samping"), (J, "angkat"), (L, "samping")]); tatap(r, [(0, "kanan"), (J - .1, "depan"), (J + .9, "atas"), (L, "kanan")])
    e = empty((0, 0, 0)); prisma([(.95*math.cos(q*math.pi/12)*(1 + .06*math.sin(q*3)), .13*math.sin(q*math.pi/12)) for q in range(24)], -.3, .3, "#ffffff", e, .05); t = telur(e, (0, -.02, .34), .62); A, Z = (-1.12, .0, 2.28), (.98, .05, 3.12); K(e, "location", [(0, A), (J, A), (L, A), (s + .3, A), (F - .12, (.1, -.2, 4.0)), (F + .1, Z)]); getar(e, [(0, (0, 0, 0)), (s + .3, (0, 0, 0)), (F + .1, (0, 360, 0))]); K(e, "scale", [(0, (.7,)*3), (F, (.7,)*3), (F + .12, (.72, .7, .5)), (F + .3, (.7,)*3)]); [ekspresi(q, [(0, "curiga"), (J, "sedih"), (s + .3, "kaget"), (F + .4, "senang")]) for q in (t.ki, t.ka)]; [tatap(q, [(0, "kanan"), (J, "bawah"), (L, "kanan"), (F + .2, "depan")]) for q in (t.ki, t.ka)]
    h = empty((.98, -.1, 3.5)); steam(h, 0, 3, 1.3, D + 1); K(h, "scale", [(0, (.001,)*3), (F + .25, (1,)*3)], interp="CONSTANT")
    kam([(0, 12.2, .75, 2.2), (J - .2, 11.8, .75, 2.2), (J - .16, 10.4, -1.2, 2.2), (L - .16, 9.8, -1.2, 2.2), (L - .12, 15.6, 0, 2.4), (D, 14.6, 0, 2.45)])

jalan()
