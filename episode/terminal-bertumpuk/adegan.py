import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
import bmesh
EKS.update(senang=(-54, .1, 8), marah=(-26, -.03, -22), curiga=(-24, .02, -12), sinis=(-10, .03, -10), sedih=(-22, .04, 26))
KAYU, KAYU2, W7 = "#a8623a", "#8a4c2c", ("#ff5a5a", "#ffb02e", "#ffe14a", "#5fd08a", "#4aa8e8", "#9a7af0", "#ff8fc0")

def prisma(pts, y0, y1, warna, parent, bevel=.05, **k):
    me = bpy.data.meshes.new("p"); b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; Z = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
    b.faces.new(A); b.faces.new(Z[::-1]); [b.faces.new((A[i], Z[i], Z[(i+1) % n], A[(i+1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); o = bpy.data.objects.new("p", me); S.collection.objects.link(o); return finish(o, warna, parent, bevel=bevel, **k)
def nyala(o, ks): K(o, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in ks], interp="CONSTANT")
def steker(loc, warna, parent, rot=(0, 0, 0), ekor=((0, 0, .2), (.25, -.05, .5), (.5, -.1, .1))):
    e = empty(loc, parent, rot); box((0, 0, .14), (.3, .32, .28), warna, e, bevel=.07, line=.022); tube(ekor, .04, warna, e, line=.016); return e
def pakterminal(loc, yaw=0, beban=True, leleh=False, kaca=False):
    """Pak Terminal: badan terminal putih, dua lubang di perut, kumis; beban = menara terminal + 7 steker di kepala (r.beban, r.st)."""
    r = benda(loc, yaw, "kotak", 1.5, 2.2, "#f4f6f2", lengan="#5fae8f", kaki="#5fae8f", sepatu="#2b4a40", kelopak="#cfd6cc", muka=.74)
    for x in (-.36, .36): cyl((x, -.36, .36), .25, .05, "#d5dcd8", r.bd, rot=(90, 0, 0), line=.018); [cyl((x + a, -.4, .36), .04, .02, "#22222a", r.bd, rot=(90, 0, 0), line=0) for a in (-.1, .1)]
    for q in (-1, 1): ball((q*.16, r.fy - .1, r.fz - .33), (.2, .07, .07), "#6b6f78", r.bd, rot=(0, q*14, 0), line=.014)
    r.st = []; r.beban = b = empty((0, 0, 2.2), r.bd)
    if beban:
        terminal((0, 0, .02), 4, b, "#ffd9a8"); terminal((.12, 0, .62), 3, b, "#c9e6ff"); box((.1, 0, .44), (.34, .34, .34), "#c9e6ff", b, bevel=.05)
        for i, (x, z, a) in enumerate(((-.95, .28, 0), (-.5, .28, -8), (.95, .28, 0), (-.5, .88, -10), (.12, .88, 0), (.75, .88, 10), (.12, 1.12, 0))):
            q = -1 if x < .1 else 1; r.st.append(steker((x, 0, z), W7[i], b, (0, a, 0), ((0, 0, .25), (q*.2, -.1, .5), (q*.42, -.25, .1), (q*.45, -.3, -.6))))
    if leleh:
        for x, h in ((-.6, .5), (-.25, .75), (.15, .4), (.55, .65)): ball((x, -.36, 2.1 - h*.35), (.13, .1, h*.5), "#f4f6f2", r.bd, line=.02)
    if kaca:
        for q in (-1, 1): ball((q*.3, r.fy - .27, r.fz), (.29, .05, .22), "#17151c", r.bd, line=.02)
        box((0, r.fy - .27, r.fz + .06), (.3, .05, .07), "#17151c", r.bd, bevel=.02)
    return r
def bukulkas(loc, yaw=0):
    """Bu Kulkas, jaksa: dua pintu, dasi putih jaksa, magnet, embun beku."""
    r = benda(loc, yaw, "kotak", 1.6, 3.0, "#9fd8e8", lengan="#22222e", kaki="#22222e", sepatu="#22222e", kelopak="#7fbcd0", muka=.76, bulu=True, alis_="#1f3f58")
    box((0, -.37, 1.42), (1.6, .03, .05), "#4f8fa8", r.bd, bevel=0, line=0); box((.6, -.42, 1.05), (.09, .1, .5), "#e9f0f4", r.bd, bevel=.03)
    for q in (-1, 1): prisma([(0, 1.3), (q*.24, .62), (q*.05, .55)], -.46, -.4, "#ffffff", r.bd, .02)
    for x, z, c in ((-.55, .95, "#ff5a5a"), (-.5, .5, "#ffd23f")): ball((x, -.38, z), (.1, .05, .1), c, r.bd, line=.014)
    for i in range(6): cyl((-.65 + i*.26, -.25, 3.0 - .0), .1, .28, "#ffffff", r.bd, r2=.01, rot=(180, 0, 0), bevel=0, line=.016)
    return r
def hakim(loc, yaw=0, palu=True):
    """Bang Jeglek jadi hakim: rambut palsu putih bergulung, kerah putih, palu."""
    r = jeglek(loc, yaw, sit=False, cup=False)
    for q in (-1, 1): [ball((q*.88, -.02, 2.1 - i*.3), (.2, .3, .18), "#ffffff", r.bd, line=.02) for i in range(4)]; ball((q*.42, .0, 2.5), (.42, .4, .2), "#ffffff", r.bd, line=.02)
    if palu: p = empty((0, -.1, .1), r.hR); cyl((0, 0, .3), .05, .7, KAYU, p); cyl((0, 0, .68), .2, .55, KAYU2, p, rot=(0, 90, 0)); r.palu = p
    return r
def sidang():
    """Ruang sidang: panel kayu, tirai, meja hakim tinggi, penonton colokan."""
    ruang("#2f8a7a", "#d9a878", lis=KAYU2); box((0, 2.5, 1.6), (16, .1, 3.2), KAYU, bevel=0); [box((i*1.3, 2.43, 1.7), (.9, .04, 2.2), KAYU2, bevel=.02, line=.014) for i in range(-5, 6)]
    for q in (-1, 1): [ball((q*(2.35 + i*.35), 2.3, 6), (.2, .15, 5), "#c8313f" if i % 2 else "#a82434", line=.02) for i in range(4)]
def mejahakim(X=0):
    box((X, 1.1, 1.35), (3.4, .9, 2.7), KAYU, bevel=.06); box((X, .95, 2.75), (3.7, 1.3, .16), KAYU2, bevel=.05); box((X, .62, 1.5), (1.4, .06, 1.0), KAYU2); prisma([(.13, .42), (-.24, -.04), (-.02, -.04), (-.13, -.42), (.24, .06), (.02, .06)], .5, .56, "#ffd23f", empty((X, 0, 1.5)), .01)
def ketuk(r, ts):
    """Palu diketuk pada detik ts."""
    a, b = (.95, -.8, 1.5), (.85, -1.0, .68); k = [(0, a)]
    for t in ts: k += [(max(.01, t - .16), (.95, -.75, 1.75)), (t, b), (t + .1, (.85, -1.0, .8)), (t + .35, a)]
    K(r.hR, "location", k); K(r.eR, "location", [(t, (1.15, -.4, (z + .8)/2)) for t, (x, y, z) in k]); K(r.palu, "rotation_euler", [(0, (20, 0, 0))] + [q for t in ts for q in ((max(.01, t - .16), (-10, 0, 0)), (t, (85, 0, 0)), (t + .35, (20, 0, 0)))], deg=True)

@adegan(1)      # sidang dibuka
def satu():
    p, b, J = TD("1a", "pak"), TD("1a", "bakar"), T0("1b"); sidang(); mejahakim(1.0); h = hakim((1.0, 1.5, 2.75), -4); ketuk(h, [.12, .5]); pose(h, "L", [(0, "pegang")]); ekspresi(h, [(0, "marah"), (p, "curiga")]); goyang(h, tempo=.7, kuat=2); tatap(h, [(0, "depan"), (p, (24, -24))])
    r = pakterminal((-1.0, -1.7, .84), 5); r.root.scale = (.85,)*3; box((-1.0, -2.4, .3), (2.2, .12, .6), KAYU2); [box((x, -2.4, .62), (.14, .16, 1.24), KAYU2) for x in (-2.1, .1)]; box((-1.0, -2.4, 1.2), (2.4, .2, .12), KAYU)
    ekspresi(r, [(0, "sedih"), (b, "panik")]); bicara(r, [ENV("1b")], big=1.3); goyang(r, tempo=.22, kuat=2.5); pose(r, "LR", [(0, "dada"), (J - .1, "samping")]); tatap(r, [(0, "kiri"), (p, "kanan"), (b, "depan")])
    kam([(0, 10.5, 1.0, 4.2), (p - .35, 10.5, 1.0, 4.2), (p + .15, 18.5, 0, 3.4), (J - .3, 18, 0, 3.4), (J - .26, 12.6, -1.0, 2.65), (DUR(), 12.2, -1.0, 2.7)])

@adegan(2)      # barang bukti: tujuh steker
def dua():
    n, s, J = TD("2a", "tujuh"), TD("2a", "satu"), T0("2b"); sidang(); k = bukulkas((-1.2, .1, .98), 6); r = pakterminal((1.02, -.3, .82), -4); r.root.scale = (.82,)*3
    ekspresi(k, [(0, "sinis"), (n, "marah"), (J, "sinis")]); bicara(k, [ENV("2a")], big=1.2); goyang(k, tempo=.5, kuat=2.5); pose(k, "L", [(0, "pinggang")]); pose(k, "R", [(0, "diam"), (.25, "tunjuk"), (J, "pinggang")]); tatap(k, [(0, "kanan"), (.9, "depan"), (n, "kanan")]);
    ekspresi(r, [(0, "kaget"), (n, "sedih"), (J, "pusing"), (T1("2b"), "sedih")]); bicara(r, [ENV("2b")]); goyang(r, tempo=.3, kuat=4); pose(r, "LR", [(0, "samping"), (J, "pinggang")]); tatap(r, [(0, "kiri"), (n, "atas"), (J - .1, "depan")]); K(r.beban, "rotation_euler", [(i*.3, (0, 5 if i % 2 else -5, 0)) for i in range(int(DUR()/.3) + 2)], deg=True)
    for i, q in enumerate(r.st): t = n - .1 + i*.13; K(q, "scale", [(0, (1,)*3), (t, (1,)*3), (t + .06, (1.45,)*3), (t + .18, (1,)*3)])
    g = empty((.95, -1.6, .32)); muncul(g, n - .15); box((0, 0, 0), (1.7, .1, .6), "#ffd23f", g); angka((0, -.07, 0), [(0, "0")] + [(n - .1 + i*.13, str(i + 1)) for i in range(6)] + [(n + .7, "7 COLOKAN")], .27, "#22222a", g)
    kam([(0, 15, 0, 2.8), (n, 14.5, .1, 2.8), (J - .25, 14.2, .1, 2.8), (J, 12.5, .5, 2.6), (DUR(), 12, .6, 2.6)])

@adegan(3)      # semua listrik berdesakan di satu kabel
def tiga():
    s, u = TD("3a", "semua"), TD("3a", "satu"); box((0, 3, 4), (30, .1, 30), "#1f3f8a", bevel=0, line=0, flat=True, shadow=False); [box((i*.9, 2.9, 4), (.02, .02, 20), "#2c53a8", bevel=0, line=0, flat=True, shadow=False) for i in range(-6, 7)]; [box((0, 2.9, i*.9), (20, .02, .02), "#2c53a8", bevel=0, line=0, flat=True, shadow=False) for i in range(-3, 13)]
    N = (0, .2, 2.05); X = [-1.62 + i*.54 for i in range(7)]; jalur = []
    for i, x in enumerate(X):
        zt = 3.55 + .22*(1 - abs(i - 3)/3); tube([(x, .2, zt), (x*.85, .2, 3.05), (x*.3, .2, 2.45), N], .1, W7[i]); g = empty((x, .1, zt)); box((0, 0, .14), (.36, .36, .34), W7[i], g, bevel=.08); [cyl((q*.08, 0, .4), .035, .2, "#dfe6ea", g, line=.012) for q in (-1, 1)]; jalur.append([Vector(p) for p in ((0, -.35, -.6), (0, -.35, 2.0), (x*.3, -.3, 2.45), (x*.85, -.2, 3.05), (x, -.2, zt))]); muncul(g, .05 + i*.1)
    tube([(0, .2, -2), (0, .2, 0), (0, .2, 2.1)], .44, "#f4f6f2"); m = tube([(0, .19, -2), (0, .19, 0), (0, .19, 2.1)], .46, "#ff6a3a"); K(m, "scale", [(0, (.001,)*3)] + [(u + i*.12, (1,)*3 if i % 2 == 0 or i > 6 else (.001,)*3) for i in range(9)], interp="CONSTANT")
    random.seed(6)
    for i in range(72):      # elektron berdesakan
        e = elektron(s=.2); P = jalur[i % 7]; s0 = -1.4 + i*.1; off = random.uniform(-.24, .24); w = [0, 1.5, 1.85, 2.2, 2.6]; ks = [(s0 + q, (p.x + (off if j < 2 else 0), p.y, p.z)) for j, (q, p) in enumerate(zip(w, P))]
        ks = [(t, v) for t, v in ks if t >= 0] or [(0, (0, 0, -9))]; ks = [(0, (0, 9, -9))] + ks if s0 > 0 and i % 1 == 0 else ks; K(e, "location", ks, interp="LINEAR"); K(e, "scale", [(0, (.001,)*3 if s0 > 0 else (1,)*3)] + ([(s0, (1,)*3)] if s0 > 0 else []) + [(max(.01, s0 + 2.6), (.001,)*3)], interp="CONSTANT")
    r = benda((1.15, -.6, .3), -6, "bulat", 1.15, 1.15, "#ffd91a", lengan="#e0b000", berkaki=False, muka=.52, kelopak="#f0c400"); ball((0, .1, 1.02), (.5, .38, .28), "#ffffff", r.bd); box((0, -.22, .98), (.62, .24, .07), "#ffffff", r.bd, bevel=.03); ekspresi(r, [(0, "kaget"), (s, "panik")]); goyang(r, tempo=.18, kuat=5); pose(r, "LR", [(0, "samping"), (s, "kepala")]); tatap(r, [(0, "kiri"), (s, "depan"), (u, "kiri")])
    q = papan("1 KABEL", (-1.15, -.6, .95), 1.35, .5, "#ff5a4a", "#ffffff", .24); muncul(q, u); a = panah((-.62, -.6, 1.5), -20, u + .1, None, "#ff5a4a", .6)
    kam([(0, 14.5, 0, 2.6), (s - .2, 14.8, 0, 2.5), (u, 14.2, 0, 2.5), (DUR(), 13.8, 0, 2.5)])

def panas(objs, ks):
    """Bahan kamera panas: warna datar yang berubah menurut waktu ks = [(detik, warna)]."""
    m = bpy.data.materials.new("panas"); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); o, e = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeEmission"); m.node_tree.links.new(e.outputs[0], o.inputs[0])
    for t, c in ks: e.inputs[0].default_value = lin(c); e.inputs[0].keyframe_insert("default_value", frame=t*FPS + 1)
    for q in objs: q.data.materials[0] = m
def turunan(o): return [c for c in o.children_recursive if c.type in ("MESH", "CURVE") and len(c.data.materials)]

@adegan(4)      # kamera panas, lalu meleleh
def empat():
    a, l, m, H, J = TD("4a", "sepuluh"), TD("4a", "lewat"), TD("4a", "leleh"), T1("4a") + .05, T0("4b"); ruang("#241a5e", "#1a1448", lis="#352a80"); r = pakterminal((0, 0, .98)); bpy.context.view_layer.update()
    muka = {c for e in r.looks + r.lids for c in ([e] + list(e.children))} | {r.mo}; bd = [c for c in turunan(r.bd) if c not in muka and not any(b in (c.parent, c) for b in r.brows)]; bbn = set(turunan(r.beban)); C = ("#4a3fc0", "#b0389a", "#ff5a2a", "#ffb01a", "#fff6a0")
    big = max((c for c in r.bd.children if c.type == "MESH"), key=lambda c: c.dimensions.x*c.dimensions.z); panas([big], [(0, C[0]), (a, C[1]), (l, C[2]), (m, C[3]), (H, C[4])]); panas([c for c in bd if c in bbn], [(0, C[1]), (a, C[2]), (l, C[3]), (H, C[4])]); panas([c for c in bd if c not in bbn and c is not big and c.type == "MESH"], [(0, "#352a80"), (l, C[1]), (H, C[3])]); panas(r.lids, [(0, "#352a80"), (l, C[1]), (H, C[2])])
    panas([o for o in S.objects if o.type in ("MESH", "CURVE") and len(o.data.materials) and o.data.materials[0] == mat("#5fae8f")], [(0, "#352a80"), (a, C[0]), (l, C[1]), (H, C[2])])
    ekspresi(r, [(0, "biasa"), (a, "curiga"), (l, "kaget"), (m, "panik")]); K(r.bd, "rotation_euler", [(i*.12, (0, (1 + 3*(i*.12 > l))*(1 if i % 2 else -1), 0)) for i in range(int(H/.12))], deg=True); pose(r, "LR", [(0, "samping"), (l, "kepala")]); tatap(r, [(0, "depan"), (a, "atas"), (l, "depan")]); K(r.bd, "scale", [(0, (1,)*3), (l, (1,)*3), (m, (1.05, 1, .95)), (H, (1.2, 1, .74))])
    h = empty((0, -1.8, 2.35))      # bingkai alat ukur
    for x in (-1, 1):
        for z in (-1, 1): box((x*1.3, 0, z*2.0), (.5, .03, .05), "#ffffff", h, bevel=0, line=0, flat=True, shadow=False); box((x*1.53, 0, z*1.8), (.05, .03, .45), "#ffffff", h, bevel=0, line=0, flat=True, shadow=False)
    g = empty((0, -1.8, .62)); box((0, 0, 0), (2.6, .08, .3), "#15131a", g, bevel=.04); [box((-1.03 + i*.516, -.05, 0), (.5, .02, .2), c, g, bevel=0, line=0, flat=True, shadow=False) for i, c in enumerate(C)]; j = empty((0, 0, 0), g); cyl((0, -.1, .3), .13, .24, "#ffffff", j, r2=.01, rot=(180, 0, 0), bevel=0, flat=True, shadow=False); K(j, "location", [(0, (-1.1, 0, 0)), (a, (-.5, 0, 0)), (l, (.1, 0, 0)), (m, (.7, 0, 0)), (H, (1.1, 0, 0))])
    w = papan("10-16 AMPERE", (0, -1.8, 1.12), 1.9, .4, "#ffffff", ukuran=.19); muncul(w, a - .1, l)
    # sesudah: terminal meleleh, warna biasa (x=20)
    X = 20; box((X, 2.6, 4), (12, .1, 14), "#ffb98a", bevel=0, line=0); box((X, -3, -.06), (12, 11, .12), "#c98b5e", bevel=0); box((X, 2.5, .14), (12, .1, .28), KAYU2); q = pakterminal((X, -.1, .98), 0, leleh=True); q.root.scale = (1.12, 1, .84); q.beban.rotation_euler = (0, math.radians(14), 0); ball((X, -.2, .02), (1.5, .8, .1), "#f4f6f2"); ball((X + 1.1, -.6, .02), (.5, .35, .07), "#f4f6f2")
    ekspresi(q, [(0, "kaget"), (J, "pusing"), (T1("4b"), "sedih")]); bicara(q, [ENV("4b")], big=1.2); K(q.bd, "rotation_euler", [(i*.45, (0, 6 if i % 2 else -6, 0)) for i in range(int(DUR()/.45) + 2)], deg=True); e = empty((0, 0, 3.0), q.bd); steam(e, .3, 3, 2, DUR() + 1); pose(q, "LR", [(0, "samping")]); tatap(q, [(0, "depan"), (H + .3, "atas"), (J, "depan")])
    kam([(0, 16, 0, 3.05), (l, 15.5, 0, 3.1), (H - .02, 15, 0, 3.0)] + guncang(H + .02, X, 2.7, 14.5, .18, 9) + [(J, 14.2, X, 2.7), (DUR(), 13.6, X, 2.75)])

@adegan(5)      # siapa yang numpuk?
def lima():
    B, m, J = T0("5b"), TD("5b", "mas"), T0("5c"); sidang(); mejahakim(); h = hakim((0, 1.5, 2.75)); ketuk(h, [.12]); pose(h, "L", [(0, "pegang")]); ekspresi(h, [(0, "curiga"), (B, "marah")]); bicara(h, [ENV("5a")]); goyang(h, tempo=.6, kuat=2); tatap(h, [(0, "kiri"), (.6, "kanan"), (1.1, "depan"), (B + .2, (20, 0))])
    X = 20; box((X, 2.6, 4), (12, .1, 14), KAYU, bevel=0, line=0); [box((X + i*1.3, 2.5, 3), (.9, .04, 5), KAYU2, bevel=.02, line=.014) for i in range(-4, 5)]; box((X, -3, -.06), (12, 11, .12), "#d9a878", bevel=0)
    prisma([(-.5, 9), (.5, 9), (1.5, .0), (-1.5, .0)], 2.38, 2.42, "#d08a55", empty((X, 0, 0)), 0, line=0, flat=True, shadow=False); cyl((X, -.2, .01), 1.4, .03, "#ffe9b8", line=0, flat=True, shadow=False)
    v = orang((X, -.2, 0)); ekspresi(v, [(0, "senang"), (m + .15, "kaget"), (J + .5, "sedih"), (T1("5c") - .3, "senang")]); bicara(v, [ENV("5c")]); goyang(v, kuat=2); pose(v, "R", [(0, "samping"), (J, "angkat"), (J + 1.2, "samping")]); pose(v, "L", [(0, "depan"), (m, "dada")]); tatap(v, [(0, "atas"), (m, "kiri"), (m + .4, "kanan"), (J - .1, "depan")]); c = empty((0, -.1, 0), v.hL); steker((0, 0, 0), "#ff5a5a", c)
    # kepala-kepala di pinggir yang menoleh
    k = bukulkas((X - 1.75, .9, .5), 24); r = pakterminal((X + 1.65, .7, .7), -24, beban=False)
    for q, a in ((k, "kanan"), (r, "kiri")): ekspresi(q, [(0, "biasa"), (m - .1, "marah")]); tatap(q, [(0, "depan"), (m - .1, a)]); goyang(q, tempo=.8, kuat=1.5)
    kam([(0, 11.5, 0, 4.1), (B - .1, 10.8, 0, 4.15), (B - .06, 15.5, X, 2.3), (m, 14.5, X, 2.3), (J - .1, 13, X, 2.2), (J + .15, 9.6, X, 2.2), (DUR(), 9.2, X, 2.2)])

@adegan(6)      # putusan: beban terlempar
def enam():
    b = TD("6a", "bebas"); t0 = T0("6a"); sidang(); mejahakim(1.0); h = hakim((1.0, 1.5, 2.75), -4); ketuk(h, [t0 - .2]); pose(h, "L", [(0, "pegang"), (b + .4, "angkat")]); ekspresi(h, [(0, "marah"), (b, "senang"), (b + 1.2, "marah")]); bicara(h, [ENV("6a")]); goyang(h, tempo=.5, kuat=3)
    r = pakterminal((-1.05, -1.7, .84), 5); r.root.scale = (.85,)*3; ekspresi(r, [(0, "sedih"), (b, "kaget"), (b + .5, "senang")]); goyang(r, tempo=.3, kuat=4); pose(r, "LR", [(0, "dada"), (b, "angkat")]); lompat(r, [b + .1, b + .7, b + 1.3, b + 1.9], .3); tatap(r, [(0, "atas"), (b + .3, "depan")])
    for i, q in enumerate(r.st + [c for c in r.beban.children if c not in r.st]): x, y, z = q.location; d = (i - 3)*.9; K(q, "location", [(0, (x, y, z)), (b, (x, y, z)), (b + .25, (x + d, y - .5, z + 1.6)), (b + .8, (x + d*3.2, y - 1, z - 5))]); K(q, "scale", [(0, (1,)*3), (b + .8, (.001,)*3)], interp="CONSTANT")
    random.seed(9)
    for i in range(36): o = box((0, 0, 0), (.14, .03, .1), W7[i % 7], bevel=0, line=.01, flat=True, shadow=False); a, q = random.uniform(-2.2, 2.2), random.random()*.9; K(o, "location", [(0, (a, -2.6, 9)), (b + q, (a, -2.6, 7.6)), (b + q + 2.8, (a + random.uniform(-.5, .5), -2.6, .05))], interp="LINEAR"); K(o, "rotation_euler", [(b, (0, 0, 0)), (b + 4, (9, 14 + i, 5))], interp="LINEAR")
    kam([(0, 11.5, 1.0, 4.1), (b - .15, 11.5, 1.0, 4.1), (b + .2, 18.8, 0, 3.45), (DUR(), 18, 0, 3.45)])

@adegan(7)      # tiga saran
def tujuh():
    j, a, d, k, t = (TD("7a", n) for n in ("jangan", "alat", "dinding", "kurang", "tambah"))
    # A: terminal ke terminal = silang
    ruang("#ffe08a", "#e0b070", lis=KAYU2, pola="garis"); meja((0, 0, 0), 3.8, 1.3, 1.6); terminal((-.55, -.3, 1.3), 4, None, "#ffffff"); g = empty((.62, -.3, 2.2)); terminal((0, 0, 0), 3, g, "#ffd9a8"); K(g, "location", [(0, (.62, -.3, 2.7)), (j, (.6, -.3, 2.35)), (j + .4, (.6, -.3, 2.15)), (a, (.6, -.3, 2.3))]); tube([(.95, 0, 0), (1.25, -.1, -.3), (.6, -.15, -.5), (-.2, -.1, -.35)], .05, "#ffd9a8", g); sp = empty((-.24, -.1, -.6), g); box((0, 0, 0), (.32, .32, .3), "#ffd9a8", sp, bevel=.07); [cyl((q*.08, 0, -.22), .035, .18, "#8c94a0", sp, line=.012) for q in (-1, 1)]; tanda("x", (.1, -1.2, 3.1), j + .15, None, 1.1)
    # B: teko listrik langsung ke dinding
    X = 20; box((X, 2.6, 4), (12, .1, 14), "#a9d8e6", bevel=0, line=0); box((X, -3, -.06), (12, 11, .12), "#e9d3a4", bevel=0); box((X, 2.5, .14), (12, .1, .28), KAYU); meja((X - .75, .3, 0), 2.0, 1.2, 1.2); stopkontak((X + 1.05, 2.45, 2.9), 1.0)
    e = empty((X - .7, .1, 1.2)); cyl((0, 0, .55), .62, 1.1, "#ff5a5a", e, r2=.45, bevel=.06); cyl((0, 0, 1.14), .4, .1, "#22222a", e); ball((0, 0, 1.25), (.1, .1, .1), "#22222a", e); tube([(-.5, 0, .95), (-.95, 0, .9), (-.95, 0, .35), (-.6, 0, .25)], .08, "#22222a", e); prisma([(.4, .95), (.85, 1.1), (.5, .6)], -.15, .15, "#ff5a5a", e, .04); lo, li, br = eyes(e, (-.2, .2), -.56, .68, .16, "#c93a3a", bw=.24); R = Rig(looks=lo, lids=li, brows=br, half=-38, wide=-68); ekspresi(R, [(0, "biasa"), (d, "senang")]); tatap(R, [(0, "kanan"), (d + .3, "depan")]); ball((0, -.56, .32), (.13, .05, .09), "#5a1620", e, line=.018); st = empty((0, 0, 1.3), e); steam(st, 0, 2, 1.6, DUR() + 1)
    c = empty((0, 0, 0)); box((0, 0, 0), (.34, .4, .34), "#22222a", c, bevel=.08); K(c, "location", [(0, (X + .7, .4, 1.9)), (a, (X + .7, .4, 1.9)), (d - .05, (X + 1.0, 1.6, 2.85)), (d + .05, (X + 1.05, 2.15, 2.9))]); kabel([(X - .2, .3, 1.5), (X + .3, .9, 1.55), (X + .9, 1.9, 2.0), (X + 1.05, 2.2, 2.75)], "#22222a", .05); tanda("ok", (X + 1.0, .3, 2.0), d + .1, None, .95)
    # C: teknisi menambah stopkontak
    X = 40; box((X, 2.6, 4), (12, .1, 14), "#c9b8f0", bevel=0, line=0); box((X, -3, -.06), (12, 11, .12), "#e0c49a", bevel=0); box((X, 2.5, .14), (12, .1, .28), KAYU2); o = orang((X - .85, -.2, 0), 6, baju="#2f7fe0", celana="#27407a", sandal="#22222a"); ball((0, .02, .72), (.6, .54, .4), "#ffd23f", o.hd); box((0, -.42, .68), (.8, .4, .07), "#ffd23f", o.hd, bevel=.03); o.hair.scale = (.001,)*3
    ekspresi(o, [(0, "senang")]); goyang(o, kuat=2.5, tempo=.4); pose(o, "L", [(0, "pinggang")]); pose(o, "R", [(0, "samping"), (t - .2, "tunjuk"), (t + 1.1, "jempol")]); tatap(o, [(0, "depan"), (t - .2, "kanan"), (t + .9, "depan")]); [muncul(stopkontak((X + .95, 2.4, 3.25 - i*.85), .85), t + i*.22) for i in range(3)]; w = papan("TEKNISI", (X - .85, -1.3, .4), 1.6, .5, "#2f7fe0", "#ffffff", .28); muncul(w, k + .5)
    kam([(0, 13.5, 0, 2.1), (a - .24, 12.6, 0, 2.1), (a - .2, 13, 20.05, 2.2), (k - .24, 12.2, 20.05, 2.2), (k - .2, 13.2, 40, 2.3), (DUR(), 12.4, 40, 2.3)])

@adegan(8)      # liburan di pantai, Bang Jeglek bawa kipas
def delapan():
    J, L = T0("8b"), T0("8c"); luar(langit="#7fdcf0", tanah="#f7dfa0", kota=False); box((0, 7, .7), (40, .3, 1.8), "#2f9fd8", bevel=0); [ball((i*1.1, 6.7, 1.6), (.6, .1, .12), "#ffffff", line=.014, shadow=False) for i in range(-5, 6)]
    tube([(-2.3, 2.5, 0), (-2.1, 2.5, 2.2), (-1.7, 2.5, 4.0)], .16, KAYU); [ball((-1.7 + .7*math.cos(math.radians(g)), 2.4, 4.05 + .4*math.sin(math.radians(g))), (.75, .15, .2), "#3faf5f", rot=(0, -g, 0)) for g in (-20, 25, 80, 140, 200)]
    r = pakterminal((-.95, -.3, .98), 4, beban=False, kaca=True); x, y, z = r.root.location; g = empty((0, -.18, .1), r.hR); cyl((0, 0, .12), .17, .4, "#ffb02e", g, r2=.22); tube([(.05, 0, .3), (.14, 0, .7)], .03, "#ff5a5a", g, line=.012); prisma([(-.85, 2.25), (.85, 2.25), (.45, 2.35), (.3, 2.75), (-.3, 2.75), (-.45, 2.35)], -.3, .4, "#e9c46a", r.bd, .06)
    lepas_ = J + .9; ekspresi(r, [(0, "senang")]); bicara(r, [ENV("8a"), ENV("8c")], big=1.3); goyang(r, tempo=.4, kuat=4); pose(r, "R", [(0, "angkat"), (L, "samping")]); pose(r, "L", [(0, "pinggang"), (L - .1, "depan")]); lompat(r, [.3, .9, L, L + .4, L + .8], .3)
    h = hakim((1.3, .1, .98), -8, palu=False); masuk(h, J - .3, 4, .4); ekspresi(h, [(0, "ngantuk"), (L, "kaget")]); bicara(h, [ENV("8b")]); goyang(h, tempo=.6, kuat=2); pose(h, "L", [(0, "pegang"), (J + .3, "depan"), (L + .2, "pegang")]); pose(h, "R", [(0, "samping")]); tatap(h, [(0, "kiri"), (T1("8b"), "depan")]); steker((0, -.15, .05), "#4aa8e8", h.hL)
    f = empty((0, -.25, -.2), h.hR); q = [tube([(.45*math.cos(i*math.pi/10), 0, .45*math.sin(i*math.pi/10)) for i in range(21)], .05, "#4aa8e8", f), cyl((0, .1, -.62), .22, .1, "#4aa8e8", f), cyl((0, .1, -.45), .05, .35, "#4aa8e8", f)]; [ball((.2*math.cos(a), .02, .2*math.sin(a)), (.2, .03, .12), "#9fd8ff", f, rot=(0, -math.degrees(a), 0), line=.014) for a in (0, 2.09, 4.19)]
    kam([(0, 12.5, -.8, 2.3), (J - .35, 11.8, -.8, 2.3), (J + .05, 16.4, .35, 2.4), (L - .1, 16, .35, 2.4), (DUR(), 15.6, .35, 2.4)])

jalan()

