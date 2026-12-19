"""3D example for Blender: an orange cube jumps 2 m, spins 360 degrees and lands with a squash.
Frames 1-72 at 24 fps (3 s). Run without opening Blender:
  blender -b -P make_cube.py
It saves scene.blend and renders frames to render/, then ffmpeg makes cube.mp4.
"""
import bpy, math, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# --- objects: floor, cube, camera, sun ---
bpy.ops.mesh.primitive_plane_add(size=20)
floor = bpy.context.object
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.5))
cube = bpy.context.object

def material(name, rgb, rough=0.5):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    return m
floor.data.materials.append(material("Floor", (0.16, 0.22, 0.38), 0.8))
cube.data.materials.append(material("Cube", (1.0, 0.35, 0.05), 0.35))

bpy.ops.object.camera_add(location=(4.2, -4.6, 2.4))
cam = bpy.context.object
target = bpy.data.objects.new("Target", None); scene.collection.objects.link(target)
target.location = (0, 0, 1.2)
cam.constraints.new("TRACK_TO").target = target
scene.camera = cam
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), math.radians(10), math.radians(30)))
bpy.context.object.data.energy = 5
bpy.context.object.data.angle = math.radians(8)   # soft shadow edge
world = bpy.data.worlds.new("Sky"); scene.world = world
world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.35, 0.55, 0.95, 1); bg.inputs["Strength"].default_value = 0.6

# --- keyframes: (frame, height of cube bottom, spin degrees, squash 1 = normal) ---
KEYS = [(1, 0, 0, 1), (6, 0, 0, 0.75), (10, 0, 0, 1.1),       # crouch, then push off
        (24, 2, 270, 1), (40, 0, 360, 1.05), (44, 0, 360, 0.7), # top of the jump, land, squash
        (50, 0, 360, 1.05), (56, 0, 360, 1), (72, 0, 360, 1)]   # settle and hold
for frame, h, spin, sq in KEYS:
    cube.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)     # keep the volume when squashing
    cube.location.z = h + 0.5 * sq
    cube.rotation_euler.z = math.radians(spin)
    for path in ("location", "rotation_euler", "scale"):
        cube.keyframe_insert(path, frame=frame)

# --- render settings ---
scene.frame_start, scene.frame_end = 1, 72
scene.render.fps = 24
scene.render.resolution_x = scene.render.resolution_y = 1080
engines = [i.identifier for i in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
scene.render.engine = next(e for e in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "BLENDER_WORKBENCH") if e in engines)
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "Standard"   # strong colours, not washed out
scene.render.filepath = os.path.join(HERE, "render", "f_")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "scene.blend"))
bpy.ops.render.render(animation=True)

subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "24", "-start_number", "1",
                "-i", os.path.join(HERE, "render", "f_%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                os.path.join(HERE, "cube.mp4")], check=True)
print("cube.mp4 done with", scene.render.engine)
