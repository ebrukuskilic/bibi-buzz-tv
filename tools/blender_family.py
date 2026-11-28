"""The family of the family songs in 3D (Blender, Cycles on the CPU): Mom, Dad, big sister Ela and baby Momo, soft and round like the
3D nursery-rhyme cartoons (big shiny eyes, smooth skin, soft light).  Run by .github/workflows/lab-3d.yml:

  blender -b -P tools/blender_family.py -- out_dir

Writes out_dir/family-3d.png (the four of them in a sunny garden) and out_dir/momo-3d.png (a close-up of the baby)."""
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


def mat(name, color, rough=0.5, sss=0.0, emit=0.0, spec=0.3):
    key = (name, color, rough, sss, emit)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name)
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
            b.inputs["Subsurface Radius"].default_value = (0.5, 0.25, 0.15)
    if emit:
        for nm in ("Emission Color", "Emission"):
            if nm in b.inputs and hasattr(b.inputs[nm], "default_value") and len(b.inputs[nm].default_value) == 4:
                b.inputs[nm].default_value = hexc(color)
        if "Emission Strength" in b.inputs:
            b.inputs["Emission Strength"].default_value = emit
    _MATS[key] = m
    return m


def smooth(o, levels=2):
    for p in o.data.polygons:
        p.use_smooth = True
    if levels:
        md = o.modifiers.new("sub", "SUBSURF")
        md.levels = levels
        md.render_levels = levels
    return o


def sphere(loc, r, m, scale=(1, 1, 1), rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = scale
    o.data.materials.append(m)
    smooth(o, 0)
    return o


def capsule(p0, p1, r, m):
    """A limb: a rounded tube from p0 to p1."""
    x0, y0, z0 = p0
    x1, y1, z1 = p1
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r, depth=L, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    o = bpy.context.object
    o.rotation_euler = (0, math.acos(dz / L) if L else 0, math.atan2(dy, dx))
    o.data.materials.append(m)
    smooth(o, 0)
    sphere(p0, r, m)
    sphere(p1, r, m)
    return o


def rounded_box(loc, size, m, bevel=0.3, taper=None):
    """A soft body part: a cube with its edges rounded (bevel + subdivision); taper widens the bottom (a dress)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.scale = size
    if taper:
        for v in o.data.vertices:
            if v.co.z < 0:
                v.co.x *= taper
                v.co.y *= taper
    bpy.ops.object.transform_apply(scale=True)
    bv = o.modifiers.new("bev", "BEVEL")
    bv.width = bevel
    bv.segments = 4
    o.data.materials.append(m)
    smooth(o, 2)
    return o


def arc(center, rx, ry, a0, a1, thick, m, y_off=0.0):
    """A smile (or brow): a curve with a round section, in the x-z plane facing -y."""
    cu = bpy.data.curves.new("arc", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = thick
    cu.bevel_resolution = 4
    sp = cu.splines.new("POLY")
    n = 16
    sp.points.add(n - 1)
    cx, cy, cz = center
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        sp.points[i].co = (cx + rx * math.cos(a), cy + y_off, cz + ry * math.sin(a), 1)
    o = bpy.data.objects.new("arc", cu)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(m)
    return o


SKIN = "#F6C9A8"
INK = mat("ink", "#2A1A14", 0.35)
WHITE = mat("eyewhite", "#FFFFFF", 0.15, spec=0.6)
SHINE = mat("shine", "#FFFFFF", 0.0, emit=3.0)
CHEEK = mat("cheek", "#FF9C9C", 0.6)
LIPS = mat("mouth", "#B83A4B", 0.4)


def face(cx, cy, cz, R, iris="#5A3A20", eye=0.30, baby=False):
    """Big round eyes with a highlight, small brows, a little nose, rosy cheeks and a smile on a head of radius R at (cx, cy, cz)."""
    skin = mat("skin", SKIN, 0.45, sss=0.15)
    irm = mat("iris" + iris, iris, 0.2, spec=0.6)
    sep = R * 0.38
    for s in (-1, 1):
        ex, ez = cx + s * sep, cz + R * 0.08
        ey = cy - R * 0.86
        sphere((ex, ey, ez), R * eye, WHITE, scale=(1, 0.55, 1.12))
        sphere((ex, ey - R * eye * 0.42, ez - R * 0.02), R * eye * 0.68, irm, scale=(1, 0.5, 1.05))
        sphere((ex, ey - R * eye * 0.75, ez), R * eye * 0.36, INK, scale=(1, 0.4, 1.0))
        sphere((ex + R * 0.07, ey - R * eye * 0.95, ez + R * 0.09), R * eye * 0.17, SHINE)
        arc((ex, cy - R * 0.80, ez + R * eye * 1.55), R * 0.16, R * 0.05, 20, 160, R * 0.025, INK, y_off=-R * 0.12 * (1 if baby else 0.9))
        sphere((cx + s * R * 0.62, cy - R * 0.70, cz - R * 0.26), R * 0.16, CHEEK, scale=(1, 0.35, 0.7))
    sphere((cx, cy - R * 1.0, cz - R * 0.14), R * 0.09, skin)
    arc((cx, cy - R * 0.93, cz - R * 0.26), R * 0.20, R * 0.13, 200, 340, R * 0.035, LIPS)
    for s in (-1, 1):
        sphere((cx + s * R * 0.98, cy, cz), R * 0.2, skin, scale=(0.5, 0.8, 1))


def person(x, role, top, hair, height=1.0):
    """role: mom, dad, sis.  Feet on z = 0 at x; facing the camera (-y)."""
    skin = mat("skin", SKIN, 0.45, sss=0.15)
    topm = mat("top" + top, top, 0.6)
    hairm = mat("hair" + hair, hair, 0.45, spec=0.4)
    h = height
    child = role == "sis"
    R = 0.36 if child else 0.33                                   # (head radius: a child has a bigger head for her size)
    leg = (0.62 if child else 1.0) * h
    torso = (0.55 if child else 0.82) * h
    hz = leg + torso + R * 0.95
    shoe = mat("shoe", "#FFFFFF" if role != "dad" else "#F2F2F2", 0.5)
    jeans = mat("jeans", "#3F5F9A", 0.7)
    for s in (-1, 1):
        capsule((x + s * 0.12, 0, 0.1), (x + s * 0.12, 0, leg), 0.075 if role != "dad" else 0.1, jeans if role == "dad" else skin)
        sphere((x + s * 0.12, -0.06, 0.07), 0.11, shoe, scale=(0.8, 1.4, 0.6))
    if role == "dad":
        rounded_box((x, 0, leg + torso * 0.5), (0.56, 0.32, torso), topm, 0.12)
    else:
        rounded_box((x, 0, leg + torso * 0.62), (0.42, 0.28, torso * 0.75), topm, 0.1)
        rounded_box((x, 0, leg + torso * 0.05 + 0.05), (0.62, 0.42, torso * 0.55), topm, 0.12, taper=1.35)
    sh = leg + torso * 0.9
    for s in (-1, 1):
        capsule((x + s * 0.27, 0, sh), (x + s * 0.36, -0.04, sh - torso * 0.85), 0.065, skin)
        capsule((x + s * 0.27, 0, sh), (x + s * 0.30, 0, sh - torso * 0.25), 0.085, topm)
    capsule((x, 0, sh), (x, 0, sh + 0.12), 0.08, skin)
    sphere((x, 0, hz), R, skin, scale=(1, 0.95, 1.05))
    face(x, 0, hz, R)
    if role == "mom":
        sphere((x, 0.04, hz + R * 0.12), R * 1.08, hairm, scale=(1.05, 1.0, 0.98))
        rounded_box((x, 0.12, hz - R * 0.6), (R * 2.15, R * 0.9, R * 2.0), hairm, 0.15)
        sphere((x - R * 0.35, -R * 0.62, hz + R * 0.62), R * 0.5, hairm, scale=(1.4, 0.6, 0.6), rot=(0, 0.35, 0))
    elif role == "dad":
        sphere((x, 0.05, hz + R * 0.2), R * 1.04, hairm, scale=(1.02, 1.0, 0.85))
        sphere((x + R * 0.2, -R * 0.55, hz + R * 0.66), R * 0.42, hairm, scale=(1.5, 0.7, 0.5), rot=(0, -0.3, 0))
    else:
        sphere((x, 0.04, hz + R * 0.14), R * 1.07, hairm, scale=(1.04, 1.0, 0.96))
        sphere((x, R * 0.9, hz + R * 0.55), R * 0.42, hairm)
        sphere((x + R * 0.6, -R * 0.5, hz + R * 0.75), R * 0.13, mat("clip", "#FF5A8A", 0.3))


def baby(x, onesie="#7FD1FF", hair="#8B5A2B"):
    skin = mat("skin", SKIN, 0.45, sss=0.15)
    om = mat("onesie" + onesie, onesie, 0.65)
    R = 0.34
    sphere((x, 0, 0.2), 0.24, mat("diaper", "#BFE8FF", 0.7), scale=(1.1, 1.0, 0.8))
    sphere((x, 0, 0.42), 0.26, om, scale=(1, 0.95, 1.1))
    for s in (-1, 1):
        capsule((x + s * 0.11, -0.02, 0.18), (x + s * 0.13, -0.06, 0.05), 0.08, om)
        sphere((x + s * 0.13, -0.1, 0.04), 0.075, mat("sock", "#FFFFFF", 0.6), scale=(1, 1.4, 0.7))
        capsule((x + s * 0.22, 0, 0.55), (x + s * 0.3, -0.06, 0.34), 0.065, om)
        sphere((x + s * 0.31, -0.07, 0.32), 0.065, skin)
    for zz in (0.36, 0.46, 0.56):
        sphere((x, -0.245, zz), 0.022, mat("button", "#FFFFFF", 0.3))
    hz = 0.62 + R * 0.9
    sphere((x, 0, hz), R, skin, scale=(1.05, 0.98, 1.0))
    face(x, 0, hz, R, eye=0.33, baby=True)
    sphere((x, 0.06, hz + R * 0.55), R * 0.6, mat("hair" + hair, hair, 0.5), scale=(1.1, 1.0, 0.45))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.05, minor_radius=0.02, location=(x + 0.03, -0.05, hz + R * 1.02), rotation=(math.pi / 2, 0, 0))
    o = bpy.context.object
    o.data.materials.append(mat("hair" + hair, hair, 0.5))
    smooth(o, 1)


def garden():
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
    g = bpy.context.object
    g.data.materials.append(mat("grass", "#7CCB5B", 0.9))
    for (gx, gy, r, c) in ((-4.2, 6, 1.4, "#5DBB4A"), (4.5, 7, 1.8, "#4FAF45"), (-1.5, 9, 2.2, "#62C24F"), (2.0, 10, 2.6, "#56B94B")):
        sphere((gx, gy, r * 1.4), r, mat("bush" + c, c, 0.85), scale=(1, 1, 0.9))
    for i, c in enumerate(("#FF6B8B", "#FFD21F", "#FF8C42", "#B07CFF", "#FF6B8B", "#FFD21F")):
        fx = -3.2 + i * 1.3
        sphere((fx, 2.2 + (i % 2) * 0.6, 0.12), 0.12, mat("flower" + c, c, 0.4))
    w = bpy.context.scene.world or bpy.data.worlds.new("w")
    bpy.context.scene.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = hexc("#A8DBFF")
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.9


def lights():
    bpy.ops.object.light_add(type="SUN", location=(4, -6, 8))
    sun = bpy.context.object
    sun.data.energy = 3.2
    sun.data.angle = math.radians(12)
    sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(30))
    bpy.ops.object.light_add(type="AREA", location=(-3, -5, 3))
    fill = bpy.context.object
    fill.data.energy = 400
    fill.data.size = 5
    fill.rotation_euler = (math.radians(70), 0, math.radians(-30))


def camera(loc, target, lens=50):
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    d = [target[i] - loc[i] for i in range(3)]
    cam.rotation_euler = (math.atan2(math.hypot(d[0], d[1]), -d[2]), 0, math.atan2(d[1], d[0]) - math.pi / 2)
    cam.data.lens = lens
    bpy.context.scene.camera = cam
    return cam


def render(path, w=1280, h=720, samples=48):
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
person(-1.35, "mom", "#FF7FA8", "#5A3420", 1.0)
person(-0.15, "dad", "#3FAE6A", "#2E1F14", 1.08)
person(0.95, "sis", "#FFC83D", "#6B3E1F", 1.0)
baby(1.8)
camera((0.15, -6.4, 1.55), (0.15, 0, 1.0), lens=42)
render(os.path.join(OUT, "family-3d.png"))
camera((1.8, -1.9, 0.95), (1.8, 0, 0.78), lens=60)
render(os.path.join(OUT, "momo-3d.png"), 960, 720)
print("done")
