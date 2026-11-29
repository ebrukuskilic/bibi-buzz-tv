"""The family of the family songs from ready-made Mixamo characters (Blender, Cycles on the CPU).  Run by .github/workflows/lab-3d-mixamo.yml:

  blender -b -P tools/blender_mixamo.py -- assets_dir out_dir

assets_dir holds <role>.fbx (dad, mom, granny, cousin, sis, bro: characters in T-pose) and anim-<name>.fbx (Mixamo animations without a
skin).  Writes out_dir/family-mixamo.png (everyone in a sunny garden, waving or in a happy idle) and out_dir/baby-mixamo.png."""
import math
import os
import re
import sys

import bpy
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
args = sys.argv[sys.argv.index("--") + 1:]
ASSETS, OUT = args[0], args[1]
os.makedirs(OUT, exist_ok=True)

# role -> (height in metres, x on the stage, animation, frame of the animation)
CAST = [("granny", 1.55, -3.0, "Happy Idle", 30), ("dad", 1.85, -1.9, "Waving", 22), ("mom", 1.70, -0.8, "Waving", 34),
        ("cousin", 1.50, 0.3, "Happy Idle", 50), ("sis", 1.15, 1.25, "Waving", 28), ("bro", 1.25, 2.1, "Happy Idle", 12)]


def hexc(h):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    return tuple([c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb] + [1.0])


def mat(color, rough=0.8):
    m = bpy.data.materials.new("m" + color)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexc(color)
    b.inputs["Roughness"].default_value = rough
    return m


def import_fbx(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    return [o for o in bpy.data.objects if o not in before]


def load_actions():
    acts = {}
    for f in sorted(os.listdir(ASSETS)):
        if f.startswith("anim-") and f.endswith(".fbx"):
            name = f[5:-4]
            objs = import_fbx(os.path.join(ASSETS, f))
            for o in objs:
                if o.type == "ARMATURE" and o.animation_data and o.animation_data.action:
                    acts[name] = o.animation_data.action
                    acts[name].use_fake_user = True
                    for fc in getattr(acts[name], "fcurves", []):      # (one bone naming for all: "mixamorig2:Hips" -> "mixamorig:Hips")
                        fc.data_path = re.sub(r"mixamorig\d*:", "mixamorig:", fc.data_path)
            for o in objs:
                bpy.data.objects.remove(o, do_unlink=True)
    print("actions:", list(acts))
    return acts


def bbox_height(objs):
    zs = []
    for o in objs:
        if o.type == "MESH":
            for c in o.bound_box:
                zs.append((o.matrix_world @ Vector(c)).z)
    return (min(zs), max(zs)) if zs else (0.0, 1.8)


def place(role, height, x, action, frame, acts, baby=False):
    path = os.path.join(ASSETS, role + ".fbx")
    if not os.path.exists(path):
        print("missing", path)
        return None
    objs = import_fbx(path)
    arm = next((o for o in objs if o.type == "ARMATURE"), None)
    root = arm or objs[0]
    if arm:                                                           # (each Mixamo character has its own bone prefix: make it the animations' one)
        for b in arm.data.bones:
            b.name = re.sub(r"^mixamorig\d*:", "mixamorig:", b.name)
    if arm and action in acts:
        arm.animation_data_create()
        arm.animation_data.action = acts[action]
        slots = getattr(acts[action], "slots", None)                 # (Blender 4.4+: an action plays through one of its slots)
        if slots and not arm.animation_data.action_slot:
            arm.animation_data.action_slot = slots[0]
    bpy.context.scene.frame_set(frame)
    bpy.context.view_layer.update()
    lo, hi = bbox_height(objs)
    k = height / max(0.01, hi - lo)
    root.scale = tuple(v * k for v in root.scale)
    bpy.context.view_layer.update()
    lo, hi = bbox_height(objs)
    root.location.z -= lo
    root.location.x = x
    root.rotation_euler.z = 0.0
    if baby and arm:                                                  # a baby: the big head and short limbs of a toddler
        pb = arm.pose.bones
        for b in pb:
            n = b.name.lower()
            if n.endswith("head"):
                b.scale = (1.45, 1.45, 1.45)
            if "spine" in n:
                b.scale = (1.1, 0.85, 1.1)
            if "upleg" in n or n.endswith("leg"):
                b.scale = (1.15, 0.7, 1.15)
    return objs


def garden():
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    bpy.context.object.data.materials.append(mat("#8FD46B", 0.95))
    for (gx, gy, r, c) in ((-6, 9, 2.2, "#62C24F"), (6, 10, 2.6, "#55B947"), (-2, 13, 3.2, "#6BC954"), (3, 14, 3.6, "#5CBF4C")):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=(gx, gy, r * 1.25))
        o = bpy.context.object
        o.data.materials.append(mat(c, 0.9))
        for p in o.data.polygons:
            p.use_smooth = True
    w = bpy.data.worlds.new("w")
    bpy.context.scene.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = hexc("#CFEAFF")
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.0


def lights():
    bpy.ops.object.light_add(type="SUN", location=(4, -6, 8))
    s = bpy.context.object
    s.data.energy = 3.5
    s.data.angle = math.radians(15)
    s.rotation_euler = (math.radians(50), math.radians(10), math.radians(25))
    bpy.ops.object.light_add(type="AREA", location=(-3, -6, 3.5))
    f = bpy.context.object
    f.data.energy = 900
    f.data.size = 7
    f.rotation_euler = (math.radians(68), 0, math.radians(-25))


def camera(loc, target, lens):
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    d = [target[i] - loc[i] for i in range(3)]
    cam.rotation_euler = (math.atan2(math.hypot(d[0], d[1]), -d[2]), 0, math.atan2(d[1], d[0]) - math.pi / 2)
    cam.data.lens = lens
    bpy.context.scene.camera = cam


def render(path, w=1280, h=720):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 64
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = w, h
    try:
        sc.view_settings.view_transform = "AgX"
        sc.view_settings.look = "AgX - Punchy"
    except Exception:
        pass
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


acts = load_actions()
garden()
lights()
for role, hgt, x, action, frame in CAST:
    place(role, hgt, x, action, frame, acts)
bpy.context.scene.frame_set(1)
camera((-0.45, -8.4, 1.5), (-0.45, 0, 0.95), 38)
render(os.path.join(OUT, "family-mixamo.png"))
place("bro", 0.8, 3.0, "Happy Idle", 40, acts, baby=True)
camera((2.4, -3.6, 0.95), (2.4, 0, 0.7), 42)
render(os.path.join(OUT, "baby-mixamo.png"))
print("done")
