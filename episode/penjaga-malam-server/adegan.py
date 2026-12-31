import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *
import bmesh
EKS.update(senang=(-54, .09, 6), marah=(-30, -.02, -22), curiga=(-26, .02, -12), sinis=(-10, .03, -10), sedih=(-26, .04, 26), ngantuk=(4, 0, 8))
RATA = dict(line=0, flat=True, shadow=False)
BAMBU, BAMBU2, HIJAU, TOSKA, TOSKA2, GELAP = "#e3b04b", "#b9832c", "#3f9a5f", "#35bfae", "#1f8c82", "#1b1636"
PINK, KUNING, MERAH = "#ff8fc0", "#ffd23f", "#ff4a4a"

def lempeng(pts, y0, y1, warna, parent=None, **k):
    """Lempeng dari titik (x, z), tebal dari y0 (depan) ke y1."""
    me = bpy.data.meshes.new("p"); b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; Z = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
    b.faces.new(A); b.faces.new(Z[::-1]); [b.faces.new((A[i], Z[i], Z[(i+1) % n], A[(i+1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); o = bpy.data.objects.new("p", me); S.collection.objects.link(o); return finish(o, warna, parent, smooth=False, **k)
def saklar(o, ks): K(o, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in ks], interp="CONSTANT")
def oval(loc, r, h, warna, p, r2=None, f=.62, **k): o = cyl(loc, r, h, warna, p, r2=r2, **k); o.data.transform(Matrix.Diagonal((1, f, 1, 1))); return o
def kedip(o, fase=0, tempo=.3, mati=None):
    k = [(i*tempo, (i + fase) % 3 != 0) for i in range(int(DUR()/tempo) + 2) if mati is None or i*tempo < mati]; saklar(o, k + ([(mati, 0)] if mati is not None else []))
def gelombang(loc, ts, warna="#ffe07a", R=2.0):
    """Cincin bunyi yang melebar di belakang tokoh."""
    for t in ts:
        for j in range(2):
            e = empty(loc); tube([(math.cos(i*math.pi/16), 0, math.sin(i*math.pi/16)) for i in range(33)], .035, warna, e, **RATA); a = t + j*.12
            K(e, "scale", [(0, (.001,)*3), (max(.01, a - .01), (.001,)*3), (a, (.5,)*3), (a + .4, (R,)*3), (a + .43, (.001,)*3)])

def tongtong(loc, yaw=0, s=1.0, tongkat=True):
    """Pak Tongtong: kentongan bambu bertopi hansip, celah kentongan di perut, pemukul di tangan kanan layar."""
    r = benda(loc, yaw, "tabung", 1.4, 2.5, BAMBU, lengan=HIJAU, kaki=HIJAU, sepatu="#22222a", kelopak="#c9973a", alis_="#f4f6f8", muka=.7, hidung="#d08a3a"); b = r.bd
    for z in (.1, 1.12): oval((0, .06, z), .735, .09, BAMBU2, b, line=.018, bevel=.03)
    box((0, r.fy - .0, .6), (.2, .1, .72), "#3a2208", b, bevel=.08, line=.02)
    oval((0, .06, 2.62), .74, .34, HIJAU, b, r2=.66, bevel=.08); oval((0, -.16, 2.46), .86, .08, "#2c6e44", b, f=.7); ball((0, -.44, 2.64), (.13, .05, .13), KUNING, b, line=.016)
    for q in (-1, 1): ball((q*.15, r.fy - .16, r.fz - .3), (.17, .07, .06), "#f4f6f8", b, rot=(0, q*14, 0), line=.014)
    r.tk = None
    if tongkat: p = empty((0, -.08, .05), r.hR); cyl((0, 0, .32), .055, .72, "#8a5a2b", p); ball((0, 0, .7), (.13,)*3, "#8a5a2b", p); r.tk = p
    r.root.scale = (s,)*3; r.mo.scale = (r.mw[0], 1, r.mw[1]); return r
def pukul(r, ts):
    """Pemukul diayun ke celah kentongan pada detik ts, badan ikut bergetar."""
    a, b = (1.12, -.6, 1.25), (.72, -.75, .62); k, q = [(0, a)], [(0, (0, 12, 0))]; g = [(0, (0, 0, 0))]
    for t in ts:
        k += [(max(.01, t - .13), (1.15, -.55, 1.5)), (t, b), (t + .14, a)]; q += [(max(.01, t - .13), (0, 30, 0)), (t, (0, -82, 0)), (t + .14, (0, 12, 0))]
        g += [(max(.02, t - .02), (0, 0, 0))] + [(t + .03 + i*.035, (0, (4 if i % 2 else -4)*(1 - i/6), 0)) for i in range(6)]
    K(r.hR, "location", k); K(r.eR, "location", [(t, (1.12, -.3, (z + .75)/2)) for t, (x, y, z) in k]); K(r.tk, "rotation_euler", q, deg=True); K(r.bd, "rotation_euler", g, deg=True); napas(r.bd, DUR())
def deret(a, b, d): return [a + i*d for i in range(max(1, int((b - a)/d)))]

def servi(loc, yaw=0, s=1.0, mati=None):
    """Bu Servi: rak server berol rambut, tiga laci berlampu di perut."""
    r = benda(loc, yaw, "kotak", 1.65, 2.75, TOSKA, lengan=TOSKA2, kaki=TOSKA2, sepatu=PINK, kelopak="#2aa294", alis_="#12443f", bulu=True, muka=.74); b = r.bd; r.led = []
    for i in range(3):
        z = .24 + i*.34; box((0, -.36, z), (1.36, .06, .27), GELAP, b, bevel=.03, line=.018); [box((-.52 + j*.13, -.4, z), (.05, .02, .15), "#4a4478", b, bevel=0, line=0) for j in range(5)]
        for j, c in enumerate(("#5dff8a", KUNING)): o = ball((.32 + j*.2, -.41, z), (.065, .03, .065), c, b, **RATA); kedip(o, i + j, .22 + .05*i, mati); r.led.append(o)
    for i, x in enumerate((-.5, 0, .5)): cyl((x, -.02, 2.86), .19, .62, PINK, b, rot=(90, 0, 0), line=.02); cyl((x, -.34, 2.86), .1, .04, "#ffffff", b, rot=(90, 0, 0), line=.012)
    r.root.scale = (s,)*3; r.mo.scale = (r.mw[0], 1, r.mw[1]); return r
def nining(loc, yaw=0, baju="#7a6ae0", rok="#4a3f8f", kulit="#d9a06a"):
    """Mbak Nining: hijab kuning, baju lengan panjang, rok panjang, sepatu merah muda."""
    r = orang(loc, yaw, baju=baju, celana=rok, kulit=kulit, sandal=PINK, hijab=KUNING)
    for o in r.free: o.data.materials[0] = mat(baju)
    cyl((0, 0, .72), .5, 1.0, rok, r.bd, r2=.37, bevel=.04); [ball((q*.27, -.14, .16), (.2, .33, .16), PINK, r.root) for q in (-1, 1)]
    for o in r.hd.children:
        if o.type == "MESH" and any(abs(o.location.y - y) < .004 for y in (-.33, -.47)): o.location.y -= .13
    for o in r.hd.children_recursive: o.visible_shadow = False
    r.half, r.wide = -52, -74; r.mo.scale = (.7, 1, .1); return r
def rumah(x, y, h, warna, i=0, mati=None):
    """Rumah tetangga: rak server beratap genteng."""
    e = empty((x, y, 0)); box((0, 0, h/2), (1.7, .9, h), warna, e, bevel=.05); lempeng([(-1.15, h - .05), (1.15, h - .05), (.0, h + .95)], -.6, .6, "#d9604a", e)
    for k in range(int(h/.42) - 1):
        z = .4 + k*.42; box((0, -.46, z), (1.4, .04, .3), GELAP, e, bevel=.02, line=.014)
        for j in range(3): o = ball((-.45 + j*.45, -.49, z), (.08, .03, .08), ("#5dff8a", KUNING, "#7df9ff")[(j + k + i) % 3], e, **RATA); kedip(o, i + j + k, .5 + .07*j, mati)
def kampung(mati=None):
    luar(waktu="malam", kota=False, tanah="#7a78c8")
    for i, (x, y, h, c) in enumerate(((-3.0, 4.2, 2.9, "#5a4fa8"), (-.9, 5.4, 3.6, "#6a5cc0"), (1.2, 4.6, 2.6, "#4f6ab8"), (3.3, 5.0, 3.4, "#5a4fa8"), (-5.0, 5.4, 3.4, "#4f6ab8"), (5.2, 4.4, 2.8, "#6a5cc0"))): rumah(x, y, h, c, i, mati)
    lempeng([(-9, 0), (9, 0), (9, .5), (-9, .5)], 3.2, 3.3, "#3b3480", None, line=.02)
    P = [(-4 + i*.8, 2.6, 4.75 - .45*math.sin((i % 5)/5*math.pi)) for i in range(11)]; tube(P, .02, "#15131a", line=0)
    for i, p in enumerate(P): ball((p[0], p[1], p[2] - .14), (.12, .12, .15), (KUNING, "#ff8a4a", PINK)[i % 3], line=.012, flat=True, shadow=False)

@adegan(1)      # server tumbang, penjaga tidak dipercaya
def satu():
    j, n, B = TD("1a", "jaga"), TD("1a", "nggak"), T0("1b"); kampung(); s = servi((1.15, .2, .8), 0, .85, mati=.5); s.root.rotation_euler = (0, math.radians(16), 0); ekspresi(s, [(0, "kaget"), (.6, "pusing")], kedip=False); pose(s, "LR", [(0, "samping")]); K(s.bd, "rotation_euler", [(0, (0, -14, 0)), (.45, (0, -14, 0)), (.75, (0, 4, 0)), (.95, (0, 0, 0))], deg=True); tatap(s, [(0, "depan"), (.7, "atas")]); asap(s.bd, 3.1, 1.8)
    w = papan("SERVER MATI", (1.15, -1.5, .28), 1.75, .42, MERAH, "#ffffff", .2); muncul(w, .7, B - .1)
    r = tongtong((-1.05, -.5, .84), 5, .85); ts = deret(j - .1, B - .1, .3); pukul(r, ts); gelombang((-1.05, .9, 1.6), ts[::2]); ekspresi(r, [(0, "kaget"), (j, "panik"), (n + .3, "sedih"), (B - .1, "panik")]); bicara(r, [ENV("1b")], big=1.3); pose(r, "L", [(0, "samping"), (j, "kepala"), (B, "depan")]); tatap(r, [(0, "kanan"), (j, "depan"), (n + .2, "kiri"), (n + .7, "kanan"), (B - .1, "depan")])
    kam([(0, 10.5, 1.1, 2.35), (j - .2, 10.2, 1.1, 2.35), (j + .1, 15.5, 0, 2.35), (B - .15, 15, 0, 2.35), (B + .15, 10.8, -.85, 2.3), (DUR(), 10.2, -.85, 2.3)])

@adegan(2)      # perkenalan Pak Tongtong
def dua():
    p, m, k = TD("2a", "program"), TD("2a", "masalah"), TD("2a", "mukul"); kampung()
    # pos ronda
    for x in (-1.9, 1.9): cyl((x, 1.5, 1.9), .09, 3.8, "#a8623a")
    lempeng([(-2.5, 3.75), (2.5, 3.75), (0, 4.75)], .9, 2.1, "#d9604a"); box((0, 1.6, .35), (3.9, 1.0, .16), "#a8623a"); box((0, .78, 4.12), (1.75, .1, .4), "#fff4d8"); text("POS RONDA", (0, .7, 4.12), .22, "#22222a")
    r = tongtong((0, -.4, .98)); masuk(r, .15, -4, .5); ts = [k + i*.38 for i in range(int((DUR() - k)/.38))]; pukul(r, ts); gelombang((0, .75, 1.8), ts, R=2.2); ekspresi(r, [(0, "senang"), (p, "curiga"), (m, "kaget"), (k + .8, "senang")]); pose(r, "L", [(0, "angkat"), (p, "pinggang"), (m, "muka"), (k, "pinggang")]); tatap(r, [(0, "depan"), (p, "kiri"), (p + .6, "kanan"), (m, "depan")])
    w = papan("PEMANTAU SERVER", (0, -1.6, .25), 2.5, .46, KUNING, ukuran=.22); muncul(w, p)
    kam([(0, 15.5, 0, 2.5), (p, 14.5, 0, 2.45), (k - .2, 14, 0, 2.4), (k + .1, 13.8, 0, 2.4), (DUR(), 13.6, 0, 2.4)])

@adegan(3)      # semua hal kecil dianggap gawat
def tiga():
    n, B, C_ = TD("3a", "naik"), T0("3b"), T0("3c"); kampung(); s = servi((1.05, .1, .84), -5, .86); r = tongtong((-1.05, -.3, .84), 8, .86)
    pukul(r, [.12, .4] + [B - .12, B + .16, B + .44]); gelombang((-1.05, .9, 1.7), [.12, .4, B - .12, B + .16]); ekspresi(r, [(0, "panik"), (n + .6, "marah"), (B - .1, "panik"), (C_, "sedih")]); bicara(r, [ENV("3a"), ENV("3b")], big=1.3); pose(r, "L", [(0, "depan"), (n, "angkat"), (B, "kepala"), (C_, "dada")]); tatap(r, [(0, "depan"), (n, "kanan"), (B, "depan"), (B + .6, (14, 26)), (C_, "kanan")])
    ekspresi(s, [(0, "tidur"), (.35, "kaget"), (n + .3, "ngantuk"), (B, "kaget"), (C_ - .15, "sinis")]); bicara(s, [ENV("3c")], big=1.2); goyang(s, tempo=.5, kuat=1.5); pose(s, "LR", [(0, "samping"), (C_ - .2, "pinggang")]); tatap(s, [(0, "depan"), (.4, "kiri"), (B, "bawah"), (C_ - .1, "kiri"), (C_ + .7, "depan")])
    t = empty((0, -1.6, .42)); box((0, 0, 0), (2.7, .1, .7), "#ffffff", t); ball((-1.0, -.09, 0), (.21, .06, .21), MERAH, t, line=.016); box((-.45, -.09, 0), (1.0, .05, .13), MERAH, t, bevel=.02, line=.012); text("+1°C", (.7, -.08, 0), .4, "#22222a", t); muncul(t, n - .1, B - .15)
    kam([(0, 15.2, 0, 2.3), (n, 14.6, 0, 2.3), (B - .06, 14.4, 0, 2.3), (B - .02, 14.2, 0, 2.3), (B + .5, 12.8, .15, 2.05), (C_ - .15, 12.6, .15, 2.05), (C_ + .15, 9.8, .95, 2.3), (DUR(), 9.4, .95, 2.35)])

@adegan(4)      # kamar Mbak Nining: seratus alarm
def empat():
    a, c, b, J = (TD("4a", x) for x in ("seratus", "capek", "bisu", "bisu")); J = T0("4b"); ruang("#4a3f8f", "#6a5a9a", lis="#2f2768", pola="garis")
    # jendela: Pak Tongtong di luar
    box((1.15, 2.5, 3.0), (1.7, .06, 2.1), "#1c2350", bevel=.02); [box((1.15 + q*.9, 2.4, 3.0), (.14, .14, 2.3), "#f4f0ff") for q in (-1, 1)]; [box((1.15, 2.4, 3.0 + q*1.1), (1.95, .16, .14), "#f4f0ff") for q in (-1, 1)]
    r = tongtong((1.12, 2.2, 2.42), 0, .52); ts = deret(.1, DUR() - .1, .3); pukul(r, ts); ekspresi(r, [(0, "panik")]); pose(r, "L", [(0, "kepala")]); box((1.15, 1.75, 1.72), (2.0, .3, .22), "#f4f0ff")
    gelombang((1.12, 2.42, 3.0), [t for t in ts if t < b][::2], R=.95)
    # ranjang
    box((-.45, 1.0, 1.35), (2.7, .2, 2.0), "#a8623a", bevel=.15); ball((-.45, .7, 1.75), (.85, .25, .5), "#ffffff"); o = nining((-.45, .1, -.35), 4); box((-.45, -.4, .72), (2.5, 1.5, 1.05), PINK, bevel=.25); box((-.45, -.55, 1.2), (2.55, 1.35, .22), "#fff0f8", bevel=.1); [ball((-1.3 + i*.55, -1.16, .55 + .25*(i % 2)), (.1, .03, .1), "#ffffff", **RATA) for i in range(4)]
    ekspresi(o, [(0, "kaget"), (a + .5, "sedih"), (c, "ngantuk"), (b, "marah"), (J, "sinis"), (T1("4b"), "tidur")]); bicara(o, [ENV("4b")]); goyang(o, tempo=.35, kuat=3); pose(o, "L", [(0, "kepala"), (b - .1, "diam")]); pose(o, "R", [(0, "kepala"), (b - .25, "depan"), (J, "diam")]); tatap(o, [(0, "kanan"), (a, (18, 24)), (c, "depan"), (b - .2, (20, 22)), (J - .1, "depan")])
    # ponsel dengan hitungan alarm
    h = empty((1.25, -.9, .95), rot=(0, 6, 0)); box((0, 0, 0), (1.05, .14, 1.65), GELAP, h, bevel=.1); box((0, -.08, 0), (.9, .02, 1.45), "#6fe0ff", h, bevel=.05, line=0, flat=True, shadow=False); K(h, "rotation_euler", [(i*.07, (0, 6 + (5 if i % 2 else -5), 0)) for i in range(int(b/.07))] + [(b, (0, 6, 0))], deg=True)
    text("ALARM", (0, -.11, .48), .2, GELAP, h); d = [(0, "1"), (a*.3, "9"), (a*.55, "23"), (a*.8, "48"), (a + .1, "76"), (a + .4, "100")]; angka((0, -.11, .02), d, .42, MERAH, h); x = empty((0, -.16, -.45), h); box((0, 0, 0), (.86, .05, .32), "#6b7680", x, bevel=.05, line=.014); text("BISU", (0, -.05, 0), .2, "#ffffff", x); muncul(x, b + .1)
    kam([(0, 14.6, .15, 2.2), (a, 14, .15, 2.15), (b, 13, .15, 2.05), (J - .1, 12.6, .1, 2.05), (J + .2, 11.8, .12, 2.0), (DUR(), 11.5, .12, 2.0)])

@adegan(5)      # penyimpanan penuh lalu tumbang
def lima():
    q, p, J = TD("5a", "simpan"), TD("5a", "penuh"), T0("5b"); H = T1("5b") + .4; kampung(mati=H); s = servi((.3, 0, .98), 0, 1, mati=H); ekspresi(s, [(0, "sedih"), (q, "kaget"), (p, "pusing"), (J, "panik"), (H + .1, "pusing")], kedip=False); bicara(s, [ENV("5b")], big=1.4); pose(s, "LR", [(0, "samping"), (q, "pinggang"), (J, "kepala"), (H, "angkat")]); tatap(s, [(0, "atas"), (p, "bawah"), (J - .1, "depan")])
    K(s.bd, "rotation_euler", [(i*.15, (0, (2 + 3*(i*.15 > J))*(1 if i % 2 else -1), 0)) for i in range(int(H/.15))] + [(H, (0, 0, 0))], deg=True)
    K(s.root, "scale", [(0, (1, 1, 1)), (q, (1.04, 1, 1)), (p, (1.18, 1.1, .98)), (J, (1.24, 1.15, .97)), (H - .3, (1.38, 1.2, .95)), (H, (1.0, 1, 1))]); K(s.root, "location", [(0, (.3, 0, .98)), (H - .25, (.3, 0, .98)), (H, (-.95, -.3, .85)), (H + .1, (-.95, -.3, 1.05)), (H + .2, (-.95, -.3, .85))]); K(s.root, "rotation_euler", [(0, (0, 0, 0)), (H - .25, (0, 0, 0)), (H, (0, 84, 0)), (H + .1, (0, 78, 0)), (H + .2, (0, 84, 0))], deg=True)
    # berkas data berjatuhan masuk ke kepala
    W = ("#ffffff", KUNING, "#7df9ff", PINK); N = int((H - .5)/.2)
    for i in range(N):
        e = empty((0, 0, -9)); t = .05 + i*.2; box((0, 0, 0), (.5, .12, .62), W[i % 4], e, bevel=.03); [box((0, -.08, .14 - k*.14), (.32, .02, .05), "#8a88b8", e, bevel=0, line=0) for k in range(3)]; x = .3 + .5*math.sin(i*2.3)
        K(e, "location", [(0, (x*1.6, -.1, 9)), (t, (x*1.6, -.1, 6.8)), (t + .5, (x, -.05, 3.95)), (t + .6, (.3, .1, 3.3))], interp="LINEAR"); K(e, "rotation_euler", [(t, (0, -50 + 30*(i % 4), 0)), (t + .5, (0, 0, 0))], deg=True); K(e, "scale", [(0, (1,)*3), (t + .6, (.001,)*3)], interp="CONSTANT")
    # berkas meledak keluar saat tumbang
    random.seed(4)
    for i in range(16): o = box((0, 0, 0), (.36, .06, .46), W[i % 4], bevel=.02, line=.016); a = random.uniform(-2, 2); K(o, "location", [(0, (0, 5, -9)), (H - .01, (0, 5, -9)), (H, (.8, -.6, 1.2)), (H + .35, (a*.7 + .3, -1.2, random.uniform(2.6, 4))), (H + .95, (a + .3, -1.6, .08))]); K(o, "rotation_euler", [(H, (0, 0, 0)), (H + .95, (1.5, 3*a, a))])
    g = empty((.3, -1.7, .32)); box((0, 0, 0), (2.9, .1, .56), GELAP, g); box((0, -.06, 0), (2.7, .02, .4), "#4a4478", g, bevel=0, line=0, flat=True, shadow=False); f = empty((-1.35, -.09, 0), g); box((1.35, 0, 0), (2.7, .02, .4), MERAH, f, bevel=0, line=0, flat=True, shadow=False); K(f, "scale", [(0, (.62, 1, 1)), (q, (.75, 1, 1)), (p, (.97, 1, 1)), (J + .3, (1, 1, 1))]); angka((0, -.13, 0), [(0, "TERISI 62%"), (q - .3, "TERISI 75%"), (q + .3, "TERISI 88%"), (p, "TERISI 97%"), (J + .3, "PENUH!")], .27, "#ffffff", g); K(g, "scale", [(0, (1,)*3), (H, (.001,)*3)], interp="CONSTANT")
    kam([(0, 14.8, .3, 2.5), (p, 14, .3, 2.45), (J, 12.4, .3, 2.45), (H - .25, 12, .3, 2.45)] + guncang(H - .02, .3, 2.2, 14.8, .18, 9) + [(DUR(), 14.4, .3, 2.1)])

def lonceng(loc, s, warna):
    e = empty(loc); cyl((0, 0, 0), .5*s, .75*s, warna, e, r2=.22*s, line=.02); cyl((0, 0, -.38*s), .56*s, .12*s, warna, e, line=.02); ball((0, 0, .42*s), (.13*s,)*3, warna, e, line=.016); ball((0, -.1*s, -.48*s), (.15*s,)*3, "#8a5a2b", e, line=.014); return e
@adegan(6)      # lautan lonceng
def enam():
    l, m, y, g = (TD("6a", x) for x in ("lelah", "semua", "yang", "tenggelam")); box((0, 9, 6), (46, .1, 40), "#2b1f6b", bevel=0, line=0, flat=True, shadow=False); ball((-1.3, 8.6, 6.6), (.9, .1, .9), "#fff2b8", **RATA); random.seed(8); [ball((random.uniform(-6, 6), 8.5, random.uniform(3, 11)), (.04,)*3, "#ffffff", **RATA) for i in range(30)]
    box((0, 0, -1.2), (30, 12, 1.4), "#c8871c", bevel=0)
    for j in range(6):          # baris ombak lonceng
        for i in range(8):
            x, yy = (i - 3.5)*.92 + (j % 2)*.46, 3.4 - j*.95; e = lonceng((x, yy, 0), .95, (KUNING, "#ffb83a", "#ffe27a")[(i + j) % 3]); f = i*.9 + j*1.7; z0 = .55 - .07*j
            K(e, "location", [(0, (x, yy, -2.2))] + [(.05 + .05*j + k*.35, (x, yy, z0 + .2*math.sin(f + k*1.1))) for k in range(int(DUR()/.35) + 2)]); K(e, "rotation_euler", [(k*.14, (0, 14 if (k + i) % 2 else -14, 0)) for k in range(int(DUR()/.14) + 2)], deg=True)
    r = benda((.1, 1.0, 1.0), 0, "bulat", 1.5, 1.6, MERAH, lengan="#c92f35", berkaki=False, kelopak="#d93a3a", muka=.6, pipi=None); cyl((0, .06, .16), .86, .16, "#d93a3a", r.bd); cyl((0, .06, 1.66), .12, .22, "#d93a3a", r.bd)
    ekspresi(r, [(0, "kaget"), (m, "sedih"), (y, "panik")]); pose(r, "LR", [(0, "samping"), (y, "angkat")]); goyang(r, tempo=.25, kuat=6); K(r.mo, "scale", [(i*.15, (1, 1, .9 if i % 2 else .3)) for i in range(int(DUR()/.15))])
    K(r.root, "location", [(0, (.1, 1.0, 1.35)), (l, (.1, 1.0, 1.25)), (m, (.1, 1.0, 1.4)), (y, (.1, 1.0, 1.15)), (g, (.1, 1.0, .5)), (g + .8, (.1, 1.0, -2.6))])
    w = empty((.1, -2.2, .55)); box((0, 0, 0), (3.0, .1, .62), "#ffffff", w); text("KELELAHAN ALARM", (0, -.07, 0), .26, MERAH, w); muncul(w, l - .1)
    kam([(0, 16, 0, 2.2), (m, 15.4, 0, 2.2), (y, 13.6, 0, 2.0), (DUR(), 13, 0, 1.9)])

@adegan(7)      # tiga batas
def tujuh():
    b, c, p, h = (TD("7a", x) for x in ("batas", "catat", "pesan", "bangun")); kampung(); r = tongtong((-1.2, -.5, .84), 8, .82, tongkat=False); ekspresi(r, [(0, "curiga"), (c, "biasa"), (p, "senang"), (h, "kaget")]); goyang(r, tempo=.4, kuat=3); pose(r, "L", [(0, "pinggang"), (c, "pegang"), (p, "pinggang"), (h, "angkat")]); pose(r, "R", [(0, "tunjuk"), (c, "pegang"), (p, "angkat"), (h, "angkat")]); tatap(r, [(0, "kanan"), (c, "bawah"), (c + .8, "depan"), (p, "kanan"), (h, "depan")]); lompat(r, [h + .1, h + .6, h + 1.1], .25)
    # papan ukur tiga warna, dibaca dari bawah ke atas
    G = empty((.98, .3, 0)); box((0, .1, 2.1), (2.15, .12, 3.5), GELAP, G, bevel=.08); [box((q*.8, .25, .3), (.14, .14, .7), "#a8623a", G) for q in (-1, 1)]
    for i, (z, w, t, tt) in enumerate(((1.02, "#33c95a", c, "CATAT"), (2.1, KUNING, p, "KIRIM PESAN"), (3.18, MERAH, h, "BANGUNKAN!"))):
        redup = box((0, -.0, z), (1.95, .08, .98), ("#1f5a3a", "#7a6420", "#6e2530")[i], G, bevel=.05); e = empty((0, -.07, z), G); box((0, 0, 0), (1.95, .1, .98), w, e, bevel=.05); text(tt, (0, -.07, -.28), .235, "#22222a" if i == 1 else "#ffffff", e); muncul(e, t)
        k = empty((0, -.12, .18), e)
        if i == 0: [box((q*.2, 0, 0), (.38, .06, .46), "#ffffff", k, rot=(0, 0, q*12), bevel=.02, line=.016) for q in (-1, 1)]; [box((q*.2, -.06, .1 - j*.1), (.24, .02, .03), "#8a88b8", k, bevel=0, line=0) for q in (-1, 1) for j in range(3)]
        if i == 1: box((0, 0, 0), (.7, .06, .44), "#ffffff", k, bevel=.03, line=.018); tube([(-.33, -.05, .2), (0, -.05, -.04), (.33, -.05, .2)], .02, "#22222a", k, smooth=False, line=0)
        if i == 2: l = lonceng((0, -.08, .04), .55, KUNING); l.parent = k; K(l, "rotation_euler", [(j*.1, (0, 18 if j % 2 else -18, 0)) for j in range(int(DUR()/.1) + 1)], deg=True)
    for i, z in enumerate((1.56, 2.64)): x = box((0, -.12, z), (2.3, .1, .09), "#ffffff", G, bevel=.02); K(x, "scale", [(0, (.001, 1, 1)), (max(.01, b - .1 + i*.15), (.001, 1, 1)), (b + .15 + i*.15, (1, 1, 1))])
    # benda di tangan: buku, surat, pemukul
    k1 = empty((.12, -.12, .12), r.hR); box((0, 0, .1), (.6, .08, .7), "#33c95a", k1, bevel=.03); muncul(k1, c, p - .15); k2 = empty((0, -.1, .2), r.hR); box((0, 0, .1), (.66, .06, .44), "#ffffff", k2, bevel=.03); tube([(-.3, -.05, .28), (0, -.05, .06), (.3, -.05, .28)], .02, "#22222a", k2, smooth=False, line=0); muncul(k2, p, h - .15); k3 = empty((0, -.08, .05), r.hR); cyl((0, 0, .32), .055, .72, "#8a5a2b", k3); ball((0, 0, .7), (.13,)*3, "#8a5a2b", k3); muncul(k3, h); gelombang((-1.12, .2, 1.9), [h + .1, h + .6, h + 1.1], R=1.6)
    kam([(0, 15.2, 0, 2.45), (c, 14.8, 0, 2.45), (DUR(), 14.3, 0, 2.45)])

@adegan(8)      # ponsel penonton
def delapan():
    m, a = TD("8a", "mati"), TD("8a", "aman"); sinar("#6a4fd0", "#5a41bd", z=2.4); box((0, 0, -.1), (40, 14, .2), "#3b2f8f", bevel=0); o = nining((-1.2, -.3, 0), 8, "#ff8fc0", "#27407a"); ekspresi(o, [(0, "panik"), (m, "biasa"), (m + .9, "senang")]); goyang(o, tempo=.4, kuat=3); pose(o, "R", [(0, "samping"), (m - .1, "tunjuk"), (m + .5, "depan"), (m + .9, "tunjuk"), (a, "jempol")]); pose(o, "L", [(0, "kepala"), (m, "pinggang")]); tatap(o, [(0, "kanan"), (a + .4, "depan")])
    h = empty((.75, .2, 2.05)); box((0, 0, 0), (2.0, .2, 3.7), GELAP, h, bevel=.18); box((0, -.11, 0), (1.8, .02, 3.4), "#cfe9ff", h, bevel=.1, line=0, flat=True, shadow=False); K(h, "rotation_euler", [(i*.09, (0, 2.5 if i % 2 else -2.5, 0)) for i in range(int(m/.09))] + [(m, (0, 0, 0))], deg=True)
    for i, (t, w) in enumerate((("DISKON!", "#ff8a4a"), ("AYO MAIN!", "#5fd08a"), ("GOSIP BARU", PINK))):
        z = 1.2 - i*.68; e = empty((0, -.22, z), h); box((0, 0, 0), (1.6, .1, .54), w, e, bevel=.1); text(t, (.0, -.07, 0), .2, "#ffffff", e); ball((.72, -.08, .24), (.12, .05, .12), MERAH, e, line=.014); q = m + .15 + i*.3
        K(e, "location", [(0, (0, -.22, z)), (q, (0, -.22, z)), (q + .3, (3.6, -.6, z + .9))]); K(e, "rotation_euler", [(q, (0, 0, 0)), (q + .3, (0, 60, 0))], deg=True); K(e, "scale", [(0, (.001,)*3), (.1 + i*.25, (.001,)*3), (.22 + i*.25, (1.15,)*3), (.32 + i*.25, (1,)*3), (q + .3, (1,)*3), (q + .33, (.001,)*3)])
    e = empty((0, -.24, -1.0), h); box((0, 0, 0), (1.7, .12, .7), "#2f6fe0", e, bevel=.1); text("PERINGATAN\nKEAMANAN".split("\n")[0], (.0, -.08, .14), .18, "#ffffff", e); text("KEAMANAN", (0, -.08, -.14), .2, KUNING, e); K(e, "location", [(0, (0, -.24, -1.0)), (a - .15, (0, -.24, -1.0)), (a + .2, (0, -.4, -.3))]); K(e, "scale", [(0, (1,)*3), (a - .15, (1,)*3), (a + .2, (1.15,)*3), (a + .7, (1.08,)*3), (a + 1.2, (1.15,)*3)])
    p = empty((.75, -.35, 2.75)); lempeng([(-.42, .4), (0, .55), (.42, .4), (.38, -.1), (0, -.5), (-.38, -.1)], -.08, .08, "#33c95a", p); tube([(-.18, -.14, .02), (-.04, -.14, -.14), (.22, -.14, .2)], .055, "#ffffff", p, smooth=False, line=0); muncul(p, a + .15, None, .95)
    kam([(0, 15.4, 0, 2.3), (m, 14.8, 0, 2.3), (a, 14.6, 0, 2.3), (DUR(), 14, 0, 2.3)])

@adegan(9)      # sekali bunyi, semua bangun
def sembilan():
    b, m, B, C_, D = TD("9a", "bunyi"), TD("9a", "semua"), T0("9b"), T0("9c"), T0("9d"); kampung(); s = servi((-1.45, .3, .76), 8, .78); r = tongtong((-.02, -.5, .8), 0, .8); o = nining((1.78, .1, 0), -8); o.root.scale = (.92,)*3; masuk(o, m, 4, .4)
    pukul(r, [b]); gelombang((.02, .9, 1.6), [b], R=2.4); ekspresi(r, [(0, "curiga"), (b, "kaget"), (B, "biasa"), (C_ - .1, "senang"), (D + .5, "sedih")]); bicara(r, [ENV("9c")], big=1.3); pose(r, "L", [(0, "pinggang"), (C_ - .1, "angkat"), (D + .4, "dada")]); lompat(r, [C_ + .05, C_ + .55, C_ + 1.05], .3); tatap(r, [(0, "kiri"), (b, "depan"), (B, "kanan"), (C_, "depan"), (D, "kiri")])
    ekspresi(s, [(0, "tidur"), (b + .15, "kaget"), (C_ + .6, "ngantuk"), (D - .15, "sinis")]); bicara(s, [ENV("9d")], big=1.2); goyang(s, tempo=.6, kuat=2); pose(s, "LR", [(0, "samping"), (b + .15, "angkat"), (B, "samping"), (D - .2, "pinggang")]); tatap(s, [(0, "depan"), (B, "kanan"), (D + .8, "depan")])
    ekspresi(o, [(0, "kaget"), (C_ + .5, "senang")]); bicara(o, [ENV("9b")]); goyang(o, tempo=.35, kuat=3); pose(o, "LR", [(0, "kepala"), (B - .1, "depan"), (C_ + .5, "angkat")]); tatap(o, [(0, "kiri"), (C_ + .5, "atas"), (D, "kiri")])
    for i, (x, z, w) in enumerate(((-2.1, 8.0, PINK), (2.1, 8.2, KUNING), (0, 8.5, "#7df9ff"), (-3.6, 8.3, "#5dff8a"), (3.6, 8.1, "#ff8a4a"))):     # kembang api
        e = empty((x, 7.5, z)); [tube([(.35*math.cos(q*math.pi/6), 0, .35*math.sin(q*math.pi/6)), (1.0*math.cos(q*math.pi/6), 0, 1.0*math.sin(q*math.pi/6))], .06, w, e, **RATA) for q in range(12)]; k = [(0, (.001,)*3)]
        for n in range(5):
            t = C_ + .1 + i*.22 + n*1.1
            if t < DUR(): k += [(t, (.001,)*3), (t + .25, (1.1,)*3), (t + .7, (1.3,)*3), (t + .75, (.001,)*3)]
        K(e, "scale", k)
    kam([(0, 16, 0, 2.4), (b - .1, 15.4, 0, 2.4), (m, 16.6, 0, 2.5), (D - .2, 16.4, .05, 2.55), (D + .1, 12, -.8, 2.2), (DUR(), 11.4, -.8, 2.2)])

jalan()
