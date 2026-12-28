"""Alat bantu gaya kartun: material datar, outline hitam, bentuk dasar, keyframe."""
import bpy, math
from mathutils import Vector, Matrix

def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]

_m = {}
def mat(h, flat=False, shade=("#b9bfd6")):
    k = (h, flat)
    if k in _m: return _m[k]
    m = bpy.data.materials.new(h); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out, em = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeEmission")
    l.new(em.outputs[0], out.inputs[0])
    if flat: em.inputs[0].default_value = lin(h)
    else:
        d, s, r = n.new("ShaderNodeBsdfDiffuse"), n.new("ShaderNodeShaderToRGB"), n.new("ShaderNodeValToRGB")
        d.inputs[0].default_value = (1, 1, 1, 1)
        r.color_ramp.interpolation = "CONSTANT"
        r.color_ramp.elements[0].color = lin(shade); r.color_ramp.elements[1].position = .3
        r.color_ramp.elements[1].color = (1, 1, 1, 1)
        x = n.new("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = "MULTIPLY"; x.inputs[0].default_value = 1
        l.new(d.outputs[0], s.inputs[0]); l.new(s.outputs[0], r.inputs[0]); l.new(r.outputs[0], x.inputs[6])
        x.inputs[7].default_value = lin(h); l.new(x.outputs[2], em.inputs[0])
    _m[k] = m; return m

def ink():
    if "ink" in _m: return _m["ink"]
    m = mat("#15131a", True).copy(); m.name = "ink"
    m.use_backface_culling = True; m.use_backface_culling_shadow = True
    _m["ink"] = m; return m

def finish(o, color, parent=None, line=.028, bevel=0, flat=False, smooth=True, shadow=True):
    o.data.materials.clear(); o.data.materials.append(mat(color, flat))
    if bevel:
        b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 5; b.limit_method = "ANGLE"
    if smooth and o.type == "MESH":
        for p in o.data.polygons: p.use_smooth = True
        if bevel: o.modifiers.new("wn", "WEIGHTED_NORMAL").keep_sharp = False
    if line:
        o.data.materials.append(ink())
        s = o.modifiers.new("o", "SOLIDIFY"); s.thickness = line; s.offset = 1
        s.use_flip_normals = True; s.material_offset = 1; s.use_rim = False
    o.visible_shadow = shadow
    if parent: o.parent = parent
    return o

def empty(loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new("e", None); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; o.parent = parent; return o

def _put(o, loc, rot, size):
    o.data.transform(Matrix.Diagonal((*size, 1))); o.location = loc
    o.rotation_euler = [math.radians(a) for a in rot]; return o

def box(loc, size, color, parent=None, rot=(0, 0, 0), bevel=.05, **k):
    bpy.ops.mesh.primitive_cube_add(size=1); return finish(_put(bpy.context.object, loc, rot, size), color, parent, bevel=bevel, **k)
def ball(loc, size, color, parent=None, rot=(0, 0, 0), **k):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=40, ring_count=24)
    return finish(_put(bpy.context.object, loc, rot, size), color, parent, **k)
def cyl(loc, r, h, color, parent=None, rot=(0, 0, 0), r2=None, bevel=.02, **k):
    bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r if r2 is None else r2, depth=h, vertices=48)
    return finish(_put(bpy.context.object, loc, rot, (1, 1, 1)), color, parent, bevel=bevel, **k)
def lid(loc, r, color, parent):
    import bmesh
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=40, ring_count=24); o = bpy.context.object
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.001], context="VERTS"); bm.to_mesh(o.data); bm.free()
    o.location = loc; return finish(o, color, parent, line=.018)
def tube(pts, r, color, parent=None, hooks=None, line=.028, smooth=True, **k):
    c = bpy.data.curves.new("t", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 8; c.use_fill_caps = True
    s = c.splines.new("BEZIER" if smooth else "POLY")
    if smooth:
        s.bezier_points.add(len(pts) - 1)
        for b, p in zip(s.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = "AUTO"
    else:
        s.points.add(len(pts) - 1)
        for b, p in zip(s.points, pts): b.co = (*p, 1)
    o = bpy.data.objects.new("t", c); bpy.context.collection.objects.link(o)
    if hooks:
        bpy.context.view_layer.update()
        for i, h in enumerate(hooks):
            m = o.modifiers.new(f"h{i}", "HOOK"); m.object = h; m.vertex_indices_set([i*3, i*3+1, i*3+2])
            m.matrix_inverse = h.matrix_world.inverted() @ o.matrix_world
    return finish(o, color, parent, line=line, smooth=False, **k)
def text(s, loc, size, color, parent=None, rot=(90, 0, 0), font=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../font/ArchivoBlack-Regular.ttf")):
    c = bpy.data.curves.new("x", "FONT"); c.body = s; c.size = size; c.align_x = "CENTER"; c.align_y = "CENTER"
    c.font = bpy.data.fonts.load(font, check_existing=True); c.extrude = .004
    o = bpy.data.objects.new("x", c); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]
    return finish(o, color, parent, line=0, flat=True, smooth=False, shadow=False)

def key(o, path, keys, fps, idx=-1, deg=False, interp="BEZIER"):
    """keys = [(detik, nilai), ...]"""
    for t, v in keys:
        if deg: v = [math.radians(a) for a in v] if hasattr(v, "__len__") else math.radians(v)
        if idx >= 0: getattr(o, path)[idx] = v
        else: setattr(o, path, v)
        o.keyframe_insert(path, index=idx, frame=t * fps + 1)
    ad = o.animation_data.action
    for layer in ad.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for f in bag.fcurves:
                    if f.data_path == path and (idx < 0 or f.array_index == idx):
                        for p in f.keyframe_points: p.interpolation = interp; p.handle_left_type = p.handle_right_type = "AUTO_CLAMPED"
