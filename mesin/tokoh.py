"""Tokoh dan akting untuk episode MCB vs ELCB."""
from toon import *
import random
FPS = 30
def K(o, p, k, **q): key(o, p, sorted(k, key=lambda x: x[0]), FPS, **q)
C, C2, NAVY = "#f7f2e6", "#ebe2cd", "#27407a"

class Rig:
    def __init__(s, **k): s.__dict__.update(k)

def arm(bd, sh, el, ha, color, r=.125):
    e = [empty(p, bd) for p in (sh, el, ha)]; bpy.context.view_layer.update()
    tube([x.matrix_world.translation for x in e], r, color, hooks=e); return e[1], e[2]
def fist(h, c="#ffffff", s=1):
    box((0, 0, .02), (.27*s, .25*s, .25*s), c, h, bevel=.09*s, line=.022)
    for k in range(3): box((0, -.125*s, (.09 - k*.075)*s), (.2*s, .05*s, .06*s), c, h, bevel=.022*s, line=.012)
def eyes(bd, xs, y, z, r, lidc, brow="#26262e", bw=.38, lash=False):
    looks, lids, brows = [], [], []
    for x in xs:
        ball((x, y, z), (r,)*3, "#ffffff", bd, line=.022); e = empty((x, y, z), bd); looks.append(e)
        ball((0, -r*.965, 0), (r*.4, r*.09, r*.4), "#17151c", e, line=0, flat=True); ball((r*.15, -r*1.05, r*.15), (r*.11, r*.03, r*.11), "#ffffff", e, line=0, flat=True, shadow=False)
        l = lid((x, y, z), r*1.115, lidc, bd); lids.append(l)
        if lash:
            for a in (-35, 0, 35): box((math.sin(math.radians(a))*r*1.05, -r*1.02, .02), (.025, .06, .07), "#1b1b22", l, rot=(35, a, 0), bevel=.006, line=0)
        b = empty((x, y - r*1.02, z + r*1.15), bd); box((0, 0, 0), (bw, .09, .085), brow, b, bevel=.035, line=.01); brows.append(b)
    return looks, lids, brows

def jeglek(loc, yaw=0, sit=True, cup=True):
    root = empty(loc, rot=(0, 0, yaw)); bd = empty((0, 0, 0), root)
    box((0, .06, 1.2), (1.5, .72, 2.36), C, bd, bevel=.1); box((0, -.2, 1.55), (1.5, .5, 1.12), C, bd, bevel=.1)
    for x in (-.42, .42):
        cyl((x, -.31, 2.23), .13, .05, "#aab4bf", bd, rot=(90, 0, 0), line=.018); box((x, -.345, 2.23), (.19, .02, .035), "#4a5560", bd, rot=(0, 35, 0), bevel=.005, line=0)
    box((0, .02, .5), (1.6, .86, .94), NAVY, bd, bevel=.1); box((0, -.43, .52), (.5, .04, .86), C2, bd, bevel=.015, line=.015)
    box((0, -.46, .62), (.24, .03, .16), "#2fbf5b", bd, bevel=.02, line=.015); box((0, -.44, .1), (1.62, .06, .13), "#1b1b22", bd, bevel=.02); box((0, -.48, .1), (.2, .04, .17), "#f2c230", bd, bevel=.02, line=.015)
    box((-.52, -.44, .7), (.46, .03, .15), "#f2c230", bd, bevel=.02, line=.014); text("SATPAM", (-.52, -.465, .7), .098, "#1b1b22", bd)
    cyl((.53, -.44, .7), .12, .04, "#f2c230", bd, rot=(90, 0, 0), line=.016); cyl((.53, -.465, .7), .06, .02, "#fff6c9", bd, rot=(90, 0, 0), line=.01)
    for x in (-.68, .68): box((x, 0, .97), (.34, .5, .08), "#f2c230", bd, bevel=.025, line=.02)
    box((0, .02, 2.39), (.62, .5, .08), "#30303a", bd, bevel=.02)
    lv = empty((0, .02, 2.38), bd, (18, 0, 0)); box((0, 0, .33), (.46, .26, .66), "#26262e", lv, bevel=.09); box((0, -.135, .5), (.3, .02, .06), "#5a5a68", lv, bevel=.008, line=0)
    looks, lids, brows = eyes(bd, (-.3, .3), -.4, 1.76, .235, "#e4d6ba")
    ball((0, -.56, 1.5), (.15, .14, .125), "#f0c9a4", bd, line=.022); mo = ball((0, -.46, 1.19), (.16, .04, .12), "#5a1620", bd, line=.02)
    ms = empty((0, -.55, 1.345), bd)
    for s in (-1, 1): ball((s*.17, 0, 0), (.21, .09, .085), "#26262e", ms, rot=(0, s*14, 0), line=.012); ball((s*.36, .02, -.045), (.09, .05, .05), "#26262e", ms, rot=(0, s*-22, 0), line=.012)
    for x in (-.57, .57): ball((x, -.445, 1.42), (.11, .02, .075), "#f7a9a0", bd, line=0, flat=True, shadow=False)
    for s in (-1, 1):
        if sit: tube([(s*.4, -.2, .12), (s*.45, -.72, .1), (s*.47, -.86, -.3), (s*.47, -.82, -.72)], .17, "#1f2f57", root); ball((s*.47, -.95, -.8), (.19, .32, .15), "#22222a", root)
        else: tube([(s*.38, 0, .1), (s*.42, 0, -.3), (s*.45, 0, -.7)], .17, "#1f2f57", root); ball((s*.47, -.13, -.8), (.2, .33, .15), "#22222a", root)
    eL, hL = arm(bd, (-.76, -.05, .86), (-1.02, -.4, .5), (-.78, -.78, .32), NAVY); eR, hR = arm(bd, (.76, -.05, .86), (1.05, -.42, .5), (.62, -.86, .62), NAVY)
    fist(hL); th = empty((.02, 0, .1), hL); ball((0, -.01, .15), (.075, .075, .16), "#ffffff", th, line=.02); fist(hR)
    if cup:
        cu = empty((-.02, -.2, .08), hR); cyl((0, 0, -.02), .165, .3, "#5b3218", cu, r2=.185); cyl((0, 0, .17), .188, .09, "#d8f1f7", cu, r2=.195, line=.02); cyl((0, 0, .2), .165, .04, "#7a4a26", cu, line=0, bevel=0)
        tube([(-.17, 0, .1), (-.31, 0, .07), (-.29, 0, -.09), (-.16, 0, -.1)], .03, "#d8f1f7", cu, line=.018); steam(cu, .3)
    r = Rig(root=root, bd=bd, lv=lv, looks=looks, lids=lids, brows=brows, mo=mo, ms=ms, eL=eL, hL=hL, eR=eR, hR=hR, th=th, half=1, wide=-48, mw=(.6, .02))
    K(th, "scale", [(0, (.6, .6, .35))]); return r

def steam(p, z, n=2, s=1, dur=14, off=0):
    for k in range(n):
        x = (-.08 + .15*k)*s; st = empty((x, 0, z), p); tube([(0, 0, 0), (.05*s, 0, .12*s), (-.04*s, 0, .26*s), (.03*s, 0, .4*s)], .02*s, "#ffffff", st, line=.01, flat=True, shadow=False)
        N = range(int(dur/.7)+1); K(st, "scale", [(t*.7 + k*.35, (1, 1, .25 if t % 2 else 1.1)) for t in N]); K(st, "location", [(t*.7 + k*.35, (x, 0, z - .03 if t % 2 else z + .06)) for t in N])

TEAL, HAIR = "#1f9e97", "#5a2f22"
def elsi(loc, yaw=0, legs=True):
    root = empty(loc, rot=(0, 0, yaw)); bd = empty((0, 0, 0), root)
    box((0, .06, 1.2), (1.66, .72, 2.3), "#ffffff", bd, bevel=.12); box((0, -.2, 1.55), (1.66, .5, 1.12), "#ffffff", bd, bevel=.12)
    box((0, .02, .5), (1.76, .86, .94), TEAL, bd, bevel=.12); box((0, -.43, .55), (.62, .04, .82), "#fff4d8", bd, bevel=.015, line=.015)
    for s in (-1, 1): box((s*.17, -.47, .93), (.3, .05, .13), "#ffffff", bd, rot=(0, s*24, 0), bevel=.03, line=.014)
    bt = box((0, -.48, .6), (.3, .09, .24), "#2f7fe0", bd, bevel=.04, line=.018); text("T", (0, -.532, .6), .19, "#ffffff", bd)
    box((-.58, -.44, .68), (.42, .03, .15), "#ffd23f", bd, bevel=.02, line=.014); text("KASIR", (-.58, -.465, .68), .1, "#1b1b22", bd)
    # rambut + sanggul
    box((0, .1, 2.36), (1.8, .95, .36), HAIR, bd, bevel=.16); 
    for s in (-1, 1): box((s*.88, .1, 1.85), (.16, .7, 1.1), HAIR, bd, bevel=.07); ball((s*.45, -.38, 2.3), (.46, .14, .17), HAIR, bd, rot=(0, s*16, 0)); ball((s*.95, -.25, 1.28), (.07, .07, .07), "#ffd23f", bd, line=.014)
    bn = empty((0, .1, 2.5), bd); ball((0, 0, .26), (.36, .34, .32), HAIR, bn); tube([(-.42, -.1, .5), (.42, -.1, .1)], .03, "#ffd23f", bn, line=.014)
    looks, lids, brows = eyes(bd, (-.33, .33), -.4, 1.72, .225, "#f6d9c2", brow=HAIR, bw=.3, lash=True)
    gl = empty((0, -.66, 1.7), bd)
    for s in (-1, 1): tube([(s*.33 + .31*math.cos(q*math.pi/12), 0, .31*math.sin(q*math.pi/12)) for q in range(25)], .034, "#d93a5b", gl, line=.012)
    tube([(-.05, 0, .06), (.05, 0, .06)], .03, "#d93a5b", gl, line=.01)
    ball((0, -.5, 1.44), (.09, .09, .075), "#f6c9ae", bd, line=.018); mo = ball((0, -.45, 1.2), (.17, .04, .14), "#8c1630", bd, line=.026)
    for x in (-.62, .62): ball((x, -.45, 1.36), (.12, .02, .08), "#ff9db0", bd, line=0, flat=True, shadow=False)
    if legs:
        for s in (-1, 1): tube([(s*.38, 0, .1), (s*.4, 0, -.35), (s*.4, 0, -.7)], .14, "#f6d9c2", root); ball((s*.42, -.12, -.8), (.18, .31, .14), "#d93a5b", root)
    eL, hL = arm(bd, (-.84, -.05, .86), (-1.1, -.4, .52), (-.75, -.82, .5), TEAL); eR, hR = arm(bd, (.84, -.05, .86), (1.1, -.42, .52), (.75, -.86, .5), TEAL); fist(hL); fist(hR)
    return Rig(root=root, bd=bd, bn=bn, gl=gl, looks=looks, lids=lids, brows=brows, mo=mo, ms=None, eL=eL, hL=hL, eR=eR, hR=hR, half=-22, wide=-62, mw=(.7, .12))

SKIN = "#c98a5b"
def voltan(loc, yaw=0, xray=False, sit=False, afro=False):
    """Mas Voltan. xray=True: versi siluet gelap dengan tulang (kilatan kesetrum)."""
    D = "#1a1d4f"; c = (lambda h: D) if xray else (lambda h: h); q = dict(flat=xray)
    root = empty(loc, rot=(0, 0, yaw)); bd = empty((0, 0, 0), root)
    ball((0, 0, 1.55), (.5, .36, .62), c("#ff8a2a"), bd, **q); box((0, 0, 1.12), (.86, .62, .34), c("#6b4a34"), bd, bevel=.12, **q)
    hd = empty((0, 0, 2.2), bd); cyl((0, 0, -.08), .14, .3, c(SKIN), hd, **q); ball((0, 0, .42), (.52, .46, .54), c(SKIN), hd, **q)
    for s in (-1, 1): ball((s*.52, 0, .38), (.1, .08, .15), c(SKIN), hd, **q)
    hair = empty((0, 0, 0), hd); af = empty((0, .05, .62), hd)
    random.seed(7)
    for i in range(46):
        a = i*2.399; ph = math.acos(1 - .98*(i + .5)/46); d = Vector((math.cos(a)*math.sin(ph), math.sin(a)*math.sin(ph), math.cos(ph)))
        if d.y < -.55 and d.z < .55: continue
        o = cyl((d.x*.47, .03 + d.y*.42, .47 + d.z*.5), .11, .34, c("#1d1a22"), hair, r2=.01, bevel=0, line=.016, **q); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    for i in range(34):
        a = i*2.399; ph = math.acos(1 - 1.35*(i + .5)/34); d = Vector((math.cos(a)*math.sin(ph), math.sin(a)*math.sin(ph), math.cos(ph)))
        if d.y < -.5 and d.z < .25: continue
        ball((d.x*.72, d.y*.62, d.z*.66), (.27,)*3, c("#1d1a22"), af, line=.022, **q)
    looks = lids = brows = []; mo = None
    if not xray:
        looks, lids, brows = eyes(hd, (-.2, .2), -.33, .48, .17, "#b87a4d", brow="#1d1a22", bw=.24)
        ball((0, -.47, .32), (.09, .09, .08), "#b87a4d", hd, line=.016); mo = ball((0, -.4, .13), (.17, .06, .14), "#5a1620", hd, line=.02)
        box((0, .06, .055), (.24, .05, .06), "#ffffff", mo, bevel=.015, line=0).location = (0, -.045, .075)
    else:   # tulang
        W = "#f4fbff"; b = dict(line=0, flat=True, shadow=False)
        ball((0, -.5, .47), (.36, .05, .36), W, hd, **b); box((0, -.52, .14), (.34, .05, .2), W, hd, bevel=.05, **b)
        for s in (-1, 1): ball((s*.15, -.56, .47), (.11, .03, .13), D, hd, **b)
        ball((0, -.56, .3), (.045, .03, .06), D, hd, **b)
        for x in (-.1, 0, .1): box((x, -.56, .13), (.02, .03, .13), D, hd, bevel=0, **b)
        tube([(0, -.4, 2.0), (0, -.42, 1.1)], .045, W, bd, **b)
        for k in range(4): tube([(-.32 + k*.03, -.36, 1.88 - k*.16), (0, -.43, 1.82 - k*.16), (.32 - k*.03, -.36, 1.88 - k*.16)], .035, W, bd, **b)
        box((0, -.4, 1.12), (.5, .05, .16), W, bd, bevel=.06, **b)
    for s in (-1, 1):
        if sit: pts = [(s*.24, -.1, 1.08), (s*.38, -.7, 1.12), (s*.46, -1.25, 1.06)]; ft = (s*.47, -1.36, 1.2)
        else: pts = [(s*.23, 0, 1.05), (s*.27, -.04, .6), (s*.27, 0, .16)]; ft = (s*.29, -.12, .1)
        tube(pts, .11, c(SKIN), root, **q); tube([pts[0], [(a+b_)/2 for a, b_ in zip(pts[0], pts[1])]], .185, c("#6b4a34"), root, **q)
        box(ft, (.27, .5, .1) if not sit else (.27, .1, .5), c("#2f7fe0"), root, bevel=.045, **q); ball((ft[0], ft[1] + (.0 if not sit else .08), ft[2] + (.09 if not sit else 0)), (.12, .2, .09) if not sit else (.12, .09, .2), c(SKIN), root, **q)
        if xray: tube([(p[0], p[1] - .16, p[2]) for p in pts], .04, "#f4fbff", root, line=0, flat=True, shadow=False)
    arms, free = {}, []
    for s, n in ((-1, "L"), (1, "R")):
        sh, el, ha = (s*.44, 0, 1.9), (s*.85, -.12, 1.62), (s*1.02, -.25, 1.25); r0 = Rig()
        e = [empty(p, bd) for p in (sh, el, ha)]; bpy.context.view_layer.update()
        o = tube([x.matrix_world.translation for x in e], .095, c(SKIN), hooks=e, **q); o.visible_shadow = not xray; free.append(o)
        ball((s*.47, 0, 1.88), (.21, .2, .2), c("#ff8a2a"), bd, **q); ball((0, 0, 0), (.14, .13, .15), c(SKIN), e[2], line=.022, **q)
        if xray: free.append(tube([x.matrix_world.translation + Vector((0, -.14, 0)) for x in e], .035, "#f4fbff", hooks=e, line=0, flat=True, shadow=False))
        arms[n] = e; 
    r = Rig(root=root, free=free, bd=bd, hd=hd, hair=hair, af=af, looks=looks, lids=lids, brows=brows, mo=mo, ms=None, eL=arms["L"][1], hL=arms["L"][2], eR=arms["R"][1], hR=arms["R"][2], half=-20, wide=-62, mw=(.7, .1))
    (hair if afro else af).scale = (.001,)*3; return r

def elektron(p=None, s=.2, helm=True):
    e = empty((0, 0, 0), p); ball((0, 0, 0), (s,)*3, "#ffd91a", e, line=.02)
    if helm: ball((0, .01, s*.42), (s*.98, s*.98, s*.66), "#ffffff", e, line=.016); box((0, -s*.75, s*.5), (s*1.1, s*.7, s*.14), "#ffffff", e, bevel=.015, line=.012)
    for x in (-.35, .35): ball((x*s, -s*.93, s*.08), (s*.13, s*.06, s*.2), "#17151c", e, line=0, flat=True, shadow=False)
    ball((0, -s*.93, -s*.32), (s*.24, s*.06, s*.13), "#8c1630", e, line=0, flat=True, shadow=False)
    return e
def petir(p, loc, rot, s, dur, n=0, lo=0, color="#ffe11a"):
    b = empty(loc, p, (0, rot, 0)); tube([(.12*s, 0, .3*s), (-.07*s, 0, .03*s), (.08*s, 0, -.03*s), (-.1*s, 0, -.33*s)], .04*s, color, b, line=.02, smooth=False, flat=True, shadow=False)
    K(b, "scale", [(max(0, lo) - .04, (.001,)*3)] + [(lo + f/FPS, (1.15,)*3 if (f//3 + n) % 2 else (.001,)*3) for f in range(0, int((dur-lo)*FPS), 3)] + [(dur, (.001,)*3)], interp="CONSTANT"); return b

# ---------- akting ----------
def tampil(r, ks):
    """Munculkan/sembunyikan tokoh; lengan bukan anak root, jadi ikut disembunyikan sendiri."""
    K(r.root, "scale", [(t, (1,)*3 if v else (.001,)*3) for t, v in ks], interp="CONSTANT")
    for o in r.free: K(o, "hide_render", [(t, not v) for t, v in ks], interp="CONSTANT")
def lihat(r, ks):
    for e in r.looks: K(e, "rotation_euler", [(t, (p, 0, y)) for t, p, y in ks], deg=True)
def mata(r, ks, blink=()):
    A = dict(h=r.half, w=r.wide, s=78); v = [(t, (A.get(a, a), 0, 0)) for t, a in ks]
    for b in blink:
        base = [x for t, x in v if t <= b][-1]; v += [(b - .07, base), (b, (78, 0, 0)), (b + .1, base)]
    for l in r.lids: K(l, "rotation_euler", v, deg=True)
def alis(r, ks):
    """(detik, naik, miring): miring + = khawatir, - = galak"""
    for i, b in enumerate(r.brows):
        x, y, z = b.location; s = -1 if i == 0 else 1
        K(b, "location", [(t, (x, y, z + u)) for t, u, _ in ks]); K(b, "rotation_euler", [(t, (0, s*m, 0)) for t, _, m in ks], deg=True)
def bicara(r, cues, big=1.0, rest=None):
    w, h = r.mw; c = rest or (w, 1, h); ks = [(0, c)]
    for t0, env in cues:
        ks += [(t0 - .04, c)] + [(t0 + i/FPS, (1 - .12*v, 1, h + big*v)) for i, v in enumerate(env) if i % 2 == 0] + [(t0 + len(env)/FPS + .06, c)]
        if r.ms: K(r.ms, "rotation_euler", [(t0 - .04, (0, 0, 0))] + [(t0 + i/FPS, (0, 5*v*(1 if (i//6) % 2 else -1), 0)) for i, v in enumerate(env) if i % 3 == 0] + [(t0 + len(env)/FPS + .06, (0, 0, 0))], deg=True)
    K(r.mo, "scale", ks)
def napas(o, dur, a=.012): K(o, "scale", [(i*.8, (1 + a, 1 + a, 1 - a*1.2) if i % 2 else (1, 1, 1)) for i in range(int(dur/.8) + 2)])
