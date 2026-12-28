import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *

EKS.update(senang=(-56, .09, 6), marah=(-32, -.02, -22), curiga=(-28, .02, -12), sinis=(-16, .03, -10), sedih=(-34, .04, 26))
UNGU, KARPET, KUNING, BIRU, KULIT, EMAS = "#6a5bb5", "#d9505a", "#ffc93c", "#2f7fe0", "#d39a6c", "#e8b23a"

def kamputar(ks, bar=None):
    """Kamera mengitari titik (x, 0, z): ks = [(detik, jarak, x, z, sudut)]."""
    o = kam([(0, 10, 0, 2)]); o.animation_data_clear()
    K(o, "location", [(t, (x + j*math.sin(math.radians(a)), -j*math.cos(math.radians(a)), z + j*.035)) for t, j, x, z, a in ks]); K(o, "rotation_euler", [(t, (88, 0, a)) for t, j, x, z, a in ks], deg=True); return o
def bioskop(o):
    """Pita hitam layar lebar, menempel di kamera."""
    for q in (-1, 1): box((0, q*.505, -2), (.8, .09, .002), "#0d0b12", o, bevel=0, line=0, flat=True, shadow=False)
def kantor(X=0, karpet=True):
    if not X: ruang(UNGU, "#a9793f", lis="#3f3580", pola="garis")
    else: box((X, 2.6, 4), (14, .1, 14), UNGU, bevel=0, line=0); box((X, -3, -.06), (14, 11.2, .12), "#a9793f", bevel=0); [box((X + i*1.2, 2.54, 4), (.6, .02, 14), "#6255a8", bevel=0, line=0) for i in range(-5, 6)]; box((X, 2.48, .14), (14, .1, .28), "#3f3580", bevel=.03)
    if karpet: box((X, -.6, .03), (6.4, 5.4, .06), KARPET, bevel=.02); box((X, -.6, .045), (5.6, 4.6, .06), "#e87a6e", bevel=.02, line=.012); box((X, -.6, .06), (5.2, 4.2, .06), KARPET, bevel=.02, line=.012)
def gagang(loc, s=1.0, pintu=True):
    """Bang Gagang: kenop kuningan berwajah penjahat, kumis melintir, bekas luka."""
    root = empty(loc); root.scale = (s,)*3; bd = empty((0, 0, 0), root)
    if pintu:
        x, y, z = loc; box((x + .78, 2.42, 2.5), (2.6, .16, 5.2), "#1d6f6a", bevel=.03); box((x + .78, 2.34, 2.45), (2.25, .14, 4.9), "#2fb5a8", bevel=.04); [box((x + 1.0, 2.25, k), (1.3, .05, 1.5), "#27a094", bevel=.05, line=.016) for k in (1.15, 3.6)]
        box((x, 2.24, z), (.62, .06, 1.7), "#b98724", bevel=.05); cyl((x, 2.24, z - .62), .09, .1, "#17151c", rot=(90, 0, 0), line=0); box((x, 2.2, z - .72), (.07, .05, .2), "#17151c", bevel=0, line=0)
    cyl((0, .4, 0), .2, .6, "#b98724", root, rot=(90, 0, 0)); ball((0, 0, 0), (.52, .48, .52), EMAS, bd)
    looks, lids, brows = eyes(bd, (-.19, .19), -.4, .13, .165, "#bd8a22", brow="#3a2508", bw=.26); mo = ball((0, -.45, -.25), (.15, .05, .11), "#5a1620", bd, line=.018)
    for q in (-1, 1): tube([(q*.02, -.52, -.11), (q*.17, -.52, -.16), (q*.31, -.44, -.07), (q*.3, -.44, .02)], .034, "#3a2508", bd, line=.01)
    tube([(.33, -.42, .3), (.42, -.33, .02)], .014, "#8a5f14", bd, line=0); return Rig(root=root, bd=bd, looks=looks, lids=lids, brows=brows, mo=mo, ms=None, half=-38, wide=-68, mw=(.8, .2), free=[])
def nining(loc, yaw=0, telunjuk=True):
    """Mbak Nining: hijab kuning, ikat kepala jagoan, baju lengan panjang, rok panjang, kaus kaki tebal."""
    r = orang(loc, yaw, baju=BIRU, celana="#27407a", kulit=KULIT, sandal="#f3f0ff", hijab=KUNING)
    for o in r.free: o.data.materials[0] = mat(BIRU)
    cyl((0, 0, .72), .5, 1.0, "#27407a", r.bd, r2=.37, bevel=.04)
    for q in (-1, 1): ball((q*.27, -.14, .16), (.2, .33, .16), "#f3f0ff", r.root); ball((q*.27, -.36, .15), (.16, .13, .13), "#ff7ab0", r.root, line=.012)
    p = [(.5*math.cos(i*math.pi/12), .1 + .44*math.sin(i*math.pi/12), .84) for i in range(25)]; tube(p, .055, "#ff3b5c", r.hd, line=.016); [tube([(.42, .3, .84), (.72, .32, .82 - k*.12), (.92, .3, .92 - k*.3)], .045, "#ff3b5c", r.hd, line=.014) for k in (0, 1)]
    for o in r.hd.children:      # bola mata dan hidung ikut maju bersama wajah berhijab
        if o.type == "MESH" and any(abs(o.location.y - y) < .004 for y in (-.33, -.47)): o.location.y -= .13
    for o in r.hd.children_recursive: o.visible_shadow = False
    r.half, r.wide = -48, -72
    if telunjuk: tube([(.06, 0, .01), (.32, -.01, .03)], .05, KULIT, r.hR, line=.016)
    return r
def raih(r, ks):
    """Tangan kanan ke titik dunia: ks = [(detik, (x, y, z))]."""
    a, b, c = r.root.location; h = [(t, (x - a, y - b, z - c)) for t, (x, y, z) in ks]; K(r.hR, "location", h); K(r.eR, "location", [(t, ((x + .44)/2 + .02, y/2 - .05, (z + 1.9)/2 - .2)) for t, (x, y, z) in h])
def bos(loc, yaw=0, s=1.0, koper=True):
    """Elektron juru bicara, berhelm dan membawa koper."""
    r = benda(loc, yaw, "bulat", 1.15, 1.15, "#ffd91a", lengan="#e0b000", berkaki=False, muka=.52, kelopak="#f0c400"); r.root.scale = (s,)*3; ball((0, .1, 1.02), (.5, .38, .28), "#ffffff", r.bd); box((0, -.22, .98), (.62, .24, .07), "#ffffff", r.bd, bevel=.03)
    if koper: k = empty((.05, -.05, -.3), r.hR); box((0, 0, 0), (.5, .2, .36), "#c9572e", k, bevel=.05); tube([(-.1, 0, .18), (0, 0, .27), (.1, 0, .18)], .025, "#5a2a14", k, line=.01)
    return r
def kunci(p, s=1.0):
    e = empty((.1, -.05, .02), p); e.scale = (s,)*3; tube([(.13*math.cos(i*math.pi/8) - .02, 0, .13*math.sin(i*math.pi/8)) for i in range(17)], .045, "#dfe6ea", e, line=.018); tube([(.1, 0, 0), (.58, 0, 0)], .04, "#dfe6ea", e, line=.018); [box((x, 0, -.08), (.06, .05, .13), "#dfe6ea", e, bevel=.01, line=.014) for x in (.42, .53)]; return e

@adegan(1)      # pembuka: jari mendekat pelan ke gagang
def satu():
    n, v, J = TD("1a", "nyetrum"), TD("1a", "ribuan"), T0("1b"); kantor(); g = gagang((.75, 1.7, 2.1)); r = nining((-.95, 1.3, 0), 6)
    raih(r, [(0, (-.45, 1.25, 2.0)), (n, (-.22, 1.3, 2.08)), (J, (-.14, 1.3, 2.1)), (DUR(), (-.1, 1.3, 2.1))]); pose(r, "L", [(0, "pinggang")]); ekspresi(r, [(0, "marah"), (v, "curiga"), (J + .4, "kaget")]); tatap(r, [(0, "kanan")]); goyang(r, kuat=1, tempo=.9)
    ekspresi(g, [(0, "sinis"), (n, "marah"), (J, "sinis"), (J + 1.1, "senang")]); bicara(g, [ENV("1b")], big=1.2); goyang(g, kuat=5, tempo=.6); tatap(g, [(0, "kiri"), (n, "depan"), (v, "kiri"), (J, "depan")])
    for i, (x, z, a) in enumerate(((.2, 2.3, 30), (.24, 1.95, -40))): petir(None, (x, 1.0, z), a, .5, DUR(), i, lo=n)
    bioskop(kam([(0, 6.9, .22, 2.15), (n - .06, 6.1, .26, 2.15), (n - .02, 13, .1, 2.3), (J - .16, 12, .1, 2.3), (J - .12, 5.4, .72, 2.15), (DUR(), 4.4, .75, 2.15)]))

@adegan(2)      # jalan menyeret kaki di karpet, ruangan AC
def dua():
    k, j, a, q = (TD("2a", n) for n in ("kabel", "jalan", "ac", "kering")); kantor(); r = nining((0, -.2, .07), 8, telunjuk=False); n = int(DUR()/.28) + 1
    K(r.root, "location", [(i*.28, (-.75 + .65*min(1, max(0, (i*.28 - j + .3)/3.6)), -.2, .07 + (.07 if i % 2 else 0))) for i in range(n + 1)]); K(r.bd, "rotation_euler", [(i*.28, (0, 5 if i % 2 else -5, 6 if i % 2 else -6)) for i in range(n + 1)], deg=True)
    ekspresi(r, [(0, "curiga"), (j, "senang"), (a, "kaget"), (q, "senang")]); tatap(r, [(0, "bawah"), (j - .1, "depan"), (a, "atas"), (a + .8, "depan")]); pose(r, "L", [(0, "samping"), (j, "pinggang")]); pose(r, "R", [(0, "angkat"), (j, "samping"), (q, "jempol")])
    c = empty((1.0, .6, 1.5)); tube([(-.5, 0, -.2), (-.1, 0, .25), (.2, 0, -.2), (.6, 0, .15)], .07, "#2b2b33", c); box((-.62, 0, -.26), (.3, .25, .22), "#2b2b33", c, bevel=.05); muncul(c, .1, j - .1); tanda("x", (1.02, -.2, 1.5), k, j - .1, 1.1)
    e = empty((-.85, 2.25, 3.85)); box((0, 0, 0), (1.9, .5, .62), "#ffffff", e, bevel=.1); box((0, -.24, -.2), (1.6, .06, .1), "#3f4650", e, bevel=.02, line=.012); box((.65, -.27, .1), (.3, .03, .12), "#33c95a", e, bevel=.02, line=0)
    for i in range(5): w = tube([(0, 0, 0), (.08, -.1, -.3), (-.06, -.2, -.6), (.06, -.3, -.9)], .03, "#bfeaff", empty((-1.5 + i*.33, 1.7, 3.45)), line=0, flat=True, shadow=False); K(w, "scale", [(t*.4 + i*.1, (1, 1, .3 if t % 2 else 1.1)) for t in range(int(DUR()/.4) + 1)])
    p = papan("UDARA\nKERING", (1.2, -.4, 2.75), 1.15, .8, "#ffe14a", ukuran=.22); muncul(p, q - .1)
    kam([(0, 13.4, 0, 2.6), (j, 13.2, 0, 2.6), (a, 14.6, 0, 2.7), (DUR(), 14, 0, 2.65)])

@adegan(3)      # raksasa: kaki menggesek karpet, elektron naik
def tiga():
    g, e, p, J = TD("3a", "gesek"), TD("3a", "elektron"), TD("3a", "pindah"), T0("3b"); box((0, 5, 4), (40, .1, 30), "#8f7fe0", bevel=0, line=0, flat=True, shadow=False); box((0, 0, -.35), (30, 9, .6), "#a93340", bevel=0); random.seed(4)
    for y in (-1.7, -.9, 0, .9, 1.8):
        for i in range(-13, 14): h = random.uniform(.45, .75); o = cyl((i*.27 + random.uniform(-.06, .06), y, h/2 - .05), .13, h, random.choice((KARPET, "#e8646c", "#c8434e")), r2=.05, bevel=0, line=.016); o.rotation_euler = (random.uniform(-.2, .2), random.uniform(-.25, .25), 0)
    f = empty((-.25, .1, .5)); ball((.35, 0, .42), (1.1, .52, .46), "#f3f0ff", f); ball((1.15, -.05, .38), (.38, .42, .36), "#ff7ab0", f, line=.02); tube([(-.35, 0, .4), (-.38, 0, 1.6), (-.4, 0, 6.5)], .46, "#f3f0ff", f); [cyl((-.38, 0, z), .49, .2, "#ff7ab0", f, bevel=.03) for z in (1.5, 2.0)]; cyl((-.4, 0, 5.0), 1.5, 4.0, "#27407a", f, r2=1.1)
    n = int(DUR()/.32) + 1; K(f, "location", [(i*.32, (-.25 + (.32 if i % 2 else -.32), .1, .5)) for i in range(n + 1)])
    random.seed(8)
    for i in range(22):
        d = elektron(f, s=.17); s = (e - .2 + i*.12) if i > 3 else g + i*.25; x0 = random.uniform(-1.0, 1.3); u = random.uniform(-.75, -.05); z = 1.0 + (i % 11)*.2
        K(d, "location", [(0, (x0, -.75, -.5)), (s, (x0, -.75, -.4)), (s + .22, (x0*.8, -.95, .9)), (s + .5, (u, -.62, .8)), (s + 1.1, (u, -.58, z)), (s + 2, (u, -.58, z + .12))])
    for i in range(4): petir(None, (-.9 + i*.75, -1.1, .75), 30*(-1)**i, .7, DUR(), i, lo=g + i*.1)
    r = bos((.85, -1.5, .75), -8, .92); lompat(r, [p, J + .1, J + .8, J + 1.4], .35); ekspresi(r, [(0, "kaget"), (g, "senang"), (J + .9, "marah")]); bicara(r, [ENV("3b")], big=1.2); goyang(r, tempo=.28, kuat=5); pose(r, "L", [(0, "samping"), (e, "tunjuk"), (J, "angkat")]); tatap(r, [(0, "kiri"), (J - .1, "depan"), (J + 1.0, "kiri")])
    kam([(0, 12, 0, 1.7), (e, 13, 0, 1.9), (J - .15, 13, .05, 1.9), (J + .1, 10.6, .4, 1.8), (DUR(), 10.2, .42, 1.8)])

@adegan(4)      # badan penuh elektron seperti bus kota
def empat():
    n, k, l, J = TD("4a", "numpuk"), TD("4a", "keluar"), TD("4a", "logam"), T0("4b"); box((0, 4, 4), (40, .1, 30), "#ff9d6b", bevel=0, line=0, flat=True, shadow=False); box((0, -3, -.06), (16, 13, .12), KARPET, bevel=0); [cyl((0, 3.9 - i*.02, 2.2), 4.6 - i*1.2, .02, c, rot=(90, 0, 0), bevel=0, line=0, flat=True, shadow=False) for i, c in enumerate(("#ffae7d", "#ffbf90", "#ffd0a6"))]
    r = nining((-.35, 0, 0), 0, telunjuk=False); goyang(r, tempo=.35, kuat=2.5); pose(r, "L", [(0, "samping")]); pose(r, "R", [(0, "samping"), (J, "kepala")]); ekspresi(r, [(0, "biasa"), (n, "curiga"), (k, "kaget"), (J, "curiga"), (T1("4b") - .3, "panik")]); bicara(r, [ENV("4b")]); tatap(r, [(0, "depan"), (n, "bawah"), (k, "kanan"), (J - .1, "depan")]); random.seed(12)
    T = [(x*.24 + (.12 if i % 2 else 0), -.5 - .05*(i % 2), 1.98 - i*.23) for i in range(7) for x in ((-1, 0, 1) if i % 2 == 0 else (-2, -1, 0, 1))] + [(x, -.05, z) for x, z in ((-.62, 2.12), (.62, 2.12), (-.3, 3.32), (0, 3.42), (.3, 3.32), (-.62, 2.95), (.62, 2.95))]
    for i, (x, y, z) in enumerate(T): d = elektron(r.bd, s=.14); s = -.3 + i*(n + 1.6)/len(T); K(d, "scale", [(0, (.001,)*3), (max(.01, s), (.001,)*3), (max(.01, s) + .12, (1.3,)*3), (max(.01, s) + .22, (1,)*3)]); K(d, "location", [(q*.2 + i*.03, (x, y, z + (.05 if q % 2 else 0))) for q in range(int(DUR()/.2) + 1)])
    w = empty((-.35, -1.4, .42)); box((0, 0, 0), (1.75, .1, .55), "#15131a", w); angka((0, -.07, 0), [(0, "500 V"), (n - .2, "1.000 V"), (n + .4, "2.000 V"), (n + .9, "3.000 V"), (k, "4.000 V")], .3, "#7dff9a", w)
    p = empty((1.18, -.3, 2.1)); box((0, 0, 0), (1.1, .1, 1.0), "#1f9d57", p, bevel=.06); [text(t, (0, -.07, z), u, "#ffffff", p) for t, z, u in (("LOGAM", .25, .22), ("JALAN TOL", -.05, .15))]; box((0, .05, -1.3), (.1, .1, 1.7), "#9aa3ab", p, bevel=.02); box((-.05, -.08, -.32), (.4, .02, .08), "#ffffff", p, bevel=0, line=0, flat=True); cyl((.2, -.08, -.32), .1, .18, "#ffffff", p, r2=.01, rot=(0, 90, 0), bevel=0, line=0, flat=True); muncul(p, l - .1, J - .15)
    kam([(0, 12, -.25, 2.0), (n + 1, 11.4, -.25, 2.1), (l, 13.2, .1, 2.15), (J - .15, 13, .1, 2.15), (J + .1, 9.8, -.32, 2.1), (DUR(), 9.4, -.32, 2.15)])

@adegan(5)      # gerak lambat: kamera mengitari elektron yang melompat
def lima():
    l, J = TD("5a", "lompat"), T0("5b"); D = DUR(); box((0, 14, 4), (90, .1, 60), "#1b1f4d", bevel=0, line=0, flat=True, shadow=False); random.seed(2)
    for i in range(46): x, z = random.uniform(-13, 13), random.uniform(-5, 12); box((x, 13.8, z), (random.uniform(1, 3), .02, .05), random.choice(("#37408c", "#4b56b8", "#2a3170")), bevel=0, line=0, flat=True, shadow=False)
    f = empty((-1.05, 0, 2.2)); K(f, "location", [(0, (-1.5, 0, 2.2)), (l, (-1.15, 0, 2.2)), (D, (-1.08, 0, 2.2))]); tube([(-1.6, 0, -.05), (-.8, 0, .05), (0, 0, 0)], .27, KULIT, f); ball((.02, -.02, .16), (.17, .15, .1), "#f7cdb0", f, line=.014); ball((-1.75, 0, -.25), (.75, .6, .7), KULIT, f); [ball((-1.2, -.32 + k*.02, -.3 - k*.24), (.3, .25, .15), KULIT, f, line=.02) for k in range(3)]; tube([(-2.2, 0, -.25), (-6, 0, -.6)], .75, BIRU, f)
    g = gagang((1.12, .1, 2.2), 1.35, pintu=False); cyl((1.12, 1.15, 2.2), 1.0, .12, "#b98724", rot=(90, 0, 0)); ekspresi(g, [(0, "sinis"), (l, "kaget"), (J, "panik")]); tatap(g, [(0, "kiri")]); K(g.bd, "rotation_euler", [(i*.3, (0, 2 if i % 2 else -2, 0)) for i in range(int(D/.3) + 2)], deg=True)
    r = bos((-.35, -.5, 1.85), -4, .72, koper=True); K(r.root, "location", [(0, (-1.0, -.5, 2.45)), (l, (-.9, -.5, 2.5)), (l + .5, (-.5, -.55, 2.3)), (D, (-.02, -.6, 1.95))]); K(r.root, "scale", [(0, (.5,)*3), (l + .4, (.72,)*3)]); K(r.bd, "rotation_euler", [(0, (0, 0, 0)), (l, (0, -10, 0)), (l + .6, (0, 16, 0)), (D, (0, 6, 0))], deg=True); ekspresi(r, [(0, "marah"), (l, "senang"), (J + .9, "kaget")]); bicara(r, [ENV("5b")], big=1.3); pose(r, "L", [(0, "depan"), (l, "samping")]); pose(r, "R", [(0, "samping"), (l, "angkat")]); tatap(r, [(0, "kanan"), (J - .1, "depan")])
    for i in range(12):
        d = elektron(s=.15); s = l + .1 + i*.12; y = -.3 + .3*(i % 3); h = (-1)**i*(.15 + .05*(i % 5)); K(d, "location", [(0, (-1.5 - .15*(i % 4), y, 2.55 + .06*(i % 3))), (l, (-1.0 - .12*(i % 4), y, 2.55)), (s, (-.95, y, 2.45)), (D + .6 + i*.1, (.75, y, 2.2 + h*2.2))]); K(d, "rotation_euler", [(0, (0, 0, 0)), (D, (0, 200*(-1)**i, 0))], deg=True)
    for i in range(4): c = empty((0, 0, 0)); tube([(0, (.5 + .1*i)*math.cos(a*math.pi/12), (.5 + .1*i)*math.sin(a*math.pi/12)) for a in range(25)], .018, "#8fe6ff", c, line=0, flat=True, shadow=False); K(c, "location", [(0, (-.75 + i*.34, -.1, 2.2))]); K(c, "scale", [(0, (.001,)*3), (l + i*.25, (.001,)*3), (l + .3 + i*.25, (1,)*3), (D, (1.25,)*3)])
    m = [(0, 13.4, -.05, 2.1, -4), (l - .1, 12.8, -.05, 2.1, -8)]; N = 12; m += [(l + (D - l)*i/N, 12.8 - .3*i/N, -.05 + .33*i/N, 2.1, -8 + 42*(.5 - .5*math.cos(math.pi*i/N))) for i in range(1, N + 1)]; bioskop(kamputar(m))

@adegan(6)      # CETARR! terlempar gerak lambat
def enam():
    H, J = .12, T0("6a"); kantor(); g = gagang((.95, 1.7, 2.1)); r = nining((-.6, 1.0, .07), 4); raih(r, [(0, (.2, 1.2, 2.12)), (H + .1, (.2, 1.2, 2.12)), (H + .3, (.4, .6, 3.2)), (J - .15, (.5, .8, 2.9)), (J + .2, (.1, .3, 1.3)), (DUR(), (.1, .3, 1.35))]); pose(r, "L", [(0, "pinggang"), (H, "angkat"), (J, "kepala")])
    # raih() memakai titik awal; badan lalu berputar di udara
    K(r.root, "location", [(0, (-.6, 1.0, .07)), (H + .05, (-.6, 1.0, .07)), (H + .55, (-.35, .2, 1.1)), (H + .95, (-.45, -.2, .8)), (J - .2, (-.55, -.4, .07)), (J - .1, (-.55, -.4, .0)), (J, (-.55, -.4, .07))]); K(r.root, "rotation_euler", [(0, (0, 0, 4)), (H + .05, (0, 0, 4)), (H + .5, (0, -28, 4)), (J - .2, (0, 0, 4))], deg=True); K(r.bd, "rotation_euler", [(0, (0, 0, 0)), (J, (0, 0, 0))] + [(J + .3 + i*.4, (0, 6 if i % 2 else -6, 0)) for i in range(int((DUR() - J)/.4) + 1)], deg=True)
    ekspresi(r, [(0, "marah"), (H, "panik"), (J, "sedih"), (T1("6a") - .4, "pusing")]); bicara(r, [ENV("6a")], big=1.2); tatap(r, [(0, "kanan"), (H, "depan"), (J + 1.2, "kanan"), (T1("6a"), "depan")])
    ekspresi(g, [(0, "marah"), (H, "kaget"), (H + .6, "senang")]); K(g.bd, "rotation_euler", [(i*.13, (0, 7 if i % 2 else -7, 0)) for i in range(int(DUR()/.13) + 1)], deg=True); tatap(g, [(0, "kiri"), (J, "depan"), (J + 1, "kiri")])
    for i, (x, z, a, s) in enumerate(((.42, 2.15, 80, 1.3), (.3, 2.6, 30, 1.0), (.3, 1.6, -30, 1.0), (.75, 2.95, 5, .9), (-.05, 2.3, -70, .8))): petir(None, (x, .6, z), a, s, H + .75, i, lo=H)
    for i in range(3): s = elektron(r.hd, s=.12); K(s, "location", [(0, (0, 0, 1.3))] + [(J + q*.12, (.65*math.cos(q*.6 + i*2.09), .1 - .5*math.sin(q*.6 + i*2.09), 1.15)) for q in range(int((DUR() - J)/.12) + 2)], interp="LINEAR"); K(s, "scale", [(0, (.001,)*3), (J, (1,)*3)], interp="CONSTANT")
    bioskop(kam([(0, 9, .15, 2.2)] + guncang(H, .0, 2.4, 12, .18, 9) + [(H + .75, 13.5, -.1, 2.5), (J - .1, 13, .1, 2.4), (J + .3, 10.8, 0, 2.2), (DUR(), 10.4, 0, 2.2)]))

@adegan(7)      # menara setetes, lalu mesin cuci yang benar-benar bocor listrik
def tujuh():
    v, m, s, c, B, a, p, q = TD("7a", "ribuan"), TD("7a", "tetes"), TD("7a", "kejap"), TD("7a", "kaget"), T0("7b"), TD("7b", "alat"), TD("7b", "stop"), TD("7b", "teknisi"); F = s + .45
    sinar("#58c7d8", "#48b6c9", z=2.4); box((0, -2, -.06), (18, 11.6, .12), "#3f8f8a", bevel=0)
    for x in (-1.45, -.75): box((x, .3, 1.7), (.1, .1, 3.4), "#8a4c2c", bevel=.02)
    for i in range(6): box((-1.1, .3, .45 + i*.52), (.7, .09, .09), "#a8623a", bevel=.02)
    box((-.75, .3, 3.42), (1.6, .7, .12), "#a8623a"); e = empty((-.12, .1, 3.65)); cyl((-.12, 0, .1), .25, .5, "#ff5a5a", e, r2=.36); K(e, "rotation_euler", [(0, (0, 0, 0)), (m - .3, (0, 0, 0)), (m + .2, (0, 72, 0))], deg=True)
    w = papan("RIBUAN\nVOLT", (-1.0, -.4, 1.9), 1.25, .85, "#ffe14a", ukuran=.25); muncul(w, v - .1, c + .1)
    t = empty((.38, -.1, 3.5)); elektron(t, s=.13, helm=False); cyl((0, .03, .16), .09, .2, "#ffd91a", t, r2=.005, bevel=0, line=.014); K(t, "location", [(0, (.38, -.1, 3.6)), (s, (.38, -.1, 3.45)), (F, (.6, -.1, 2.72))]); K(t, "scale", [(0, (.001,)*3), (m, (.001,)*3), (m + .2, (1.25,)*3), (F, (1,)*3), (F + .06, (.001,)*3)])
    d = papan("CUMA SETETES", (.6, -1.6, .35), 1.6, .4, "#ffffff", ukuran=.18); muncul(d, m + .1)
    r = nining((.72, -.1, 0), -4, telunjuk=False); r.root.scale = (.8,)*3; goyang(r, tempo=.45, kuat=2); pose(r, "LR", [(0, "samping"), (v, "muka"), (c + .3, "pinggang")]); ekspresi(r, [(0, "curiga"), (v, "panik"), (F, "kaget"), (c + .7, "senang")]); tatap(r, [(0, "atas"), (c - .1, "depan")]); [petir(None, (.6 + x, -.7, 2.72), 60*x*5, .5, F + .35, i, lo=F) for i, x in enumerate((-.22, .25))]
    X = 20; box((X, 2.6, 4), (14, .1, 14), "#ffd0b0", bevel=0, line=0); box((X, -3, -.06), (14, 11.2, .12), "#8fa9b8", bevel=0); [box((X + i*.75, 2.54, 3), (.03, .02, 7), "#f2b893", bevel=0, line=0) for i in range(-8, 9)]; [box((X, 2.54, k*.7), (14, .02, .03), "#f2b893", bevel=0, line=0) for k in range(1, 10)]
    o = benda((X - .75, .1, .3), 6, "kotak", 1.7, 2.5, "#f4f6fa", berkaki=False, lengan="#9aa8b8", muka=.8, kelopak="#cdd5e0"); cyl((0, -.37, .62), .46, .08, "#9aa8b8", o.bd, rot=(90, 0, 0)); cyl((0, -.42, .62), .34, .06, "#58c7d8", o.bd, rot=(90, 0, 0), line=.016); box((X - .75, .1, .15), (1.6, .75, .3), "#6b7680")
    ekspresi(o, [(0, "biasa"), (a, "pusing"), (p, "sedih")]); K(o.bd, "rotation_euler", [(i*.1, (0, 2 if i % 2 else -2, 0)) for i in range(int(DUR()/.1))], deg=True); pose(o, "LR", [(0, "samping")]); [petir(None, (X - .75 + x, -.9, z), g, .9, q, i, lo=a) for i, (x, z, g) in enumerate(((-.95, 2.4, 30), (.95, 2.3, -30), (.9, .9, 40), (-.95, 1.0, -30)))]
    tanda("x", (X - .75, -1.1, .85), p, None, .85); h = orang((X + 1.05, -.1, 0), -8, baju="#ff8a2a", celana="#3a4a5a", sandal="#22222a", kulit="#c98a5b"); masuk(h, q - .35, 3.5, .4); h.hair.scale = (.001,)*3; ball((0, .02, .72), (.6, .54, .4), "#ffd23f", h.hd); box((0, -.42, .68), (.8, .4, .07), "#ffd23f", h.hd, bevel=.03); ekspresi(h, [(0, "senang")]); goyang(h, kuat=2); pose(h, "R", [(0, "samping"), (q + .1, "jempol")]); pose(h, "L", [(0, "pinggang")]); u = papan("TEKNISI", (X + 1.0, -1.5, .35), 1.2, .4, BIRU, "#ffffff", .2); muncul(u, q)
    kam([(0, 14.8, 0, 2.4), (m, 14.2, 0, 2.45), (F, 13.6, .05, 2.4), (c, 13.2, .1, 2.35), (c + .35, 10.8, .5, 2.0), (B - .14, 10.5, .5, 2.0), (B - .1, 12, X - .5, 1.75), (q - .3, 12, X - .45, 1.8), (q + .1, 13.8, X, 2.1), (DUR(), 13.4, X, 2.1)])

@adegan(8)      # tanding ulang pakai kunci
def delapan():
    k, g_, b, J, L = TD("8a", "kunci"), TD("8a", "gagang"), TD("8a", "biar"), T0("8b"), T0("8c"); C = b - .2; kantor(); g = gagang((.8, 1.7, 2.1)); r = nining((-.95, 1.2, .07), 6, telunjuk=False); e = kunci(r.hR); muncul(e, max(.05, k - .5))
    raih(r, [(0, (-.55, .9, 1.5)), (k - .45, (-.5, .6, 2.0)), (g_, (-.5, .7, 2.05)), (C, (-.3, 1.3, 2.1)), (J, (-.3, 1.3, 2.1)), (J + .3, (-.42, .8, 1.8)), (DUR(), (-.42, .8, 1.85))]); pose(r, "L", [(0, "pinggang")]); goyang(r, kuat=1.5, tempo=.6); ekspresi(r, [(0, "marah"), (k, "senang"), (C - .4, "curiga"), (C + .5, "senang"), (J, "sinis"), (L, "senang")]); bicara(r, [ENV("8c")]); tatap(r, [(0, "kanan"), (k, "depan"), (g_, "kanan"), (L - .1, "depan"), (T1("8c") - .3, "kanan")])
    for i, (z, a) in enumerate(((2.32, 40), (1.92, -40))): petir(None, (.32, .9, z), a, .55, C + .5, i, lo=C)
    ekspresi(g, [(0, "sinis"), (k, "curiga"), (g_, "panik"), (C, "kaget"), (J, "marah"), (L, "sedih")]); bicara(g, [ENV("8b")], big=1.3); goyang(g, tempo=.3, kuat=7); tatap(g, [(0, "depan"), (k, "kiri"), (J, "depan"), (L, "kiri"), (T1("8c"), "depan")])
    for i in range(5): h = empty(); [ball((q*.075, 0, .05), (.1, .04, .1), "#ff5a8a", h, line=0, flat=True, shadow=False) for q in (-1, 1)]; cyl((0, 0, -.09), .165, .24, "#ff5a8a", h, r2=.005, rot=(180, 0, 0), bevel=0, line=0, flat=True, shadow=False); t = T1("8c") - .7 + i*.16; K(h, "location", [(0, (.1 + .25*i, .7, 2.5)), (t, (.1 + .25*i, .7, 2.5)), (t + 1.6, (.0 + .3*i, .7, 3.6))]); K(h, "scale", [(0, (.001,)*3), (t, (.001,)*3), (t + .15, (1,)*3)])
    bioskop(kam([(0, 12, 0, 2.3), (g_ - .1, 11.4, 0, 2.3), (C - .12, 6.4, .25, 2.15), (J - .16, 5.8, .3, 2.15), (J - .12, 5.8, .8, 2.15), (L - .16, 5, .8, 2.15), (L - .12, 11.8, 0, 2.35), (DUR(), 10.8, 0, 2.35)]))

jalan()
