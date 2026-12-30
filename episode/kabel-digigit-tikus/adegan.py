import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
import bmesh
EKS.update(senang=(-54, .09, 6), marah=(-30, -.02, -22), curiga=(-28, .02, -12), sinis=(-16, .03, -10), sedih=(-28, .04, 26), ngantuk=(-4, 0, 8))
RATA = dict(line=0, flat=True, shadow=False)
# dunia hitam putih; hanya bukti yang berwarna: tembaga jingga, listrik dan keju kuning, bibir plester dan api merah
G0, G1, G2, G3, G4, G5, PUTIH = "#15171d", "#272a33", "#444955", "#6d7380", "#9aa1ad", "#cdd2da", "#f4f6f8"
TEMBAGA, KUNING, MERAH = "#ff8a3a", "#ffd23f", "#e5203a"

def lempeng(pts, y0, y1, warna, parent=None, **k):
    """Lempeng dari titik (x, z), tebal dari y0 (depan) ke y1."""
    me = bpy.data.meshes.new("p"); b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; Z = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
    b.faces.new(A); b.faces.new(Z[::-1]); [b.faces.new((A[i], Z[i], Z[(i+1) % n], A[(i+1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); o = bpy.data.objects.new("p", me); S.collection.objects.link(o); return finish(o, warna, parent, smooth=False, **k)
def saklar(o, ks): K(o, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in ks], interp="CONSTANT")
def oval(loc, r, h, warna, p, r2=None, f=.72, **k): o = cyl(loc, r, h, warna, p, r2=r2, **k); o.data.transform(Matrix.Diagonal((1, f, 1, 1))); return o
def lingkar(R, r, warna, p, y=0, z=0, **k): return tube([(R*math.cos(i*math.pi/16), y, z + R*math.sin(i*math.pi/16)) for i in range(33)], r, warna, p, **k)
def bintang(loc, R, warna, p=None, n=9): return lempeng([((R if i % 2 else R*.55)*math.cos(i*math.pi/n), (R if i % 2 else R*.55)*math.sin(i*math.pi/n)) for i in range(2*n)], 0, .04, warna, empty(loc, p), line=.02)

def tespen(loc, yaw=0, s=1.0, nyala=((0, 0),)):
    """Detektif Tespen: gagang obeng tes, topi fedora, mantel, jendela lampu neon di dada (nyala = [(detik, 1/0)])."""
    r = benda(loc, yaw, "tabung", 1.35, 2.4, G5, lengan=G3, kaki=G2, sepatu=G0, kelopak="#a9b0bb", alis_=G0, pipi=None, muka=.7); b = r.bd
    oval((0, .06, .46), .8, .96, G3, b, r2=.72, f=.68, bevel=.06); [lempeng([(q*.02, .5), (q*.62, 1.14), (q*.7, .8), (q*.3, .28)], r.fy - .14, r.fy - .04, G2, b, line=.018) for q in (-1, 1)]
    box((0, r.fy - .1, .52), (.3, .06, .5), G0, b, bevel=.03, line=.016); g = empty((0, r.fy - .14, .52), b); box((0, 0, 0), (.2, .05, .4), "#ff7a1a", g, bevel=.03, **RATA); saklar(g, nyala)
    oval((0, -.02, 2.3), 1.0, .08, G1, b, f=.8); oval((0, .06, 2.6), .66, .56, G1, b, r2=.52, f=.72, bevel=.08); oval((0, .06, 2.42), .69, .16, PUTIH, b, f=.72)
    cyl((0, 0, -.25), .1, .5, G4, r.root); box((0, 0, -.52), (.22, .07, .16), G4, r.root, bevel=.01)
    r.root.scale = (s,)*3; return r
def kaca(r):
    """Kaca pembesar di tangan kiri layar; di depan mata terlihat mata raksasa."""
    e = empty((0, -.12, .1), r.hL); cyl((0, 0, -.02), .055, .3, G0, e); lingkar(.36, .06, G1, e, z=.46, line=.02); cyl((0, .02, .46), .34, .03, PUTIH, e, rot=(90, 0, 0), **RATA); ball((-.04, -.03, .44), (.17, .03, .17), G0, e, **RATA); ball((.04, -.07, .52), (.05, .02, .05), PUTIH, e, **RATA); return e
def tikus(loc, yaw=0, s=1.0):
    """Tikus: telinga besar, moncong, dua gigi panjang, kumis, ekor."""
    r = benda(loc, yaw, "bulat", 1.5, 1.8, "#a7adb9", lengan="#a7adb9", kaki="#a7adb9", sepatu=G3, tangan=G5, kelopak="#8b919e", alis_=G1, pipi=None, muka=.6); b = r.bd
    for q in (-1, 1): ball((q*.62, .12, 1.78), (.44, .12, .44), "#a7adb9", b); ball((q*.62, .02, 1.78), (.29, .06, .29), "#e0b9bf", b, line=0); [tube([(q*.24, r.fy - .3, .84 - k*.07), (q*.86, r.fy - .22, .92 - k*.14)], .012, G0, b, line=0) for k in range(3)]
    ball((0, r.fy - .1, .8), (.3, .26, .17), G5, b, line=.02); ball((0, r.fy - .37, .88), (.1, .08, .08), G0, b, line=0)
    for q in (-1, 1): box((q*.085, r.fy - .2, .58), (.15, .06, .26), PUTIH, b, bevel=.02, line=.014)
    tube([(.3, .4, .2), (1.0, .7, .0), (1.25, .7, .6), (1.0, .7, 1.0)], .06, "#e0b9bf", b)
    r.root.scale = (s,)*3; return r
def plester(loc, yaw=0, s=1.0):
    """Nona Plester: gulungan isolasi hitam, bibir merah, topi kecil, sarung tangan merah, ujung pita melambai."""
    r = benda(loc, yaw, "bulat", 1.5, 1.95, "#ece7e0", lengan="#30333d", kaki="#30333d", sepatu=MERAH, tangan=MERAH, kelopak="#b79aa8", alis_=G0, pipi="#f0a0a8", bulu=True, muka=.56); b = r.bd
    lingkar(.95, .27, "#30333d", b, y=.1, z=.98); [lingkar(q, .014, G3, b, y=-.17, z=.98, line=0) for q in (.88, 1.0)]
    ball((0, r.fy - .055, r.fz - .5), (.27, .05, .2), MERAH, b, line=.018)
    c = empty((.42, -.02, 2.24), b, (0, 18, 0)); cyl((0, 0, 0), .36, .22, G0, c); cyl((0, 0, -.1), .48, .05, G0, c); ball((.2, -.1, .32), (.09, .06, .34), MERAH, c, rot=(0, 22, 0), line=.016)
    p = empty((-1.12, .1, .7), b); lempeng([(-.12, 0), (.12, 0), (.1, -.5), (.02, -1.0), (-.22, -1.0), (-.16, -.5)], -.03, .03, "#30333d", p, line=.018); K(p, "rotation_euler", [(i*.4, (0, 12 if i % 2 else -6, 0)) for i in range(int(DUR()/.4) + 2)], deg=True)
    r.sx = 1.12; r.root.scale = (s,)*3; return r
def keju(loc, s=1.0, parent=None):
    e = empty(loc, parent); e.scale = (s,)*3; lempeng([(-.6, -.3), (.6, -.3), (.6, .3), (-.6, -.02)], -.22, .22, KUNING, e); [ball((x, -.23, z), (q, .03, q), "#e09a10", e, line=0) for x, z, q in ((.32, .02, .1), (-.02, -.14, .08), (.12, .02, .06), (.45, -.18, .06))]; return e
def tirai(x, z=3.0, w=3.6, h=2.6, terang=PUTIH):
    """Jendela dengan tirai bilah: ciri khas film detektif."""
    box((x, 2.5, z), (w + .3, .1, h + .3), G0, bevel=.02); box((x, 2.43, z), (w, .04, h), terang, bevel=0, **RATA); [box((x, 2.38, z - h/2 + .14 + i*.29), (w, .05, .15), G2, bevel=0, line=0) for i in range(int(h/.29))]
def hujan(x=0, n=46):
    random.seed(8)
    for i in range(n): e = empty(); v = random.uniform(-3, 0); box((x + random.uniform(-3, 3), random.uniform(-2.6, 2.5), 0), (.018, .018, .42), G5, e, bevel=0, rot=(0, 8, 0), **RATA); K(e, "location", [q for j in range(int(DUR()/.7) + 2) for q in ((max(0, j*.7 + v/9 + .34), (0, 0, 7.5)), (max(0, j*.7 + v/9 + .34) + .66, (0, 0, -.5)))], interp="LINEAR")
def jam(x, z=.42, y=-1.9, t="JAM 02.00"): return papan(t, (x, y, z), 2.3, .6, G0, PUTIH, .34)

@adegan(1)      # gang hujan, rumah berasap
def satu():
    g, b, J, D = TD("1a", "gosong"), TD("1a", "bakar"), T0("1b"), DUR()
    box((0, 9, 6), (40, .1, 40), G2, bevel=0, **RATA); box((0, 0, -.3), (30, 18, .6), G3, bevel=0); ball((-1.5, 8.6, 7.3), (1.0, .05, 1.0), PUTIH, **RATA)
    for i in range(-4, 5): h = 2.2 + .7*((i*5) % 3); box((i*1.5, 7, h/2), (1.4, .5, h), G1, bevel=0, **RATA); lempeng([(i*1.5 - .9, h), (i*1.5 + .9, h), (i*1.5, h + .8)], 6.7, 7, G1, **RATA)
    box((.2, 3.2, 1.35), (3.5, 1, 2.7), G4); lempeng([(-1.95, 2.65), (2.35, 2.65), (.2, 4.4)], 2.4, 3.9, G1); box((.95, 2.66, 1.4), (.9, .06, .9), G0); box((-.55, 2.66, .95), (.85, .06, 1.9), G2)
    cyl((.2, 2.36, 3.2), .34, .08, G0, rot=(90, 0, 0)); o = empty((.2, 2.3, 3.2)); cyl((0, 0, 0), .27, .04, "#ff5a1c", o, rot=(90, 0, 0), **RATA); K(o, "scale", [(0, (.4,)*3), (g, (.4,)*3)] + [(g + .15 + i*.12, (1.0 if i % 2 else .7,)*3) for i in range(int((D - g)/.12))])
    for i, x in enumerate((-.3, .25, .8)): e = empty((x, 2.5, 3.9 - abs(x - .2)*.6)); steam(e, 0, 3, 2.4, D + 1, 0)
    for i in range(9):      # gumpalan asap naik
        e = empty(); a = ball((0, 0, 0), (.34, .1, .3), G5, e, line=.02, shadow=False); s0 = i*.55; K(e, "location", [(s0, (.2, 2.2, 4.2)), (s0 + 2.4, (.2 + (.9 if i % 2 else -.7), 2.2, 7.6))], interp="LINEAR"); K(e, "scale", [(0, (.001,)*3), (s0 + .01, (.2,)*3), (s0 + 1.2, (1.1,)*3), (s0 + 2.4, (.001,)*3)])
    hujan(); jam(0)
    r = tespen((-1.05, -.4, .8), 10, .82, [(0, 0), (g, 1), (g + .12, 0), (g + .24, 1)]); ekspresi(r, [(0, "curiga"), (g, "kaget"), (b + .5, "marah")]); bicara(r, [ENV("1a")]); goyang(r, kuat=2, tempo=.6); tatap(r, [(0, "depan"), (g, (-18, 22)), (J, "kanan")]); pose(r, "L", [(0, "pinggang")]); pose(r, "R", [(0, "samping"), (g + .1, "dada"), (b, "tunjuk")])
    v = orang((1.1, -.6, 0), -8, baju=PUTIH, celana=G2, kulit="#a3a8b3", sandal=G1); masuk(v, J - .4, 4, .45); ekspresi(v, [(0, "panik")]); bicara(v, [ENV("1b")], big=1.3); goyang(v, kuat=5, tempo=.18); pose(v, "LR", [(0, "angkat"), (J + .8, "kepala")]); tatap(v, [(0, "kiri"), (J + .7, "depan")])
    kam([(0, 12.5, .1, 3.0), (g, 15.0, 0, 2.6), (b, 15.4, 0, 2.55)] + guncang(b, 0, 2.55, 15.4, .1) + [(J - .3, 15, 0, 2.5), (J + .15, 14.2, .05, 2.4), (D, 13.8, .08, 2.4)])

def robek(p, L=2.2, r=.2):
    """Kabel tergigit: selubung abu, bagian tengah robek memperlihatkan dua tembaga."""
    for q in (-1, 1):
        tube([(q*L, 0, .08), (q*L*.6, 0, 0), (q*.42, 0, 0)], r, G5, p); [cyl((q*(.36 - .05*k), 0, (k - 1)*r*.55), .06, .16, G5, p, r2=.005, rot=(0, -q*90, 0), bevel=0, line=.012) for k in range(3)]
        for k in range(2): ball((q*(.62 + .24*k), -r*.8, r*.6), (.08, .08, .09), G1, p, line=0)
    for z in (-.08, .08): tube([(-.5, -.02, z), (0, -.05, z*1.5), (.5, -.02, z)], .055, TEMBAGA, p, line=.018)

@adegan(2)      # TKP di plafon
def dua():
    k, b, D = TD("2a", "korban"), TD("2a", "robek"), DUR()
    box((0, 3, 4), (16, .1, 14), G2, bevel=0, line=0); box((0, -2, -.1), (16, 10, .2), G4, bevel=0); [box((i*.9, -2, .005), (.03, 10, .01), G2, bevel=0, line=0) for i in range(-7, 8)]
    for q in (-1, 1): box((q*2.6, 2.3, 3.6), (.34, .3, 8), G3, rot=(0, -q*38, 0)); box((q*2.9, 1.9, 2.8), (.2, .2, 8), G1, rot=(0, -q*38, 0))
    box((0, 2.4, 2.35), (12, .3, .3), G3); box((.75, 1.2, 1.55), (3.7, .12, 2.1), G1, bevel=.04)
    o = empty((.75, .95, 1.55)); lingkar(.62, .035, PUTIH, o, z=0, **RATA); [tube([(q*.55, 0, .3), (q*1.1, 0, .34), (q*1.62, 0, .42), (q*1.66, 0, -.18), (q*1.1, 0, -.28), (q*.55, 0, -.28)], .03, PUTIH, o, **RATA) for q in (-1, 1)]
    c = empty((.75, .7, 1.55)); robek(c, 1.55); K(c, "scale", [(0, (1,)*3), (b, (1,)*3), (b + .1, (1.18,)*3), (b + .25, (1,)*3)])
    w = papan("KORBAN", (.95, .5, 2.45), 1.5, .44, KUNING, G0, .26); muncul(w, k)
    w = papan("BUKTI 1", (1.55, -.3, .3), .95, .42, PUTIH, G0, .2); muncul(w, k + .5)
    for q, z in ((1, .02),): t = empty((0, -1.7, .12), None, (0, -3, 0)); box((0, 0, z), (9, .04, .34), KUNING, t, bevel=0); [text("GARIS TESPEN", (i*2.3, -.04, z), .2, G0, t) for i in (-1, 0, 1)]
    r = tespen((-1.05, -.2, .84), 12, .86, [(0, 0), (k, 1), (k + .1, 0), (k + .2, 1)]); kaca(r); ekspresi(r, [(0, "sinis"), (k, "curiga"), (b, "kaget")]); goyang(r, kuat=2.5, tempo=.5); tatap(r, [(0, "depan"), (k - .1, "kanan")]); bicara(r, [ENV("2a")]); pose(r, "L", [(0, "muka"), (k - .1, "samping")]); pose(r, "R", [(0, "pinggang"), (k, ((.42, -.25, -.1), (.55, -.5, .15))), (b, "pinggang")])
    kam([(0, 9.4, -1.0, 2.35), (k - .15, 9.8, -.95, 2.35), (k + .25, 14.4, 0, 2.3), (b - .1, 13.8, .1, 2.25), (b + .2, 9.2, .55, 1.9), (D, 8.8, .62, 1.85)])

@adegan(3)      # foto tersangka
def tiga():
    t, c, J, a, D = TD("3a", "tikus"), TD("3a", "cocok"), T0("3b"), TD("3b", "asah"), DUR()
    box((0, 2, 4), (16, .1, 14), G5, bevel=0, line=0); box((0, -2, -.1), (16, 9, .2), G3, bevel=0)
    for i in range(1, 12): box((0, 1.93, i*.5), (16, .02, .035 if i % 2 else .07), G4, bevel=0, line=0); text(f"{i*2} CM", (-1.75, 1.9, i*.5 + .13), .17, G2) if i % 2 == 0 else None
    r = tikus((0, 0, .95), 0, 1.0); ekspresi(r, [(0, "kaget"), (t + .5, "curiga"), (c, "panik"), (J, "sedih"), (a, "marah")]); bicara(r, [ENV("3b")], big=1.4); goyang(r, kuat=3, tempo=.24); tatap(r, [(0, "depan"), (t + .4, "kiri"), (c, "kanan"), (J - .1, "depan")])
    P = empty((0, -.95, .06), r.bd); box((0, 0, 0), (1.25, .07, .46), G0, P, bevel=.03); text("TIKUS", (0, -.05, 0), .29, PUTIH, P); K(P, "location", [(0, (0, -.95, .06)), (J - .1, (0, -.95, .06)), (J + .15, (0, -.95, -1.6))]); pose(r, "LR", [(0, ((.1, -.5, -.5), (-.12, -.9, -.6))), (J - .1, "samping"), (a - .15, "muka")])
    k = empty((1.28, -.9, 3.47), None, (0, 6, 0)); box((0, 0, 0), (1.15, .05, .95), PUTIH, k, bevel=.02); box((0, -.04, .05), (.95, .05, .26), G4, k, bevel=.02, line=.014); [ball((q*.1, -.07, .15), (.075, .03, .1), G0, k, line=0) for q in (-1, 1)]; text("BUKTI 2", (0, -.04, -.32), .17, G0, k); muncul(k, c - .35, J - .1)
    tanda("ok", (1.7, -1.2, 3.62), c, J - .1, .6)
    e = empty((0, -.12, .12), r.hR); box((0, 0, .28), (.1, .05, .7), KUNING, e, bevel=.02, line=.014); muncul(e, J + .1); K(e, "rotation_euler", [(0, (0, -20, 0))] + [(a + i*.09, (0, -30 if i % 2 else 5, 0)) for i in range(int((D - a)/.09))], deg=True)
    kam([(0, 11.5, 0, 2.15), (t, 13.4, 0, 2.4), (J - .1, 13.2, .05, 2.4), (J + .2, 10, 0, 2.15), (D, 9.4, 0, 2.15)])

@adegan(4)      # dalam kabel robek: dua tembaga bersentuhan
def empat():
    d, s, k, J, D = TD("4a", "dua"), TD("4a", "sentuh"), TD("4a", "korslet"), T0("4b"), DUR()
    box((0, 4, 4), (30, .1, 30), G1, bevel=0, **RATA); [box((0, 3.9, i*.9 - 2), (20, .02, .03), G2, bevel=0, **RATA) for i in range(14)]
    for q in (-1, 1):      # selubung luar robek di kiri dan kanan
        lempeng([(q*4, 4.0), (q*1.75, 4.0), (q*1.45, 3.75), (q*1.7, 3.6), (q*1.4, 3.35), (q*1.7, 3.15), (q*4, 3.15)], .5, .9, G3); lempeng([(q*4, 2.3), (q*1.7, 2.3), (q*1.4, 2.1), (q*1.7, 1.9), (q*1.45, 1.75), (q*1.75, 1.5), (q*4, 1.5)], .5, .9, G3)
    M = []
    for z0, z1, w in ((3.5, 2.88, G5), (2.0, 2.64, G4)):
        h = [empty((-3.2, 0, z0)), empty((-1.0, 0, z0)), empty((0, 0, z0)), empty((1.0, 0, z0)), empty((3.2, 0, z0))]; tube([e.location.copy() for e in h], .17, TEMBAGA, hooks=h); K(h[2], "location", [(0, (0, 0, z0)), (d, (0, 0, z0)), (s, (0, 0, z0 + (z1 - z0)*.45)), (k, (0, 0, z1)), (k + .2, (0, 0, z1 + (.04 if z0 > 3 else -.04))), (k + .35, (0, 0, z1))])
        for q in (-1, 1): tube([(q*3.4, 0, z0), (q*1.3, 0, z0)], .25, w, smooth=False)
        for i in range(12):      # elektron lewat
            e = elektron(s=.13); s0 = i*.42 - 1.6; a = 1 if z0 > 3 else -1; sag = lambda t: 0 if t < d else .45*(t - d)/(s - d) if t < s else .45 + .55*min(1, (t - s)/(k - s)); xx = lambda t: a*(-2.4 + 4.8*(t - s0)/2.2); f = lambda t: (xx(t), -.25, z0 + (z1 - z0)*sag(t)*(.5 + .5*math.cos(math.pi*xx(t)) if abs(xx(t)) < 1 else 0)); jl = lambda u, v: [(u + (v - u)*j/14, f(u + (v - u)*j/14)) for j in range(15)]
            if s0 + 2.2 > k: ks = jl(max(0, s0), max(k, s0 + .02)); ks += [(max(k, s0 + .02) + .3, (0, -.35, 2.77)), (max(k, s0 + .02) + .7, (a*2.6, -.3, 5.5 - z0))]
            else: ks = jl(max(0, s0), s0 + 2.2)
            K(e, "location", ks, interp="LINEAR"); K(e, "scale", [(0, (1,)*3 if s0 <= 0 else (.001,)*3)] + ([(s0, (1,)*3)] if s0 > 0 else []) + [(ks[-1][0], (.001,)*3)], interp="CONSTANT")
    for t, z in (("1", 3.5), ("2", 2.0)): e = papan(t, (0, -.5, z + (-.5 if t == "1" else -.6)), .5, .46, PUTIH, G0, .3); muncul(e, d + .1*int(t), s)
    b = empty((0, -.5, 2.77)); bintang((0, 0, 0), 1.35, "#ff5a2a", b); bintang((0, -.08, 0), .9, KUNING, b); bintang((0, -.16, 0), .45, PUTIH, b); muncul(b, k, J - .1); [petir(None, (x, -.8, z), q, 1.5, D, i, lo=k) for i, (x, z, q) in enumerate(((-1.35, 3.0, 60), (1.35, 2.6, 70), (-1.5, 1.2, 20), (1.5, 1.0, -20)))]
    e = benda((0, -1.4, .15), 0, "bulat", 1.45, 1.45, "#ffd91a", lengan="#e0b000", kaki="#e0b000", muka=.5, kelopak="#f0c400"); ball((0, .1, 1.32), (.58, .44, .34), PUTIH, e.bd); box((0, -.28, 1.25), (.78, .3, .08), PUTIH, e.bd, bevel=.03); K(e.root, "location", [(0, (0, -1.4, -3.6)), (J - .35, (0, -1.4, -3.6)), (J - .08, (0, -1.4, .75)), (J + .08, (0, -1.4, .55))])
    ekspresi(e, [(0, "senang")]); bicara(e, [ENV("4b")], big=1.4); goyang(e, kuat=6, tempo=.2); pose(e, "LR", [(0, "angkat")])
    kam([(0, 14.8, 0, 2.3), (s, 13.6, 0, 2.35), (k - .02, 12.8, 0, 2.4)] + guncang(k, 0, 2.3, 14, .2, 9) + [(J - .2, 13.8, 0, 2.2), (J + .15, 11.6, 0, 1.95), (D, 11.2, 0, 1.95)])

@adegan(5)      # kantor detektif, bayangan di pintu
def lima():
    b, s, J, D = TD("5a", "bulan"), TD("5a", "siapa"), T0("5b"), DUR(); ruang(G3, G2, lis=G1)
    box((1.15, 2.4, 1.9), (1.9, .12, 3.8), G1, bevel=.03); box((1.15, 2.32, 2.45), (1.45, .06, 2.3), PUTIH, bevel=0, line=.02, flat=True); z = empty((1.15, 2.2, 2.3)); lingkar(.42, .13, G0, z, **RATA); cyl((.18, 0, .6), .17, .14, G0, z, **RATA); box((0, 0, -.8), (.34, .02, .7), G0, z, bevel=0, **RATA); K(z, "scale", [(0, (.001,)*3), (s - .1, (.001,)*3), (s, (.6,)*3), (s + .7, (1,)*3)])
    e = meja((-.75, -1.2, 0), 2.3, .85, .8, G1); box((-1.45, -1.3, .95), (.6, .4, .16), G5, bevel=.02); cyl((.05, -1.3, .97), .12, .24, PUTIH)
    r = tespen((-.85, -.1, .84), 6, .86, [(0, 0), (s, 1)]); ekspresi(r, [(0, "curiga"), (b, "sinis"), (s, "kaget")]); bicara(r, [ENV("5a")]); goyang(r, kuat=2, tempo=.6); tatap(r, [(0, "bawah"), (.5, "depan"), (b, "kanan"), (s + .25, (-4, 34))]); pose(r, "R", [(0, "muka"), (b, "tunjuk"), (s, "muka")]); pose(r, "L", [(0, "pinggang")])
    w = empty((1.25, -.9, 1.75)); box((0, 0, 0), (1.3, .08, 1.3), PUTIH, w, bevel=.04); box((0, -.05, .47), (1.3, .06, .36), MERAH, w, bevel=.03, line=.014); text("GIGITAN", (0, -.1, .47), .2, PUTIH, w); angka((0, -.07, -.02), [(0, "1")] + [(b + .05 + i*.07, str(v)) for i, v in enumerate((5, 9, 14, 20, 26, 30))], .5, G0, w); text("HARI LALU", (0, -.07, -.46), .17, G0, w); muncul(w, b - .1, s - .1)
    X = 20; ruang(G3, G2, lis=G1, x=X); tirai(X, 2.55, 4.2, 2.2); p = plester((X, -.2, .98), 0, 1.0); ekspresi(p, [(0, "sinis"), (J + 1.0, "senang"), (J + 1.6, "sinis")]); bicara(p, [ENV("5b")], big=1.1); goyang(p, kuat=5, tempo=.6); tatap(p, [(0, "kiri"), (J, "depan")]); pose(p, "R", [(0, "pinggang"), (J + .6, "dada")]); pose(p, "L", [(0, "pinggang"), (J + 1.2, "angkat")])
    kam([(0, 13.8, -.1, 2.35), (b, 14, 0, 2.35), (s, 13.6, .1, 2.35), (J - .17, 12, .35, 2.4), (J - .13, 8.2, X, 2.4), (J + .4, 12.8, X, 2.35), (D, 12.2, X, 2.35)])

@adegan(6)      # kaca pembesar raksasa: di balik plester
def enam():
    b, u, l, p, g, J, D = TD("6a", "balik"), TD("6a", "puntir"), TD("6a", "longgar"), TD("6a", "panas"), TD("6a", "gosong"), T0("6b"), DUR()
    box((0, 2, 4), (16, .1, 16), G4, bevel=0, line=0); [box((i*1.1, 1.93, 4), (.04, .02, 16), G3, bevel=0, line=0) for i in range(-5, 6)]; box((0, 1.6, 1.0), (16, .4, .3), G3)
    z0 = 2.2; tube([(-4, .4, z0 + .1), (0, .4, z0), (4, .4, z0 + .1)], .27, G5); [cyl((-.7 + i*.2, .4, z0), .33 + .02*(i % 2), .24, "#30333d", rot=(0, 90 + (6 if i % 2 else -6), 0), line=.02) for i in range(8)]
    L = empty((0, -.6, z0)); K(L, "location", [(0, (-5, -.6, z0 + .8)), (b - .15, (-5, -.6, z0 + .8)), (b + .25, (.08, -.6, z0)), (b + .4, (0, -.6, z0)), (g - .02, (0, -.6, z0))] + [(g + i*.05, ((.07 if i % 2 else -.07), -.6, z0 + (.04 if i % 3 else -.04))) for i in range(12)])
    lingkar(1.45, .13, G0, L); cyl((0, .06, 0), 1.42, .04, "#e9eef4", L, rot=(90, 0, 0), **RATA); h = empty((0, 0, 0), L, (0, 42, 0)); cyl((0, 0, -2.25), .16, 1.5, G0, h)
    for q in (-1, 1): tube([(q*1.36, -.03, 0), (q*.72, -.03, 0)], .24, G4, L, smooth=False)      # kulit kabel
    kawat = []
    for warna, ks in ((TEMBAGA, [(0, 1), (p, 0)]), ("#ff3b1c", [(0, 0), (p, 1)])):      # puntiran asal, lalu membara
        e = empty((0, -.1, 0), L); saklar(e, ks); [tube([(q*(.75 - i*.055), -.1*math.cos(i*1.0), .13*math.sin(i*1.0 + (0 if q > 0 else math.pi)) + .07*q*(i > 9)) for i in range(16)], .06, warna, e, line=.018) for q in (-1, 1)]
    a = empty((0, -.05, 0), L); ball((0, 0, 0), (.62, .03, .42), "#ffb03a", a, **RATA); K(a, "scale", [(0, (.001,)*3), (l, (.001,)*3), (p, (.7,)*3)] + [(p + .12 + i*.12, ((1.5 if i % 2 else 1.25) + i*.02, 1, (1.5 if i % 2 else 1.25) + i*.02)) for i in range(int(max(1, (J - p)/.12)))])
    for i in range(14):      # elektron antre di sambungan
        e = elektron(L, .1); s0 = b + .3 + i*.3; K(e, "location", [(0, (-1.3, -.42, 0)), (s0, (-1.3, -.42, 0)), (s0 + .5, (-.5, -.42, .05)), (s0 + .9, (-.3 + .1*(i % 3), -.42, .25 if i % 2 else -.2)), (s0 + 1.5, (1.3, -.42, 0))], interp="LINEAR"); K(e, "scale", [(0, (.001,)*3), (s0, (1,)*3), (s0 + 1.5, (.001,)*3)], interp="CONSTANT")
    w = papan("LONGGAR!", (0, -1.2, z0 + 1.0), 1.5, .42, KUNING, G0, .25); muncul(w, l, g - .1); [petir(None, (x, -1.2, z0 + z), q, .8, J - .2, i, lo=l) for i, (x, z, q) in enumerate(((-.5, .5, 20), (.5, -.5, -20)))]
    for x, s in ((-.45, .75), (.4, .9), (0, 1.05)): api((x, -1.15, z0 + .05), g + .1*abs(x), None, s)
    X = 20; ruang(G3, G2, lis=G1, x=X); tirai(X, 2.55, 4.2, 2.2); q = plester((X, -.2, .98), 0, 1.0); ekspresi(q, [(0, "panik"), (J + .8, "marah")]); bicara(q, [ENV("6b")], big=1.3); goyang(q, kuat=5, tempo=.22); tatap(q, [(0, "kiri"), (J, "depan")]); pose(q, "LR", [(0, "kepala"), (J + .1, "samping"), (J + .9, "angkat")])
    for i, (x, z) in enumerate(((-.62, 1.75), (.66, 1.55))): e = empty((x, -.45, z), q.bd); ball((0, 0, 0), (.06, .04, .1), "#8fd6ff", e, line=.012); K(e, "location", [(j*.6 + i*.3, (x, -.45, z)) if k == 0 else (j*.6 + i*.3 + .55, (x*1.08, -.45, z - .6)) for j in range(int(D/.6) + 1) for k in (0, 1)], interp="LINEAR")
    kam([(0, 13, 0, 2.2), (b, 13.6, 0, 2.15), (u, 13, 0, 2.2), (g - .02, 11.8, 0, 2.25)] + guncang(g, 0, 2.25, 12.4, .12, 8) + [(max(J - .16, g + .5), 12.2, 0, 2.25), (max(J - .12, g + .54), 12.8, X, 2.35), (D, 11.8, X, 2.3)])

@adegan(7)      # papan bukti
def tujuh():
    k, t, b, D = TD("7a", "pecah"), TD("7a", "tutup"), TD("7a", "baik"), DUR(); ruang(G3, G2, lis=G1); box((0, 1.6, 2.75), (4.3, .14, 3.3), G1, bevel=.04); box((0, 1.52, 2.75), (4.05, .06, 3.05), G5, bevel=.02, line=.014)
    for x, z, a, n in ((-1.3, 3.55, -5, "TIKUS"), (1.3, 3.55, 5, "PLESTER"), (0, 3.62, 2, "KABEL")):
        f = empty((x, 1.4, z), None, (0, a, 0)); box((0, 0, 0), (1.05, .05, 1.1), PUTIH, f, bevel=.02); box((0, -.04, .12), (.88, .02, .72), G3, f, bevel=0, line=0); text(n, (0, -.05, -.4), .17, G0, f); ball((0, -.1, .55), (.07,)*3, MERAH, f, line=.012)
        if n == "TIKUS": [ball((q*.2, -.07, .33), (.15, .02, .15), "#a7adb9", f, line=.012, shadow=False) for q in (-1, 1)]; ball((0, -.1, .1), (.26, .03, .27), "#a7adb9", f, line=.012, shadow=False); [ball((q*.1, -.14, .16), (.05, .01, .06), G0, f, **RATA) for q in (-1, 1)]; box((0, -.14, -.06), (.1, .01, .12), PUTIH, f, bevel=0, line=.01)
        elif n == "PLESTER": lingkar(.23, .08, "#22252d", f, y=-.1, z=.12, line=.012); ball((0, -.1, .06), (.08, .02, .05), MERAH, f, line=.01)
        else: tube([(-.4, -.08, .1), (-.1, -.08, .14)], .07, PUTIH, f, line=.012); tube([(.1, -.08, .14), (.4, -.08, .1)], .07, PUTIH, f, line=.012); tube([(-.12, -.08, .14), (.12, -.08, .14)], .03, TEMBAGA, f, line=.01)
    [tube([a, c], .022, MERAH, line=0) for a, c in (((-1.3, 1.25, 4.1), (0, 1.25, 4.17)), ((0, 1.25, 4.17), (1.3, 1.25, 4.1)))]
    c = empty((.78, 1.2, 2.2), None, (0, -8, 0)); box((0, 0, 0), (2.5, .05, .8), MERAH, c, bevel=.03); box((0, -.04, 0), (2.34, .02, .64), PUTIH, c, bevel=.02, line=0); text("KASUS BERES", (0, -.07, 0), .3, MERAH, c); K(c, "scale", [(0, (.001,)*3), (k - .02, (.001,)*3), (k, (2.2,)*3), (k + .12, (.95,)*3), (k + .2, (1,)*3), (t - .2, (1,)*3), (t - .08, (.001,)*3)])
    w = papan("CUMA MENUTUPI", (.86, .9, 2.45), 2.2, .5, G0, PUTIH, .25); muncul(w, t); w = papan("BUKAN\nMEMPERBAIKI", (.86, .8, 1.65), 2.2, .84, MERAH, PUTIH, .26); muncul(w, b)
    r = tespen((-1.22, -.6, .7), 8, .72, [(0, 1)]); ekspresi(r, [(0, "marah"), (k, "senang"), (t, "sinis"), (b, "marah")]); bicara(r, [ENV("7a")]); goyang(r, kuat=3, tempo=.35); tatap(r, [(0, "kanan"), (k, "depan"), (t, (-10, 28)), (b + .5, "depan")]); pose(r, "R", [(0, "samping"), (k - .15, "angkat"), (k + .4, "pinggang"), (t, "jempol")]); pose(r, "L", [(0, "pinggang")]); lompat(r, [k], .25)
    kam([(0, 13.8, 0, 2.35), (k - .02, 14.4, 0, 2.35)] + guncang(k, 0, 2.35, 14.4, .1) + [(t, 14.2, 0, 2.3), (D, 13.6, .05, 2.25)])

@adegan(8)      # matikan MCB, teknisi, kabel baru; tikus di sel
def delapan():
    m, t, g, J, D = TD("8a", "mcb"), TD("8a", "teknisi"), TD("8a", "ganti"), T0("8b"), DUR(); ruang(G4, G3, lis=G2, pola="ubin")
    B = empty((1.05, 1.9, 2.95)); box((0, 0, 0), (1.6, .3, 1.5), PUTIH, B, bevel=.07); box((0, -.17, 0), (.8, .08, 1.0), G2, B, bevel=.04); text("MCB", (0, -.17, .61), .2, G0, B); v = empty((0, -.25, 0), B, (0, 0, 0)); box((0, 0, 0), (.32, .2, .36), KUNING, v, bevel=.05); K(v, "location", [(0, (0, -.25, .25)), (m + .08, (0, -.25, .25)), (m + .16, (0, -.25, -.27)), (m + .22, (0, -.25, -.25))])
    a = empty((-.58, -.2, .25), B); ball((0, 0, 0), (.1, .05, .1), "#33c95a", a, line=.012); saklar(a, [(0, 1), (m + .12, 0)]); a = empty((-.58, -.2, .25), B); ball((0, 0, 0), (.1, .05, .1), G3, a, line=.012); saklar(a, [(0, 0), (m + .12, 1)]); a = panah((1.95, 1.2, 2.95), 90, m - .3, t - .1, MERAH, .8); w = papan("MATI", (1.05, .9, 1.75), 1.0, .42, MERAH, PUTIH, .24); muncul(w, m + .2, t - .1)
    e = tespen((-1.1, .6, .72), 8, .74, [(0, 1), (m + .12, 0)]); ekspresi(e, [(0, "curiga"), (m, "senang")]); bicara(e, [ENV("8a")]); goyang(e, kuat=2.5, tempo=.4); pose(e, "R", [(0, "muka"), (m - .2, "tunjuk"), (t + .1, "pinggang")]); pose(e, "L", [(0, "pinggang")]); tatap(e, [(0, "depan"), (m - .3, "kanan"), (t, "kanan")])
    o = orang((.55, -1.2, 0), 0, baju="#5f7fa8", celana=G2, kulit="#b9bcc4", sandal=G0); ball((0, .02, .72), (.6, .54, .4), KUNING, o.hd); box((0, -.42, .68), (.8, .4, .07), KUNING, o.hd, bevel=.03); o.hair.scale = (.001,)*3; masuk(o, t - .15, 5, .4)
    ekspresi(o, [(0, "senang")]); bicara(o, []); goyang(o, kuat=3, tempo=.35); pose(o, "L", [(0, "pinggang")]); pose(o, "R", [(0, "samping"), (g - .1, "angkat")]); c = empty((0, -.1, .3), o.hR); [lingkar(.3 - .03*i, .05, TEMBAGA if i == 1 else PUTIH, c, y=-.09*i, line=.018) for i in range(3)]; muncul(c, g)
    w = papan("BERSERTIFIKAT", (.45, -2.0, .4), 2.3, .5, G0, PUTIH, .25); muncul(w, t + .25); tanda("ok", (-.75, -1.6, 1.5), g + .3, None, .85)
    X = 20; ruang(G3, G2, lis=G1, x=X); tirai(X, 3.6, 1.6, 1.1); r = tikus((X, 0, .98), 0, 1.0); ekspresi(r, [(0, "sedih"), (J + .6, "senang")]); bicara(r, [ENV("8b")], big=1.4); goyang(r, kuat=2.5, tempo=.3); G = ((.12, -.7, -.1), (.02, -1.02, .3)); pose(r, "LR", [(0, G)]); tatap(r, [(0, "kiri"), (J - .1, "depan")])
    [cyl((X + q*.82 + (q > 0)*0, -1.15, 3), .07, 7, G0) for q in (-3, -2, -1, 1, 2, 3)]; box((X, -1.15, .45), (8, .16, .16), G0); box((X, -1.15, 3.75), (8, .16, .16), G0)
    kam([(0, 14.2, 0, 2.4), (m, 13.4, .1, 2.4), (t, 14.4, .05, 2.3), (J - .17, 13.8, .1, 2.3), (J - .13, 11.8, X, 2.3), (D, 10.6, X, 2.25)])

@adegan(9)      # besoknya: bau keju
def sembilan():
    k, J, D = TD("9a", "keju"), T0("9b"), DUR(); ruang(G2, G1, lis=G0); tirai(1.3, 3.1, 1.9, 1.9, G5); jam(0)
    r = tespen((-.55, -.2, .86), 6, .88, [(0, 0), (k - .4, 1)]); ekspresi(r, [(0, "sinis"), (max(.5, k - .7), "curiga")]); bicara(r, [ENV("9a")]); goyang(r, kuat=2.5, tempo=.5); tatap(r, [(0, "depan"), (max(.4, k - .8), "kanan")]); pose(r, "L", [(0, "pinggang")]); pose(r, "R", [(0, "samping"), (max(.3, k - .7), "tunjuk")])
    X = 20; ruang(G2, G1, lis=G0, x=X); cyl((X, 2.2, 2.2), 2.3, .04, "#fff3c4", rot=(90, 0, 0), **RATA); cyl((X, -.2, .01), 1.8, .03, "#fff3c4", **RATA); box((X + 1.75, 1.6, 1.4), (1.2, .9, 2.8), G4); box((X + 1.75, 1.13, 1.9), (1.2, .03, .04), G1, bevel=0, line=0)
    t = tikus((X, -.2, .98), 0, 1.0); ekspresi(t, [(0, "kaget"), (J + .5, "senang")]); bicara(t, [ENV("9b")], big=1.4); goyang(t, kuat=4, tempo=.2); tatap(t, [(0, "depan"), (J - .3, "kiri"), (J, "depan"), (T1("9b") + .1, "kanan"), (T1("9b") + .5, "kiri")]); pose(t, "LR", [(0, ((.2, -.5, -.3), (-.2, -.95, -.42)))]); keju((0, -1.05, .1), .95, t.bd); [ball((X + x, -1.0 - .2*i, .05), (.07, .06, .05), KUNING, line=.012) for i, x in enumerate((-.7, .55, -.25))]
    kam([(0, 13, 0, 2.3), (k - .12, 11.4, -.2, 2.4), (k - .08, 9.2, X, 2.2), (k + .12, 13, X, 2.35), (J, 11.8, X, 2.3), (D, 10.2, X, 2.25)])

jalan()
