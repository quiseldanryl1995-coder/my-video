import bpy, math
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# --- Brainrot Money Value Visualization ---
# Theme: "Different money value in every country"
# Colors representing different currencies/regions
# Brainrot style: exaggerated, meme-heavy, colorful, chaotic

# Clean up anything left from factory settings
for obj in bpy.data.objects:
    if obj.name.startswith("Camera") or obj.name.startswith("Light") or obj.name == "Cube":
        bpy.data.objects.remove(obj, do_unlink=True)

# Create a central "World Bank" sphere
bpy.ops.mesh.primitive_uv_sphere_add(radius=3, location=(0,0,0))
world_bank = bpy.context.object
world_bank.data.materials.append(bpy.data.materials.new("WorldBank"))
mat_wb = world_bank.data.materials[0]
mat_wb.use_nodes = True
nodes = mat_wb.node_tree.nodes
links = mat_wb.node_tree.links
bsdf = nodes.get("Principled BSDF")
if bsdf:
    bsdf.inputs["Base Color"].default_value = (0.8, 0.8, 0.2, 1)  # Gold/yellow bank
    bsdf.inputs["Metallic"].default_value = 0.9
    bsdf.inputs["Roughness"].default_value = 0.1

# Create country currency nodes around the world
currencies = [
    {"name": "🇺🇸 USD", "value": 1.0, "color": (1, 0, 0, 1), "position": (-7, 2, 0)},
    {"name": "🇪🇺 EUR", "value": 0.85, "color": (0, 0.5, 1, 1), "position": (0, 2, 0)},
    {"name": "🇯🇵 JPY", "value": 0.007, "color": (1, 0.5, 0, 1), "position": (7, 2, 0)},
    {"name": "🇬🇧 GBP", "value": 0.73, "color": (0.5, 0.2, 0.8, 1), "position": (-7, -2, 0)},
    {"name": "🇨🇳 CNY", "value": 0.14, "color": (0, 0.8, 0.2, 1), "position": (0, -2, 0)},
    {"name": "🇮🇳 INR", "value": 0.012, "color": (1, 0.6, 0, 1), "position": (7, -2, 0)},
]

currency_objs = []
for c in currencies:
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.8, location=c["position"])
    obj = bpy.context.object
    obj.name = c["name"]

    # Apply color based on currency value
    mat = bpy.data.materials.new(c["name"] + "Mat")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = c["color"] + (1,)
        bsdf.inputs["Metallic"].default_value = 0.3
        bsdf.inputs["Roughness"].default_value = 0.6
    obj.data.materials.append(mat)

    # Add value label as text
    bpy.ops.object.text_add(location=c["position"])
    text_obj = bpy.context.object
    text_obj.data.body = f"{c['name']}: {c['value']}x USD"
    text_obj.data.size = 0.4
    text_obj.data.extrude = 0.02
    text_obj.data.fill_color = (1, 1, 1, 1)
    text_obj.data.color = (0, 0, 0, 1)

    # Add connecting line from world bank
    # Create a curve line
    bpy.ops.curve.primitive_bezier_circle_add(radius=0.1, location=c["position"])
    circle = bpy.context.object
    circle.name = "connect_" + c["name"]
    circle.data.body = ""

    currency_objs.append(obj)

# Animate: money values rotating/oscillating (60 seconds at 30fps = 1800 frames)
scene.frame_start, scene.frame_end = 1, 1800

for frame, i in ((1, 0), (1800, len(currency_objs))):
    for j, obj in enumerate(currency_objs):
        # Pulse effect based on currency value
        pulse = 0.8 + 0.2 * (1 - currencies[j]["value"])  # Low value = brighter
        obj.scale = (pulse, pulse, pulse)
        obj.keyframe_insert("scale", frame=frame)

        # Rotate slowly over time
        obj.rotation_euler.z = (j * 0.5 + frame * 0.01) % (2 * math.pi)
        obj.keyframe_insert("rotation_euler", frame=frame)

# Camera
bpy.ops.object.camera_add(location=(0, -12, 5), rotation=(math.radians(70), 0, 0))
camera = bpy.context.object
camera.data.lens = 35
scene.camera = camera

# Add some brainrot meme text floating
meme_texts = [
    "WHEN USD IS KING",
    "POOR COUNTRY CURRENCY",
    "RELATIVE VALUE LUL",
    "GLOBAL MONETARY SLAP",
]
for i, text in enumerate(meme_texts):
    bpy.ops.object.text_add(location=(-6 + i*4, 5, 4))
    tobj = bpy.context.object
    tobj.data.body = text
    tobj.data.size = 0.8 + i * 0.1
    tobj.data.extrude = 0.05
    tobj.data.color = (1, 1, 1, 1)
    tobj.data.fill_color = (0, 0, 0, 0.5)
    # Animate fade-in
    tobj.keyframe_insert("alpha", frame=1)
    tobj.alpha = 1 if i < 2 else 0
    tobj.keyframe_insert("alpha", frame=1800)

# Lighting - colorful brainrot lights
bpy.ops.object.light_add(type='POINT', location=(5, 5, 8))
light1 = bpy.context.object
light1.data.energy = 500
light1.data.color = (1, 0.5, 0)  # Orange

bpy.ops.object.light_add(type='POINT', location=(-5, -5, 8))
light2 = bpy.context.object
light2.data.energy = 500
light2.data.color = (0, 0.5, 1)  # Blue

bpy.ops.object.light_add(type='SUN', location=(0, 0, 10))
sun = bpy.context.object
sun.data.energy = 200
sun.data.color = (0.9, 0.9, 0.9)

# World background
scene.world = bpy.data.worlds.new("brainrot_world")
scene.world.use_nodes = True
world_nodes = scene.world.node_tree.nodes
world_links = scene.world.node_tree.links
bg_node = world_nodes.get("Background")
if bg_node:
    bg_node.inputs["Color"].default_value = (0.02, 0.02, 0.05, 1)  # Dark brainrot background

# Render settings - GPU if available, otherwise CPU
try:
    scene.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "CUDA"
    if any(d.type == "CUDA" for d in prefs.devices):
        for d in prefs.devices:
            d.use = True
    scene.cycles.device = "GPU"
except:
    scene.render.engine = "BLENDER_EEVEE"

scene.cycles.samples = 64
scene.render.use_persistent_data = True

scene.render.resolution_x, scene.render.resolution_y = 1280, 720
scene.render.fps = 30  # 30fps for smooth brainrot

scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.filepath = "/kaggle/working/money_value_shot_60s.mp4"

bpy.ops.render.render(animation=True)
print("✅ Render complete! Video saved to /kaggle/working/money_value_shot_60s.mp4")
⚠️ Brainrot mode: ACTIVE 🧠💸