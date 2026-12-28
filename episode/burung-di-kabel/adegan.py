import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../mesin")); from studio import *

def atas_kampung(waktu="siang"):
    """Dua kabel PLN di atas atap rumah: bawah z=2.6 (tempat Cipto), atas z=4.35."""
    luar(z=-3, waktu=waktu)
    for z in (2.6, 4.35): kabel([(-8, 0, z + .12), (0, 0, z), (8, 0, z + .12)], "#2b2b33", .055)
    box((3.3, .5, 1), (.34, .34, 12), "#9aa3ab"); box((3.3, .3, 4.1), (.2, .2, 2.2), "#6b7680")
    for z in (2.6, 4.35): cyl((3.3, .02, z - .02), .13, .3, "#a8552f")

@adegan(1)      # dokumenter: teropong lalu Cipto
def satu():
    atas_kampung(); c = burung((0, 0, 2.64)); J = T0("1b")
    ekspresi(c, [(0, "ngantuk"), (J - .1, "senang"), (T1("1b"), "ngantuk")]); bicara(c, [ENV("1b")]); goyang(c, kuat=2, tempo=.8)
    tatap(c, [(0, "kiri"), (1.6, "kanan"), (J - .2, "depan")]); kam([(0, "sangat_lebar", 0, 2.6), (2.2, "lebar", 0, 3.0), (J - .25, "sedang", 0, 3.1), (J + .1, "dekat", 0, 3.35), (DUR(), "dekat", 0, 3.35)])

@adegan(2)      # dua kaki, satu kabel
def dua():
    atas_kampung(); c = burung((0, 0, 2.64)); ekspresi(c, [(0, "curiga"), (TD("2a", "kaki"), "biasa")]); goyang(c, kuat=1.5, tempo=.8); k = TD("2a", "kaki"); j = TD("2b", "jalan")
    tatap(c, [(0, "depan"), (k - .1, "bawah"), (j - .2, "bawah"), (j, "atas")]); [panah((x, -.4, 2.15), s, k + i*.15, j - .5, "#33c95a", .8) for i, (x, s) in enumerate(((-.55, -50), (.55, -130)))]
    papan("20.000 V", (0, -.3, 1.45), 1.5, .5, "#ffe14a", ukuran=.24); e = papan("SAMA!", (0, -.35, 1.0), 1.0, .42, "#33c95a", "#ffffff", .22); muncul(e, k + .5, j - .4)
    g = papan("0 V", (0, -.2, .2), 1.1, .5, "#5bb0c9", "#ffffff", .26); muncul(g, j - .3); [panah((x, -.3, .85), 90, j + .1 + i*.12, None, "#ff3b30", .7) for i, x in enumerate((-.6, .6))]
    kam([(0, "sedang", 0, 3.1), (k - .3, "sedang", 0, 3.0), (k + .2, 10.5, 0, 2.75), (j - .4, 10.2, 0, 2.75), (j + .2, 13.5, 0, 2.15), (DUR(), 13, 0, 2.15)])

@adegan(3)      # di dalam kabel
def tiga():
    box((0, 3, 3), (30, .1, 20), "#e08a45", bevel=0, line=0); box((0, 2.9, 5.6), (30, .4, 1.1), "#3a3a45", bevel=0); box((0, 0, -.3), (30, 8, .6), "#b9662c", bevel=0); box((0, -4.2, -.35), (30, .4, .5), "#3a3a45", bevel=0)
    for i in range(9): s = box((i*2.2, 2.85, 3.0), (1.2, .04, .14), "#f2a765", bevel=.03, line=0, flat=True, shadow=False); K(s, "location", [(0, (i*2.2 - 6, 2.85, 1.2 + (i % 4)*1.0)), (DUR(), (i*2.2 - 6 + 5*DUR()*.6, 2.85, 1.2 + (i % 4)*1.0))], interp="LINEAR")
    papan("LURUS\nTERUS", (.98, 1.6, 3.4), 1.5, .8, "#33c95a", "#ffffff", .24); papan("LEWAT\nBURUNG", (-.98, 1.6, 3.4), 1.5, .8, "#e23b32", "#ffffff", .2)
    m, l = TD("3a", "muter"), TD("3a", "lurus"); r = benda((-.1, -.4, .98), 0, "bulat", 1.6, 1.6, "#ffd91a", lengan="#e0b000", kaki="#e0b000", muka=.5, kelopak="#f0c400"); ball((0, .1, 1.5), (.6, .42, .3), "#ffffff", r.bd); box((0, -.3, 1.4), (.8, .3, .08), "#ffffff", r.bd, bevel=.03)
    ekspresi(r, [(0, "kaget"), (m, "marah"), (l - .1, "kaget")]); bicara(r, [ENV("3a")], big=1.2); goyang(r, tempo=.3, kuat=5); pose(r, "L", [(0, "pinggang"), (m - .15, "tunjuk"), (l - .1, "pinggang")]); pose(r, "R", [(0, "diam"), (l - .1, "tunjuk")]); tatap(r, [(0, "depan"), (m, "kiri"), (m + .6, "depan"), (l, "kanan"), (l + .7, "depan")]); lompat(r, [l + .1, l + .7], .35)
    for i in range(7): e = elektron(s=.3); a = i*.55 - 1.2; K(e, "location", [(0, (-4.5 + 0, 1.0, .35))] + [(max(.01, a + k*.25), (-4 + k*.8, 1.0, .35 + (.25 if k % 2 else 0))) for k in range(12) if a + k*.25 > 0], interp="LINEAR")
    kam([(0, "sedang", 0, 2.3), (DUR(), 10.5, 0, 2.2)])

@adegan(4)      # ngulet lalu kesetrum
def empat():
    atas_kampung(); c = burung((0, 0, 2.64)); x = burung((0, 0, 2.64), warna="#1a1d4f", perut="#7df9ff", paruh="#f4fbff"); g = TD("4a", "ngulet"); p = TD("4b", "pegel"); H = T1("4b") + .05
    tampil(x, [(0, 0), (H, 1), (H + .1, 0), (H + .2, 1), (H + .32, 0)]); tampil(c, [(0, 1), (H, 0), (H + .1, 1), (H + .2, 0), (H + .32, 1)])
    ekspresi(c, [(0, "ngantuk"), (g, "tidur"), (p, "senang"), (H, "kaget")]); ekspresi(x, [(0, "kaget")]); bicara(c, [ENV("4b")], big=1.5); K(c.bd, "rotation_euler", [(0, (0, 0, 0)), (g, (0, 0, 0)), (g + .5, (-12, 6, 0)), (p, (-12, -4, 0)), (H, (0, 0, 0))], deg=True)
    for r in (c, x): K(r.sL, "rotation_euler", [(0, (0, 0, 0)), (g, (0, 0, 0)), (g + .5, (0, 75, 0)), (p, (0, 95, 0)), (H, (0, 100, 0))], deg=True); K(r.sR, "rotation_euler", [(0, (0, 0, 0)), (g, (0, 0, 0)), (g + .5, (0, -75, 0)), (p, (0, -110, 0)), (H - .05, (0, -172, 0)), (DUR(), (0, -172, 0))], deg=True); K(r.sR, "scale", [(0, (1,)*3), (p, (1,)*3), (H - .05, (1, 1, 1.35))])
    tanda("!", (1.3, -.6, 4.0), p + .1, H, .7); [petir(None, (a, -.9, z), q, 1.4, DUR(), i, lo=H) for i, (a, z, q) in enumerate(((.55, 4.3, 10), (-.8, 3.6, -30), (1.1, 3.2, 30), (-.5, 2.5, 15)))]
    kam([(0, "sedang", 0, 3.3), (g + .3, "sedang", 0, 3.3), (H - .1, 9.5, .1, 3.6)] + guncang(H, .1, 3.5, 9.5, .16, 9))

@adegan(5)      # gosong
def lima():
    atas_kampung(); c = burung((0, 0, 2.64), warna="#33323c", perut="#4a4854", paruh="#8a6a3a"); asap(c.bd, 1.35, 1.8); b = TD("5a", "jembatan"); J = T0("5b")
    ekspresi(c, [(0, "kaget"), (1.0, "pusing"), (J - .1, "sedih")]); bicara(c, [ENV("5b")]); K(c.bd, "rotation_euler", [(i*.5, (3, 7 if i % 2 else -7, 0)) for i in range(int(DUR()/.5) + 2)], deg=True); tatap(c, [(0, "depan"), (1.2, "atas"), (J - .1, (10, -22)), (T1("5b") - .2, "depan")])
    m = panah((1.25, -.4, 3.45), -90, b - .3, J - .2, "#ffe11a", 1.2); q = papan("JEMBATAN\nLISTRIK", (0, -.4, 1.95), 1.9, .95, "#ffe11a", ukuran=.26); muncul(q, b, J - .2)
    kam([(0, "dekat", 0, 3.4), (b, "sedang", 0, 3.4), (J - .3, "sedang", 0, 3.4), (J, 7.5, 0, 3.35), (DUR(), 7, 0, 3.35)])

@adegan(6)      # layangan
def enam():
    luar(z=0); kabel([(-8, 0, 6.5), (8, 0, 6.5)], "#2b2b33", .06); kabel([(-8, .3, 7.1), (8, .3, 7.1)], "#2b2b33", .06); v = orang((-.75, -.2, 0), 10, model="cepak"); w, l, J = TD("6a", "tanah"), TD("6a", "lewat"), T0("6b")
    ly = empty((1.35, -.15, 5.75), rot=(0, 28, 0)); a = box((0, 0, 0), (.85, .05, .85), "#ff4a6e", ly, rot=(0, 45, 0), bevel=.01); [box((0, -.04, 0), z, "#8a5a2b", ly, bevel=0, line=0) for z in ((.05, .02, 1.15), (1.15, .02, .05))]; tube([(0, 0, -.6), (.12, 0, -.95), (-.08, 0, -1.25)], .035, "#ffd23f", ly); K(ly, "rotation_euler", [(i*.6, (0, 28 + (6 if i % 2 else -6), 0)) for i in range(int(DUR()/.6) + 2)], deg=True)
    H = (.35, -.6, 2.75); tube([H, (.95, -.4, 4.2), (1.3, -.2, 5.5)], .018, "#ffffff", line=.012); K(v.hR, "location", [(0, (1.1, -.25, 2.72))]); K(v.eR, "location", [(0, (.95, -.15, 2.2))]); pose(v, "L", [(0, "samping"), (J - .2, "dada")])
    ekspresi(v, [(0, "senang"), (w, "biasa"), (l, "kaget"), (J + .5, "panik")]); tatap(v, [(0, (-22, 24)), (w - .1, "bawah"), (w + .8, (-22, 24)), (J - .3, "depan")]); bicara(v, [ENV("6b")]); goyang(v, kuat=1.5); t = papan("TANAH = 0 V", (.75, -1.4, .35), 1.7, .45, "#5bb0c9", "#ffffff", .2); muncul(t, w)
    jalur = [Vector(p) for p in ((1.3, -.6, 5.5), (.95, -.8, 4.2), H, (-.4, -.9, 1.9), (-.7, -.9, 1.1), (-.6, -.9, .15))]
    for i in range(6):      # arus merayap turun lewat benang dan badan
        d = ball((0, 0, 0), (.1,)*3, "#ffe11a", line=.02, flat=True, shadow=False); s = l - .3 + i*.16; K(d, "location", [(0, jalur[0])] + [(s + k*.16, p) for k, p in enumerate(jalur)], interp="LINEAR"); K(d, "scale", [(0, (.001,)*3), (s, (1,)*3), (s + .8, (.001,)*3)], interp="CONSTANT")
    kam([(0, "lebar", .1, 3.0), (l + .9, "lebar", .1, 2.95), (J - .25, "lebar", .1, 2.9), (J + .1, 7.8, -.55, 2.75), (DUR(), 7.2, -.55, 2.75)])

@adegan(7)      # pesan aman, lalu Cipto kapok
def tujuh():
    luar(z=0, waktu="sore"); r = orang((-.95, -.2, 0), 8); a, j, p, J = TD("7a", "tiga"), TD("7a", "jangan"), TD("7a", "pln"), T0("7b"); ekspresi(r, [(0, "biasa"), (j, "sedih"), (p, "senang")]); goyang(r, kuat=2); pose(r, "R", [(0, "samping"), (a - .1, "tunjuk"), (j, "dada"), (p, "jempol")]); pose(r, "L", [(0, "samping")]); tatap(r, [(0, "depan"), (a, "kanan"), (p, "depan")])
    m = papan("JARAK AMAN\n3 METER", (.72, 0, 2.65), 1.5, .9, "#ffe14a", ukuran=.19); muncul(m, a - .1, j - .1); x = papan("JANGAN\nAMBIL SENDIRI", (.72, 0, 2.65), 1.5, .9, "#e23b32", "#ffffff", .155); muncul(x, j, p - .1); h = papan("PLN\n123", (.78, 0, 2.7), 1.35, 1.15, "#2f7fe0", "#ffffff", .4); muncul(h, p)
    kabel([(-8, 0, 10), (8, 0, 10)], "#2b2b33", .055); c = burung((0, 0, 10.05), warna="#33323c", perut="#4a4854", paruh="#8a6a3a"); asap(c.bd, 1.35, 1.6); ekspresi(c, [(0, "ngantuk"), (J, "sinis"), (J + 2.2, "sedih")]); bicara(c, [ENV("7b")]); goyang(c, kuat=3, tempo=.6)
    kam([(0, "sedang", 0, 2.4), (J - .24, 11, 0, 2.5), (J - .2, "sedang", 0, 10.7), (DUR(), "dekat", 0, 10.75)])

jalan()
