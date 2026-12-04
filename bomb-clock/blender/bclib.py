"""Shared Blender library for The Bomb Clock in Your Eyes.

Everything is drawn in the film's inks as flat toon tones; the halftone screen is added later by the shared
riso print pass (remotion), so a tone here is "how much ink", not a texture.

Ink model (same as the print shader): a tint of ink k at coverage c is  paper^(1-c) * ink^c  per sRGB channel,
and several inks multiply. Materials emit those exact colours under the Standard view transform.
"""
import bpy, bmesh, math, json, os
from mathutils import Vector

ROOT = '/home/user/bomb-clock'
HEX = {'PAPER': 'EFE8D8', 'PAPER_DEEP': 'D9CFBA', 'INK': '16130F', 'AMBER': 'FF5A1F', 'BLUE': '2F5DA8'}
def srgb(h): return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def lin(c): return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
P = srgb(HEX['PAPER'])
def tint(**cov):
    """sRGB colour of paper printed with inks at the given coverages, e.g. tint(BLUE=.6, INK=.2)."""
    out = list(P)
    for ink, c in cov.items():
        k = srgb(HEX[ink])
        out = [o * (ki / pi) ** c for o, ki, pi in zip(out, k, P)]
    return [min(1.0, max(0.0, o)) for o in out]
def L(**cov): return lin(tint(**cov)) + [1.0]

# ------------------------------------------------------------------ scene setup
def reset_scene():
    """Clear the current scene in place (keeps add-ons such as the MCP server alive), then set render defaults."""
    s = bpy.context.scene
    for ob in list(bpy.data.objects): bpy.data.objects.remove(ob, do_unlink=True)
    for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights, bpy.data.images, bpy.data.curves, bpy.data.node_groups):
        for d in list(coll):
            if d.users == 0 or coll is not bpy.data.images: coll.remove(d)
    for c in list(bpy.data.collections): bpy.data.collections.remove(c)
    for ls in list(bpy.data.linestyles): bpy.data.linestyles.remove(ls)
    s.render.engine = 'BLENDER_EEVEE'
    s.eevee.taa_render_samples = 16
    s.eevee.use_gtao = False; s.eevee.use_bloom = False; s.eevee.use_ssr = False
    s.render.film_transparent = True
    s.render.filter_size = 1.0
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    s.view_settings.exposure = 0.0; s.view_settings.gamma = 1.0
    s.display_settings.display_device = 'sRGB'
    s.render.fps = 30
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    s.render.image_settings.color_depth = '8'
    w = bpy.data.worlds.get('World') or bpy.data.worlds.new('World'); s.world = w; w.use_nodes = True
    bg = w.node_tree.nodes.get('Background')
    bg.inputs[0].default_value = (0, 0, 0, 1)   # no ambient: the sun alone shapes the toon bands
    bg.inputs[1].default_value = 0.0
    return s

def freestyle(s, thickness=1.2):
    s.render.use_freestyle = True
    s.render.line_thickness_mode = 'ABSOLUTE'; s.render.line_thickness = thickness
    vl = s.view_layers[0]; fs = vl.freestyle_settings
    for ls in list(fs.linesets): fs.linesets.remove(ls)
    return fs

def lineset(fs, name, collection=None, visible_only=True, silhouette=True, crease=True, border=False, thickness=1.2, color='INK'):
    ls = fs.linesets.new(name)
    ls.select_by_visibility = visible_only
    if visible_only: ls.visibility = 'VISIBLE'
    ls.select_by_edge_types = True
    ls.select_silhouette = silhouette; ls.select_crease = crease; ls.select_border = border
    ls.select_contour = False; ls.select_external_contour = False; ls.select_material_boundary = False
    if collection is not None:
        ls.select_by_collection = True; ls.collection = collection
    st = ls.linestyle; st.color = lin(srgb(HEX[color])); st.thickness = thickness; st.alpha = 1.0
    st.caps = 'ROUND'
    return ls

def collection(name):
    c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c); return c

def link(obj, coll):
    for c in obj.users_collection: c.objects.unlink(obj)
    coll.objects.link(obj)

# ------------------------------------------------------------------ materials
def _nodes(mat):
    mat.use_nodes = True; nt = mat.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial'); return nt, out

def toon(name, bands, alpha=1.0, blend=False):
    """Flat toon tones: bands = [(threshold, rgba)] on the sun's diffuse light (0 dark .. 1 lit)."""
    m = bpy.data.materials.new(name); nt, out = _nodes(m)
    d = nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value = (1, 1, 1, 1)
    s2 = nt.nodes.new('ShaderNodeShaderToRGB')
    bw = nt.nodes.new('ShaderNodeRGBToBW')
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'
    els = cr.color_ramp.elements
    els[0].position = 0.0; els[0].color = bands[0][1]
    els[1].position = bands[1][0]; els[1].color = bands[1][1]
    for th, col in bands[2:]:
        e = els.new(th); e.color = col
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 1.0
    nt.links.new(d.outputs[0], s2.inputs[0]); nt.links.new(s2.outputs['Color'], bw.inputs[0])
    nt.links.new(bw.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs['Color'], em.inputs['Color'])
    _finish(m, nt, em.outputs[0], out, alpha, blend)
    return m

def flat(name, rgba, alpha=1.0, blend=False):
    m = bpy.data.materials.new(name); nt, out = _nodes(m)
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = rgba; em.inputs['Strength'].default_value = 1.0
    _finish(m, nt, em.outputs[0], out, alpha, blend)
    return m

def _finish(m, nt, shader_out, out, alpha, blend):
    if alpha < 1.0 or blend:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mix = nt.nodes.new('ShaderNodeMixShader')
        mix.inputs[0].default_value = alpha
        nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(shader_out, mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs[0])
        m.blend_method = 'BLEND'; m.shadow_method = 'NONE'; m.use_backface_culling = False
        m.show_transparent_back = True
    else:
        nt.links.new(shader_out, out.inputs[0])

# ------------------------------------------------------------------ geometry helpers
def uv_sphere(name, r=1.0, seg=96, rings=48):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return ob

def sun(name='Key', direction=(0.55, -0.62, -0.56), energy=3.2):
    """A sun travelling along `direction` (light from the upper left, in front)."""
    ld = bpy.data.lights.new(name, 'SUN'); ld.energy = energy; ld.angle = math.radians(2)
    ld.use_shadow = False
    ob = bpy.data.objects.new(name, ld)
    ob.rotation_euler = Vector(direction).normalized().to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.collection.objects.link(ob); return ob

# ------------------------------------------------------------------ the lens (shared by eye.blend and the face-on stills)
LENS_R = 4.5; LENS_RZ = 2.05; LENS_Z = -5.6; N_SHELLS = 24
N_NUCLEUS = 3
def lens_shell_color(i):
    """Outer shells: a whisper of RISO_BLUE; inner shells a faint warm cast; the nucleus (last 4) is AMBER."""
    if i >= N_SHELLS - N_NUCLEUS: return L(AMBER=.92 + .02 * (i - (N_SHELLS - N_NUCLEUS)), INK=.03)
    u = i / (N_SHELLS - N_NUCLEUS - 1)
    return L(INK=0.55, BLUE=0.45 * (1 - u) ** 1.3 + .1, AMBER=0.12 * u ** 2.5)

def lens_material(i, alpha):
    """A lens shell: a faint tint plus an INK ring where the surface turns away from the eye (its silhouette)."""
    m = bpy.data.materials.new(f'LensMat_{i:02d}'); nt, out = _nodes(m)
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.5
    rim = nt.nodes.new('ShaderNodeMapRange'); rim.inputs['From Min'].default_value = 0.80; rim.inputs['From Max'].default_value = 0.86
    rim.clamp = True
    nt.links.new(lw.outputs['Facing'], rim.inputs['Value'])
    col = nt.nodes.new('ShaderNodeMix'); col.data_type = 'RGBA'
    u = i / (N_SHELLS - 1)
    col.inputs[6].default_value = lens_shell_color(i); col.inputs[7].default_value = L(BLUE=.42 * (1 - u) + .12, AMBER=.45 * u ** 2)
    nt.links.new(rim.outputs['Result'], col.inputs['Factor'])
    em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(col.outputs[2], em.inputs['Color'])
    al = nt.nodes.new('ShaderNodeMapRange'); al.inputs['To Min'].default_value = alpha; al.inputs['To Max'].default_value = 0.78
    nt.links.new(rim.outputs['Result'], al.inputs['Value'])
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(al.outputs['Result'], mix.inputs[0]); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    m.blend_method = 'BLEND'; m.shadow_method = 'NONE'; m.use_backface_culling = False; m.show_transparent_back = True
    return m

def build_lens(coll, z=LENS_Z, scale=1.0, sutures=True):
    shells = []
    for i in range(N_SHELLS):
        s = 1.0 - 0.9 * i / (N_SHELLS - 1)
        ob = uv_sphere(f'LensShell_{i:02d}', 1.0, seg=128, rings=64)
        k = s ** 0.92
        ob.scale = (LENS_R * s * scale, LENS_R * s * scale * 0.985, LENS_RZ * k * scale)
        ob.location = (0, 0, z)
        ob.rotation_euler = (0, 0, math.radians(7.5 * i))           # gives the rings a little irregularity when rotated
        a = 0.012 if i < N_SHELLS - N_NUCLEUS else 0.42
        ob.data.materials.append(lens_material(i, a))
        link(ob, coll); shells.append(ob)
    if sutures:   # the lens's Y-sutures: three thin INK fibres meeting at the pole (front face)
        for j in range(3):
            ang = math.radians(90 + 120 * j)
            me = bpy.data.meshes.new(f'Suture_{j}'); bm = bmesh.new()
            pts = []
            for t in [x / 24 for x in range(25)]:
                rr = 1.7 * scale * t
                x, y = rr * math.cos(ang + .25 * math.sin(t * 3)), rr * math.sin(ang + .25 * math.sin(t * 3))
                zz = z + LENS_RZ * scale * math.sqrt(max(0, 1 - (rr / (LENS_R * scale)) ** 2)) * 0.98
                pts.append(bm.verts.new((x, y, zz)))
            for a_, b_ in zip(pts[:-1], pts[1:]): bm.edges.new((a_, b_))
            bm.to_mesh(me); bm.free()
            ob = bpy.data.objects.new(f'Suture_{j}', me); bpy.context.scene.collection.objects.link(ob); link(ob, coll)
            ob.data.materials.append(flat(f'SutureMat_{j}', L(AMBER=.3, INK=.2), alpha=.26, blend=True))
            sk = ob.modifiers.new('skin', 'SKIN')
            for v in ob.data.skin_vertices[0].data: v.radius = (0.007 * scale, 0.007 * scale)
            ob.modifiers.new('sub', 'SUBSURF').levels = 1
    return shells

# ------------------------------------------------------------------ the eye model
IRIS_R = 6.3; PUPIL_R = 1.55; IRIS_Z = -2.8; SCLERA_R = 12.0
LIMBUS_R = 6.2; LIMBUS_Z = -2.6     # the sclera opening and the cornea's rim meet here, just in front of the iris
CORNEA_R = (LIMBUS_R ** 2 + LIMBUS_Z ** 2) / (2 * -LIMBUS_Z)   # sphere through the apex (z 0) and the limbus
def iris_material():
    m = bpy.data.materials.new('Iris'); nt, out = _nodes(m)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    # polar coordinates
    ang = nt.nodes.new('ShaderNodeMath'); ang.operation = 'ARCTAN2'
    nt.links.new(sep.outputs['Y'], ang.inputs[0]); nt.links.new(sep.outputs['X'], ang.inputs[1])
    xy = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(sep.outputs['X'], xy.inputs['X']); nt.links.new(sep.outputs['Y'], xy.inputs['Y'])
    vl = nt.nodes.new('ShaderNodeVectorMath'); vl.operation = 'LENGTH'; nt.links.new(xy.outputs[0], vl.inputs[0])
    comb = nt.nodes.new('ShaderNodeCombineXYZ')
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 9.0
    nt.links.new(ang.outputs[0], mul.inputs[0]); nt.links.new(mul.outputs[0], comb.inputs['X'])
    mr = nt.nodes.new('ShaderNodeMath'); mr.operation = 'MULTIPLY'; mr.inputs[1].default_value = .35
    nt.links.new(vl.outputs['Value'], mr.inputs[0]); nt.links.new(mr.outputs[0], comb.inputs['Y'])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.2; nz.inputs['Detail'].default_value = 6
    nz.inputs['Roughness'].default_value = .62
    nt.links.new(comb.outputs[0], nz.inputs['Vector'])
    fib = nt.nodes.new('ShaderNodeValToRGB'); fib.color_ramp.interpolation = 'CONSTANT'   # radial fibres: 3 tones
    e = fib.color_ramp.elements; e[0].position = 0; e[0].color = L(BLUE=.86, INK=.32); e[1].position = .44; e[1].color = L(BLUE=.62, INK=.08)
    e2 = e.new(.6); e2.color = L(BLUE=.36)
    nt.links.new(nz.outputs['Fac'], fib.inputs[0])
    # radial zones: pupillary ruff (dark), collarette (light zigzag), limbal ring (dark)
    rz = nt.nodes.new('ShaderNodeValToRGB'); rz.color_ramp.interpolation = 'CONSTANT'
    e = rz.color_ramp.elements
    e[0].position = 0.0; e[0].color = (1, 1, 1, 1)
    e[1].position = (PUPIL_R + .12) / IRIS_R; e[1].color = (1, 1, 1, 1)
    for pos, col in [((PUPIL_R + .02) / IRIS_R, L(INK=.75)), ((PUPIL_R + .34) / IRIS_R, (1, 1, 1, 1)),
                     (.47, lin(tint(AMBER=.18)) + [1]), (.53, (1, 1, 1, 1)), (.935, L(INK=.38, BLUE=.25)), (.972, L(INK=.78))]:
        x = e.new(pos); x.color = col
    dv = nt.nodes.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = IRIS_R
    nt.links.new(vl.outputs['Value'], dv.inputs[0]); nt.links.new(dv.outputs[0], rz.inputs[0])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.0
    nt.links.new(fib.outputs['Color'], mx.inputs[6]); nt.links.new(rz.outputs['Color'], mx.inputs[7])
    # light: a toon band darkens the lower right
    d = nt.nodes.new('ShaderNodeBsdfDiffuse'); s2 = nt.nodes.new('ShaderNodeShaderToRGB'); bw = nt.nodes.new('ShaderNodeRGBToBW')
    sh = nt.nodes.new('ShaderNodeValToRGB'); sh.color_ramp.interpolation = 'CONSTANT'
    e = sh.color_ramp.elements; e[0].position = 0; e[0].color = L(INK=.35); e[1].position = .32; e[1].color = (1, 1, 1, 1)
    nt.links.new(d.outputs[0], s2.inputs[0]); nt.links.new(s2.outputs['Color'], bw.inputs[0]); nt.links.new(bw.outputs[0], sh.inputs[0])
    mx2 = nt.nodes.new('ShaderNodeMix'); mx2.data_type = 'RGBA'; mx2.blend_type = 'MULTIPLY'; mx2.inputs['Factor'].default_value = 1.0
    nt.links.new(mx.outputs[2], mx2.inputs[6]); nt.links.new(sh.outputs['Color'], mx2.inputs[7])
    em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(mx2.outputs[2], em.inputs['Color'])
    nt.links.new(em.outputs[0], out.inputs[0])
    return m

def build_eye(coll):
    # sclera: a clean model eyeball (PAPER with ink shading), opening at the front for the cornea
    sc = uv_sphere('Sclera', SCLERA_R, seg=160, rings=80); sc.location = (0, 0, LIMBUS_Z - math.sqrt(SCLERA_R ** 2 - LIMBUS_R ** 2))
    bm = bmesh.new(); bm.from_mesh(sc.data)
    cut = [f for f in bm.faces if (sc.matrix_world @ f.calc_center_median()).z > -4.0 and math.hypot(*(sc.matrix_world @ f.calc_center_median()).xy) < LIMBUS_R]
    bmesh.ops.delete(bm, geom=cut, context='FACES'); bm.to_mesh(sc.data); bm.free()
    sc.data.materials.append(toon('ScleraMat', [(0, L(INK=.22, BLUE=.10)), (.22, L(INK=.09, BLUE=.04)), (.6, L(INK=.02))]))
    # the inside of the eye: a dark cup behind the lens, so the pupil reads dark and the lens core glows in it
    inn = uv_sphere('EyeInterior', SCLERA_R - .25, seg=128, rings=64); inn.location = sc.location
    bm = bmesh.new(); bm.from_mesh(inn.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if (inn.matrix_world @ f.calc_center_median()).z > -3.0], context='FACES'); bm.to_mesh(inn.data); bm.free()
    inn.data.materials.append(flat('InteriorMat', L(INK=.86, BLUE=.3))); link(inn, coll)
    link(sc, coll)
    # iris: a shallow cone (annulus) with a pupil hole
    me = bpy.data.meshes.new('Iris'); bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=False, radius=IRIS_R, segments=256)
    ring_out = list(bm.verts)
    inner = bmesh.ops.create_circle(bm, cap_ends=False, radius=PUPIL_R, segments=256)['verts']
    bm.verts.ensure_lookup_table()
    edges_o = [e for e in bm.edges if all(v in ring_out for v in e.verts)]
    edges_i = [e for e in bm.edges if all(v in inner for v in e.verts)]
    bmesh.ops.bridge_loops(bm, edges=edges_o + edges_i)
    for v in bm.verts:
        r = math.hypot(v.co.x, v.co.y); v.co.z = IRIS_Z + 0.45 * max(0.0, 1 - (r - PUPIL_R) / (IRIS_R - PUPIL_R)) ** 1.5
    bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges], cuts=2, use_grid_fill=True)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    ir = bpy.data.objects.new('Iris', me); bpy.context.scene.collection.objects.link(ir); link(ir, coll)
    ir.data.materials.append(iris_material())
    # pupil backing: an INK cup behind the pupil, open at the very centre so the camera can pass through to the lens

    # cornea: a clear shell; only its rim line and one soft highlight read on paper
    co = uv_sphere('Cornea', CORNEA_R, seg=160, rings=80); co.location = (0, 0, -CORNEA_R)
    bm = bmesh.new(); bm.from_mesh(co.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if (f.calc_center_median().z + co.location.z) < LIMBUS_Z], context='FACES')
    bm.to_mesh(co.data); bm.free()
    co.data.materials.append(flat('CorneaMat', L(BLUE=.06), alpha=.05, blend=True)); link(co, coll)
    hl = uv_sphere('CorneaHighlight', 1.0, 48, 24); hl.scale = (.72, .42, .05); hl.location = (-2.0, 2.3, .05)
    hl.rotation_euler = (math.radians(-12), math.radians(14), math.radians(28))
    hl.data.materials.append(flat('HighlightMat', (1, 1, 1, 1), alpha=.85, blend=True)); link(hl, coll)
    h2 = uv_sphere('CorneaHighlight2', 1.0, 32, 16); h2.scale = (.2, .14, .05); h2.location = (-1.0, 3.05, .05)
    h2.data.materials.append(hl.data.materials[0]); link(h2, coll)
    return {'sclera': sc, 'iris': ir, 'cornea': co}

# ------------------------------------------------------------------ the pine slice (shared with S06 / S10)
PINE_RINGS = 40
def pine_material(radius):
    m = bpy.data.materials.new('Pine'); nt, out = _nodes(m)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .9; nz.inputs['Detail'].default_value = 3
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    warp = nt.nodes.new('ShaderNodeVectorMath'); warp.operation = 'ADD'
    sc = nt.nodes.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'; sc.inputs['Scale'].default_value = .09
    nt.links.new(nz.outputs['Color'], sc.inputs[0])
    nt.links.new(tc.outputs['Object'], warp.inputs[0]); nt.links.new(sc.outputs[0], warp.inputs[1])
    sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(warp.outputs[0], sp.inputs[0])
    cxy = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(sp.outputs['X'], cxy.inputs['X']); nt.links.new(sp.outputs['Y'], cxy.inputs['Y'])
    ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(cxy.outputs[0], ln.inputs[0])
    # ring index with wider early rings: r_norm^0.8 * N
    dv = nt.nodes.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = radius
    pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = .8
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = PINE_RINGS
    fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'
    nt.links.new(ln.outputs['Value'], dv.inputs[0]); nt.links.new(dv.outputs[0], pw.inputs[0])
    nt.links.new(pw.outputs[0], mu.inputs[0]); nt.links.new(mu.outputs[0], fr.inputs[0])
    ring = nt.nodes.new('ShaderNodeValToRGB'); ring.color_ramp.interpolation = 'CONSTANT'   # earlywood -> latewood line
    e = ring.color_ramp.elements; e[0].position = 0; e[0].color = L(INK=.1, AMBER=.12)
    e[1].position = .62; e[1].color = L(INK=.2, AMBER=.16); x = e.new(.84); x.color = L(INK=.62, AMBER=.1)
    nt.links.new(fr.outputs[0], ring.inputs[0])
    zone = nt.nodes.new('ShaderNodeValToRGB'); zone.color_ramp.interpolation = 'CONSTANT'   # pith, heartwood, sapwood, bark
    e = zone.color_ramp.elements; e[0].position = 0; e[0].color = L(INK=.55)
    e[1].position = .025; e[1].color = L(INK=.16, AMBER=.06)
    for pos, col in [(.55, (1, 1, 1, 1)), (.962, L(INK=.5, AMBER=.12)), (.99, L(INK=.8))]:
        x = zone.color_ramp.elements.new(pos); x.color = col
    nt.links.new(dv.outputs[0], zone.inputs[0])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
    nt.links.new(ring.outputs['Color'], mx.inputs[6]); nt.links.new(zone.outputs['Color'], mx.inputs[7])
    em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(mx.outputs[2], em.inputs['Color']); nt.links.new(em.outputs[0], out.inputs[0])
    return m

def build_pine(coll, radius, z=0.0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=256, radius=radius, depth=radius * .12, location=(0, 0, z - radius * .06))
    ob = bpy.context.active_object; ob.name = 'PineSlice'
    bm = bmesh.new(); bm.from_mesh(ob.data)
    for v in bm.verts:   # a slightly irregular outline: real trunks are not circles
        a = math.atan2(v.co.y, v.co.x); r = math.hypot(v.co.x, v.co.y)
        if r > 1e-6:
            k = 1 + .006 * math.sin(3 * a + .4) + .004 * math.sin(7 * a + 1.3)
            v.co.x *= k; v.co.y *= k
    bm.to_mesh(ob.data); bm.free()
    ob.data.materials.append(pine_material(radius)); link(ob, coll)
    # two radial drying checks
    for j, a in enumerate([.6, 3.9]):
        me = bpy.data.meshes.new(f'Check_{j}'); bm = bmesh.new(); vs = []
        for t in [x / 16 for x in range(17)]:
            r = radius * (.98 - .42 * t); vs.append(bm.verts.new((r * math.cos(a + .05 * math.sin(9 * t)), r * math.sin(a + .05 * math.sin(9 * t)), z + .002)))
        for p, q in zip(vs[:-1], vs[1:]): bm.edges.new((p, q))
        bm.to_mesh(me); bm.free()
        c = bpy.data.objects.new(f'Check_{j}', me); bpy.context.scene.collection.objects.link(c); link(c, coll)
        c.data.materials.append(flat(f'CheckMat_{j}', L(INK=.9)))
        sk = c.modifiers.new('skin', 'SKIN')
        for i, v in enumerate(c.data.skin_vertices[0].data): v.radius = (radius * .006 * (1 - i / 17), radius * .002)
    return ob

# ------------------------------------------------------------------ camera
def camera(name='Cam', lens=50.0, ortho=None):
    cd = bpy.data.cameras.new(name); cd.sensor_fit = 'HORIZONTAL'; cd.sensor_width = 36.0; cd.lens = lens
    cd.clip_start = 0.005; cd.clip_end = 500
    if ortho: cd.type = 'ORTHO'; cd.ortho_scale = ortho
    ob = bpy.data.objects.new(name, cd); bpy.context.scene.collection.objects.link(ob)
    ob.location = (0, 0, 30); ob.rotation_euler = (0, 0, 0)
    bpy.context.scene.camera = ob; return ob

def cues():
    return json.load(open(os.path.join(ROOT, 'analysis', 'cues.json')))

def _interp(keys, f):
    """Monotone piecewise-cubic (smoothstep per segment) through [(frame, value), ...]."""
    if f <= keys[0][0]: return keys[0][1]
    for (f0, v0), (f1, v1) in zip(keys[:-1], keys[1:]):
        if f <= f1:
            u = (f - f0) / (f1 - f0); return v0 + (v1 - v0) * u
    return keys[-1][1]

def eye_paths():
    """Camera z per frame for S01 (push, punch on a beat, creep) and S14 (its mirror back to frame 0's framing)."""
    c = cues(); sc = {s['id']: s for s in c['scenes']}
    s01 = sc['S01']; n1 = s01['end'] - s01['start']
    beats = c['beats']
    land = min((b for b in beats if b >= 30), key=lambda b: abs(b - 40))     # the punch lands on the beat near 1.3 s
    creep0 = int(round(2.6 * 30))
    Z0, ZANT, ZIN = 26.0, 20.7, -1.05
    def ease_in(u, p=2.6): return u ** p
    s01_z = []
    for f in range(n1):
        if f <= land - 11:                    # slow push, already moving at frame 0 (ease-out into the anticipation)
            u = f / (land - 11); z = Z0 + (20.0 - Z0) * (1 - (1 - u) ** 1.35)
        elif f <= land - 5:                   # 6-frame anticipation pull-back (~3 %)
            u = (f - (land - 11)) / 6; z = 20.0 + (ZANT - 20.0) * (0.5 - 0.5 * math.cos(math.pi * u))
        elif f <= land:                       # 5-frame crash push through the pupil, ease-in
            u = (f - (land - 5)) / 5; z = ZANT + (ZIN - ZANT) * ease_in(u)
        elif f < creep0:
            z = ZIN - 0.01 * (f - land) / max(1, creep0 - land)
        else:                                  # 2 % creep on the core
            u = (f - creep0) / max(1, n1 - 1 - creep0); z = ZIN - .01 - 0.085 * (u * u * (3 - 2 * u))   # ~2 % on the core
        s01_z.append(z)
    s14 = sc['S14']; n14 = s14['end'] - s14['start']
    zcore = s01_z[-1]
    hold, fast = 30, 10
    s14_z = []
    for f in range(n14):
        if f <= hold: z = zcore - 0.012 * (f / hold)                     # the receipt curls; tiny creep in
        elif f <= hold + fast:                                           # fast pull back out through the pupil (ease-out)
            u = (f - hold) / fast; z = (zcore - .012) + (6.0 - (zcore - .012)) * (1 - (1 - u) ** 2.2)
        else:                                                            # long decelerating drift back to frame 0's framing
            u = (f - hold - fast) / (n14 - 1 - hold - fast); z = 6.0 + (Z0 - 6.0) * (1 - (1 - u) ** 3)
        s14_z.append(z)
    return {'S01': {'start': s01['start'], 'z': s01_z, 'punch_land': land, 'creep_start': creep0},
            'S14': {'start': s14['start'], 'z': s14_z, 'hold': hold, 'fast': fast}, 'Z0': Z0, 'lens_z': LENS_Z,
            'lens_r': LENS_R, 'nucleus_r': LENS_R * (1 - .9 * (N_SHELLS - 4) / (N_SHELLS - 1)), 'fov_h_deg': 2 * math.degrees(math.atan(18 / 50))}
