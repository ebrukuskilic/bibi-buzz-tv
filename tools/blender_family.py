"""The family of the family songs in 3D (Blender, Cycles on the CPU): Mom, Dad, big sister Ela and baby Momo, made like the characters
of 3D nursery-rhyme cartoons: big round heads, chubby cheeks, big glossy eyes set low on the face, soft bean-shaped bodies, short
chubby arms with round hands, sculpted hair.  Run by .github/workflows/lab-3d.yml:

  blender -b -P tools/blender_family.py -- out_dir

Writes out_dir/family-3d.png (the four of them in a sunny garden) and out_dir/momo-3d.png (a closer look at Ela and baby Momo)."""
import math
import os
import sys

import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)                # (first: the materials below must live in the empty scene)
OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "out"
os.makedirs(OUT, exist_ok=True)


def hexc(h, a=1.0):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    return (*lin, a)


_MATS = {}


def mat(color, rough=0.55, sss=0.0, emit=0.0, spec=0.25, coat=0.0):
    key = (color, rough, sss, emit, spec, coat)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new("m" + color)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexc(color)
    b.inputs["Roughness"].default_value = rough
    for nm in ("Specular IOR Level", "Specular"):
        if nm in b.inputs:
            b.inputs[nm].default_value = spec
    if sss:
        for nm in ("Subsurface Weight", "Subsurface"):
            if nm in b.inputs:
                b.inputs[nm].default_value = sss
        if "Subsurface Radius" in b.inputs:
            b.inputs["Subsurface Radius"].default_value = (0.4, 0.15, 0.08)
    if coat:
        for nm in ("Coat Weight", "Clearcoat"):
            if nm in b.inputs:
                b.inputs[nm].default_value = coat
    if emit:
        for nm in ("Emission Color", "Emission"):
            if nm in b.inputs and len(b.inputs[nm].default_value) == 4:
                b.inputs[nm].default_value = hexc(color)
        if "Emission Strength" in b.inputs:
            b.inputs["Emission Strength"].default_value = emit
    _MATS[key] = m
    return m


def shade(o, levels=0):
    for p in o.data.polygons:
        p.use_smooth = True
    if levels:
        md = o.modifiers.new("sub", "SUBSURF")
        md.levels = levels
        md.render_levels = levels
    return o


def ball(loc, r, m, scale=(1, 1, 1), rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=56, ring_count=28, radius=r, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = scale
    o.data.materials.append(m)
    return shade(o)


def limb(p0, p1, r0, r1, m):
    """A soft tapered limb from p0 (radius r0) to p1 (radius r1), round at both ends."""
    x0, y0, z0 = p0
    x1, y1, z1 = p1
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=r0, radius2=r1, depth=L, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    o = bpy.context.object
    o.rotation_euler = (0, math.acos(max(-1, min(1, dz / L))) if L else 0, math.atan2(dy, dx))
    o.data.materials.append(m)
    shade(o)
    ball(p0, r0, m)
    ball(p1, r1, m)
    return o


def curve(points, thick, m):
    cu = bpy.data.curves.new("c", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = thick
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    sp = cu.splines.new("NURBS")
    sp.points.add(len(points) - 1)
    for i, p in enumerate(points):
        sp.points[i].co = (*p, 1)
    sp.use_endpoint_u = True
    sp.order_u = min(4, len(points))
    o = bpy.data.objects.new("c", cu)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(m)
    return o


def arc_pts(cx, cy, cz, rx, rz, a0, a1, n=9):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), cy,
             cz + rz * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]


SKIN = mat("#F4B396", 0.45, sss=0.04)
INK = mat("#2B1B14", 0.3)
WHITE = mat("#FFFFFF", 0.25, spec=0.15)
SHINE = mat("#FFFFFF", 0.0, emit=4.0)
CHEEK = mat("#FFB4A2", 0.8)
LIP = mat("#D9475F", 0.35)
TONGUE = mat("#FF7F8F", 0.4)


def head(cx, cz, R, iris="#6B4325", lashes=False, brow="#3B2A1E", lip="#D7616F"):
    """A big round head with chubby cheeks, low-set glossy eyes, eyelids, brows, a button nose, rosy cheeks and a happy open smile.
    The face looks toward -y (the camera)."""
    ball((cx, 0, cz), R, SKIN, scale=(1.0, 0.96, 0.98))
    for s in (-1, 1):
        ball((cx + s * R * 0.97, 0.0, cz - R * 0.02), R * 0.17, SKIN, scale=(0.55, 0.8, 1.0))   # ears
    irm = mat(iris, 0.12, spec=0.35, coat=1.0)
    for s in (-1, 1):
        ex, ez, ey = cx + s * R * 0.36, cz - R * 0.04, -R * 0.84
        er = R * 0.25
        ball((ex, ey, ez), er, WHITE, scale=(0.92, 0.55, 1.12))
        ball((ex + s * er * 0.04, ey - er * 0.32, ez - er * 0.06), er * 0.78, irm, scale=(1, 0.5, 1.08))
        ball((ex + s * er * 0.04, ey - er * 0.6, ez - er * 0.06), er * 0.42, INK, scale=(1, 0.42, 1.08))
        ball((ex + er * 0.28, ey - er * 0.78, ez + er * 0.32), er * 0.2, SHINE)
        ball((ex - er * 0.22, ey - er * 0.78, ez - er * 0.3), er * 0.09, SHINE)
        ball((ex, ey + er * 0.08, ez + er * 0.3), er * 1.08, SKIN, scale=(0.98, 0.6, 0.55))   # an upper eyelid over the top of the eye
        if lashes:
            for a in (40, 22, 5):                                    # three short lashes at the outer corner of the eye, on its rim
                ang = math.radians(a)
                bx, bz = ex + s * er * 0.84 * math.cos(ang), ez + er * 0.3 + er * 0.32 * math.sin(ang)
                curve([(bx, ey - er * 0.62, bz), (bx + s * er * 0.2, ey - er * 0.66, bz + er * 0.1)], er * 0.045, INK)
        curve(arc_pts(ex, ey - er * 0.45, ez + er * 1.45, er * 0.8, er * 0.18, 160, 20, 7), er * 0.09, mat(brow, 0.5))   # brows
        ball((cx + s * R * 0.56, -R * 0.742, cz - R * 0.3), R * 0.17, CHEEK, scale=(1.25, 0.025, 0.75),
             rot=(0, 0, s * math.radians(36)))                        # a flat pink blush lying on the skin (no bump)
    ball((cx, -R * 0.98, cz - R * 0.22), R * 0.1, SKIN, scale=(1.2, 1, 0.9))       # a button nose
    lm = mat(lip, 0.3, spec=0.45, coat=0.4)                          # a smiling mouth with real lips
    ball((cx, -R * 0.84, cz - R * 0.51), R * 0.13, mat("#7A2233", 0.5), scale=(1, 0.3, 0.42))
    ball((cx, -R * 0.86, cz - R * 0.55), R * 0.06, TONGUE, scale=(1.4, 0.45, 0.5))
    my, mz = -R * 0.87, cz - R * 0.47
    curve([(cx - R * 0.19, my + R * 0.03, mz + R * 0.02), (cx - R * 0.09, my, mz + R * 0.045), (cx, my - R * 0.005, mz + R * 0.025),
           (cx + R * 0.09, my, mz + R * 0.045), (cx + R * 0.19, my + R * 0.03, mz + R * 0.02)], R * 0.032, lm)   # the upper lip with its little bow
    curve([(cx - R * 0.19, my + R * 0.03, mz + R * 0.02), (cx - R * 0.11, my - R * 0.01, mz - R * 0.08), (cx, my - R * 0.02, mz - R * 0.115),
           (cx + R * 0.11, my - R * 0.01, mz - R * 0.08), (cx + R * 0.19, my + R * 0.03, mz + R * 0.02)], R * 0.048, lm)   # the fuller lower lip


def body(cx, kind, color, h, skin_legs=True, legs_color=None, shoes="#FFFFFF"):
    """A soft bean-shaped body.  kind: dress (a flared dress) or tee (a t-shirt and trousers).  h = the height of the shoulders."""
    cm = mat(color, 0.65)
    lm = SKIN if skin_legs else mat(legs_color or "#3F5F9A", 0.7)
    sm = mat(shoes, 0.45)
    leg_top = h * 0.48
    for s in (-1, 1):
        limb((cx + s * h * 0.08, -0.01, leg_top), (cx + s * h * 0.085, -0.02, h * 0.07), h * 0.05, h * 0.042, lm)
        ball((cx + s * h * 0.105, -h * 0.05, h * 0.045), h * 0.075, sm, scale=(0.85, 1.35, 0.62))
    if kind == "dress":
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=h * 0.26, radius2=h * 0.1, depth=h * 0.36, location=(cx, 0, h * 0.5))
        d = bpy.context.object                                       # (an A-line skirt to the knee)
        d.scale = (1, 0.75, 1)
        d.data.materials.append(cm)
        shade(d)
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=h * 0.1, radius2=h * 0.15, depth=h * 0.3, location=(cx, 0, h * 0.83))
        t = bpy.context.object                                       # (the fitted top: narrow at the waist, wider at the shoulders)
        t.scale = (1, 0.7, 1)
        t.data.materials.append(cm)
        shade(t)
        ball((cx, 0, h * 0.97), h * 0.15, cm, scale=(1.0, 0.7, 0.35))
    else:
        ball((cx, 0, h * 0.74), h * 0.2, cm, scale=(0.95, 0.65, 1.35))
        for s in (-1, 1):
            limb((cx + s * h * 0.085, 0, h * 0.56), (cx + s * h * 0.085, -0.01, leg_top - h * 0.05), h * 0.065, h * 0.058, lm)
    for s in (-1, 1):                                                                # short chubby arms with round hands
        sh = (cx + s * h * 0.17, 0, h * 0.93)
        hand = (cx + s * h * 0.27, -h * 0.05, h * 0.58)
        limb(sh, hand, h * 0.045, h * 0.038, SKIN)
        ball(sh, h * 0.06, cm, scale=(1, 0.9, 0.9))
        ball(hand, h * 0.05, SKIN)
    limb((cx, 0, h * 0.97), (cx, 0, h * 1.06), h * 0.05, h * 0.05, SKIN)           # the neck


def hair_mom(cx, cz, R, c):
    hm = mat(c, 0.42, spec=0.35, coat=0.3)
    ball((cx, R * 0.32, cz + R * 0.16), R * 1.06, hm, scale=(1.04, 0.92, 1.0))
    ball((cx - R * 0.3, -R * 0.55, cz + R * 0.8), R * 0.42, hm, scale=(1.4, 0.55, 0.45), rot=(0, 0.4, 0))   # side-swept bangs above the brows
    ball((cx + R * 0.42, -R * 0.45, cz + R * 0.82), R * 0.3, hm, scale=(1.2, 0.55, 0.45), rot=(0, -0.45, 0))
    for s in (-1, 1):                                                                # long hair falling over the shoulders
        limb((cx + s * R * 0.9, R * 0.05, cz + R * 0.1), (cx + s * R * 0.95, R * 0.05, cz - R * 1.45), R * 0.3, R * 0.24, hm)
    ball((cx, R * 0.35, cz - R * 0.8), R * 0.85, hm, scale=(1.05, 0.6, 1.1))


def hair_dad(cx, cz, R, c):
    hm = mat(c, 0.5, spec=0.3)
    ball((cx, R * 0.3, cz + R * 0.26), R * 1.02, hm, scale=(1.02, 0.92, 0.84))
    ball((cx + R * 0.15, -R * 0.5, cz + R * 0.8), R * 0.45, hm, scale=(1.5, 0.7, 0.55), rot=(0, -0.25, 0))   # a soft quiff
    for s in (-1, 1):
        ball((cx + s * R * 0.92, -R * 0.1, cz + R * 0.12), R * 0.18, hm, scale=(0.5, 0.9, 1.3))   # sideburns


def hair_sis(cx, cz, R, c):
    hm = mat(c, 0.42, spec=0.35, coat=0.3)
    ball((cx, R * 0.32, cz + R * 0.16), R * 1.05, hm, scale=(1.04, 0.92, 0.98))
    ball((cx, -R * 0.55, cz + R * 0.8), R * 0.42, hm, scale=(1.6, 0.5, 0.36))    # a straight fringe
    for s in (-1, 1):                                                                # two pigtails with pink ties
        ball((cx + s * R * 1.2, R * 0.1, cz + R * 0.15), R * 0.38, hm, scale=(0.9, 0.9, 1.25))
        ball((cx + s * R * 0.98, R * 0.05, cz + R * 0.35), R * 0.13, mat("#FF5A8A", 0.3))


def mom(cx):
    h = 1.25
    body(cx, "dress", "#FF6F9C", h)
    R = 0.36
    head(cx, h + R * 0.92, R, lashes=True, brow="#4A2A18", iris="#7A4A28", lip="#E0507A")
    hair_mom(cx, h + R * 0.92, R, "#6B3A1E")


def dad(cx):
    h = 1.38
    body(cx, "tee", "#3DAE72", h, skin_legs=False, legs_color="#3E5F99", shoes="#F4F4F4")
    R = 0.37
    head(cx, h + R * 0.92, R, brow="#2E1F14", lip="#C9707A")
    hair_dad(cx, h + R * 0.92, R, "#2E1F14")


def sis(cx):
    h = 0.78
    body(cx, "dress", "#FFC53A", h, shoes="#FF6F9C")
    R = 0.34
    head(cx, h + R * 0.9, R, lashes=True, iris="#5A3A20", lip="#EA6A8A")
    hair_sis(cx, h + R * 0.9, R, "#7A4422")


def baby(cx):
    h = 0.5
    om = mat("#79CFFF", 0.65)
    ball((cx, 0, h * 0.42), h * 0.36, om, scale=(0.95, 0.85, 1.05))                  # a round tummy in a onesie
    ball((cx, 0, h * 0.22), h * 0.32, mat("#C7ECFF", 0.7), scale=(1.05, 0.9, 0.6))   # the diaper bottom
    for s in (-1, 1):
        limb((cx + s * h * 0.17, -0.02, h * 0.18), (cx + s * h * 0.2, -h * 0.08, h * 0.05), h * 0.12, h * 0.1, om)
        ball((cx + s * h * 0.21, -h * 0.16, h * 0.05), h * 0.1, mat("#FFFFFF", 0.6), scale=(1, 1.3, 0.75))
        limb((cx + s * h * 0.34, 0, h * 0.62), (cx + s * h * 0.46, -h * 0.12, h * 0.38), h * 0.1, h * 0.085, om)
        ball((cx + s * h * 0.47, -h * 0.13, h * 0.36), h * 0.1, SKIN)
    for zz in (0.3, 0.45, 0.6):
        ball((cx, -h * 0.31, h * zz), h * 0.04, mat("#FFFFFF", 0.3))
    R = 0.36
    hz = h * 0.82 + R * 0.92
    head(cx, hz, R, iris="#5A3A20", brow="#8B5A2B", lip="#F08A96")
    hm = mat("#8B5A2B", 0.5)
    ball((cx, R * 0.1, hz + R * 0.62), R * 0.62, hm, scale=(1.15, 1.0, 0.42))       # a little soft hair on top
    curve([(cx + R * 0.05, -R * 0.35, hz + R * 0.88), (cx + R * 0.2, -R * 0.45, hz + R * 1.12), (cx + R * 0.02, -R * 0.5, hz + R * 1.22),
           (cx - R * 0.08, -R * 0.42, hz + R * 1.08)], R * 0.06, hm)              # the curl on top


def garden():
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    bpy.context.object.data.materials.append(mat("#93D872", 0.9))
    for (gx, gy, r, c) in ((-5.0, 7, 1.8, "#62C24F"), (5.2, 8, 2.2, "#55B947"), (-1.8, 11, 2.8, "#6BC954"), (2.6, 12, 3.2, "#5CBF4C")):
        ball((gx, gy, r * 1.3), r, mat(c, 0.85), scale=(1, 1, 0.9))
    for i, c in enumerate(("#FF6B8B", "#FFD21F", "#FF8C42", "#B07CFF", "#FF6B8B", "#FFD21F", "#FF8C42")):
        fx = -3.6 + i * 1.2
        fy = 1.6 + (i % 3) * 0.5
        bpy.ops.mesh.primitive_cylinder_add(radius=0.015, depth=0.22, location=(fx, fy, 0.11))
        bpy.context.object.data.materials.append(mat("#3E9B3A", 0.7))
        for a in range(5):
            th = 2 * math.pi * a / 5
            ball((fx + 0.06 * math.cos(th), fy, 0.24 + 0.06 * math.sin(th)), 0.045, mat(c, 0.4), scale=(1, 0.5, 1))
        ball((fx, fy - 0.02, 0.24), 0.035, mat("#FFF3A0", 0.4))
    w = bpy.data.worlds.new("w")
    bpy.context.scene.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = hexc("#DDF1FF")
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.0


def lights():
    bpy.ops.object.light_add(type="SUN", location=(4, -6, 8))
    sun = bpy.context.object
    sun.data.energy = 3.8
    sun.data.color = (1.0, 0.97, 0.95)
    sun.data.angle = math.radians(18)
    sun.rotation_euler = (math.radians(48), math.radians(12), math.radians(28))
    bpy.ops.object.light_add(type="AREA", location=(-2.5, -5, 3.2))
    fill = bpy.context.object
    fill.data.energy = 750
    fill.data.size = 6
    fill.rotation_euler = (math.radians(68), 0, math.radians(-26))
    bpy.ops.object.light_add(type="AREA", location=(0, 4, 4))
    rim = bpy.context.object
    rim.data.energy = 250
    rim.data.size = 4
    rim.rotation_euler = (math.radians(-130), 0, 0)


def camera(loc, target, lens=50):
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    d = [target[i] - loc[i] for i in range(3)]
    cam.rotation_euler = (math.atan2(math.hypot(d[0], d[1]), -d[2]), 0, math.atan2(d[1], d[0]) - math.pi / 2)
    cam.data.lens = lens
    bpy.context.scene.camera = cam
    return cam


def render(path, w=1280, h=720, samples=64):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = w, h
    try:
        sc.view_settings.view_transform = "Standard"                 # (bright cartoon colours, as painted)
    except Exception:
        pass
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


garden()
lights()
mom(-1.45)
dad(-0.3)
sis(0.8)
baby(1.65)
camera((0.1, -7.6, 1.6), (0.1, 0, 1.05), lens=40)
render(os.path.join(OUT, "family-3d.png"))
camera((1.25, -2.9, 1.05), (1.25, 0, 0.85), lens=45)
render(os.path.join(OUT, "momo-3d.png"), 1280, 720)
print("done")
