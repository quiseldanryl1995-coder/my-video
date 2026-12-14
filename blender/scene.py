import bpy, math
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# --- Brainrot Money Value Visualization ---
# Theme: "Different money value in every country" — Vertical Shorts Edition
# Brainrot style: exaggerated, meme-heavy, colorful, chaotic, optimized for 9:16

# Clean up anything left from factory settings
for obj in bpy.data.objects:
    if obj.name.startswith("Camera") or obj.name.startswith("Light") or obj.name == "Cube":
        bpy.data.objects.remove(obj, do_unlink=True)

# Create a central "World Bank" sphere — larger for vertical composition
bpy.ops.mesh.primitive_uv_sphere_add(radius=4, location=(0,0,0))
world_bank = bpy.context.object
world_bank.data.materials.append(bpy.data.materials.new("WorldBank"))
mat_wb = world_bank.data.materials[0]
mat_wb.use_nodes = True
nodes = mat_wb.node_tree.nodes
links = mat_wb.node_tree.links
bsdf = nodes.get("Principled BSDF")
if bsdf:
    bsdf.inputs["Base Color"].default_value = (1, 0.8, 0, 1)  # Bright gold bank
    bsdf.inputs["Metallic"].default_value = 1.0
    bsdf.inputs["Roughness"].default_value = 0.05

# Create country currency nodes around the world — arranged for vertical 9:16
# Positions arranged in a vertical column center + corners for 720x1280 framing
currencies = [
    {"name": "🇺🇸 USD", "value": 1.0, "color": (1, 0.2, 0.2, 1), "position": (0, 3, 0)},     # Top center
    {"name": "🇪🇺 EUR", "value": 0.85, "color": (0.2, 0.4, 1, 1), "position": (-3, 1, 0)},   # Top left
    {"name": "🇯🇵 JPY", "value": 0.007, "color": (1, 0.6, 0, 1), "position": (3, 1, 0)},    # Top right
    {"name": "🇬🇧 GBP", "value": 0.73, "color": (0.8, 0.3, 0.9, 1), "position": (-3, -1, 0)},# Middle left
    {"name": "🇨𝇳 CNY", "value": 0.14, "color": (0, 0.9, 0.3, 1), "position": (3, -1, 0)},  # Middle right
    {"name": "🇮🇳 INR", "value": 0.012, "color": (1, 0.8, 0.1, 1), "position": (0, -3, 0)}, # Bottom center
]

currency_objs = []
for c in currencies:
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=c["position"])
    obj = bpy.context.object
    obj.name = c["name"]

    # Apply color based on currency value — BRIGHTER for low value (brainrot style)
    pulse_factor = 1 - c["value"]
    mat = bpy.data.materials.new(c["name"] + "Mat")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    if bsdf:
        # Exaggerated colors: low value = neon bright, high value = solid
        color_intensity = 0.5 + 0.5 * pulse_factor
        bsdf.inputs["Base Color"].default_value = (*c["color"][:3], 1) * color_intensity
        bsdf.inputs["Metallic"].default_value = 0.7
        bsdf.inputs["Roughness"].default_value = 0.4
    obj.data.materials.append(mat)

    # Add value label as text — larger for vertical format
    bpy.ops.object.text_add(location=c["position"])
    text_obj = bpy.context.object
    text_obj.data.body = f"{c['name']}: {c['value']}x"
    text_obj.data.size = 0.8  # Larger for 9:16
    text_obj.data.extrude = 0.05
    text_obj.data.fill_color = (1, 1, 1, 1)
    text_obj.data.color = (0, 0, 0, 1)
    # Make USD text stand out
    if c["name"] == "🇺🇸 USD":
        text_obj.data.size = 1.2

    # Add connecting line from world bank with curve
    bpy.ops.curve.primitive_bezier_circle_add(radius=0.2, location=c["position"])
    circle = bpy.context.object
    circle.name = "connect_" + c["name"]
    circle.data.body = ""

    currency_objs.append(obj)

# Animate: money values with exaggerated pulse & rotation (60s at 30fps = 1800 frames)
scene.frame_start, scene.frame_end = 1, 1800

for frame, i in ((1, 0), (1800, len(currency_objs))):
    for j, obj in enumerate(currency_objs):
        # Exaggerated pulse: low value = wild flashing, high value = steady
        pulse = 1.0 + 0.8 * (1 - currencies[j]["value"])  # Range: 1.0 to 1.8
        obj.scale = (pulse, pulse, pulse)
        obj.keyframe_insert("scale", frame=frame)

        # Faster rotation, varies by currency index
        obj.rotation_euler.z = (j * 1.5 + frame * 0.05) % (2 * math.pi)
        obj.keyframe_insert("rotation_euler", frame=frame)

# Camera — vertical optimized: orbiting around the world bank
bpy.ops.object.camera_add(location=(0, -15, 8), rotation=(math.radians(80), 0, 0))
camera = bpy.context.object
camera.data.lens = 24  # Wider lens for vertical composition
scene.camera = camera

# Add dynamic brainrot meme text floating — more phrases, vertical stack
meme_texts = [
    "WHEN USD IS KING",
    "POOR COUNTRY CURRENCY",
    "RELATIVE VALUE LUL",
    "GLOBAL MONETARY SLAP",
    "CURRENCY WARS",
    "MONEY PRINT GO BRRR",
    "WORLD BANK VIBRATIONS",
    "FINANCIAL COSMIC RAY",
]
for i, text in enumerate(meme_texts):
    bpy.ops.object.text_add(location=(-5 + i*2.5, 55 - i*6, 6))
    tobj = bpy.context.object
    tobj.data.body = text
    tobj.data.size = 1.5 + (i % 2) * 0.5
    tobj.data.extrude = 0.1
    tobj.data.color = (1, 1, 1, 1)
    tobj.data.fill_color = (0, 0, 0, 0.7)
    # Pulsing alpha animation
    tobj.alpha = 0.8 + 0.2 * (i % 2)
    tobj.keyframe_insert("alpha", frame=1)
    tobj.alpha = 0.3 if i % 2 == 0 else 0.9
    tobj.keyframe_insert("alpha", frame=1800)

# Lighting - explosive colorful brainrot lights for vertical format
# Key light - orange neon
bpy.ops.object.light_add(type='POINT', location=(0, -10, 12))
light1 = bpy.context.object
light1.data.energy = 800
light1.data.color = (1, 0.5, 0.2)  # Bright orange

# Fill light - cyan neon
bpy.ops.object.light_add(type='POINT', location=(8, 5, 8))
light2 = bpy.context.object
light2.data.energy = 600
light2.data.color = (0.2, 0.8, 1)  # Cyan

# Back light - magenta neon
bpy.ops.object.light_add(type='POINT', location=(-8, -5, 10))
light3 = bpy.context.object
light3.data.energy = 600
light3.data.color = (1, 0.2, 0.8)  # Magenta

# Rim light - green neon
bpy.ops.object.light_add(type='POINT', location=(0, 10, 12))
light4 = bpy.context.object
light4.data.energy = 500
light4.data.color = (0.2, 1, 0.5)  # Green

# Rotating sun - colorful
bpy.ops.object.light_add(type='SUN', location=(0, 0, 15))
sun = bpy.context.object
sun.data.energy = 150
sun.data.color = (1, 0.8, 0.5)
# Animate sun rotation
sun.keyframe_insert("rotation_euler", frame=1)
sun.rotation_euler = (0, math.radians(360), 0)
sun.keyframe_insert("rotation_euler", frame=1800)
sun.rotation_euler = (0, 0, 0)

# World background - deep brainrot cosmic
scene.world = bpy.data.worlds.new("brainrot_world")
scene.world.use_nodes = True
world_nodes = scene.world.node_tree.nodes
world_links = scene.world.node_tree.links
bg_node = world_nodes.get("Background")
if bg_node:
    bg_node.inputs["Color"].default_value = (0.05, 0.02, 0.08, 1)  # Dark cosmic background
    # Add some glow effect
    bg_node.inputs["Strength"].default_value = 1.5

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

scene.cycles.samples = 48  # Slightly fewer samples for faster render
scene.render.use_persistent_data = True

# 9:16 vertical format for YouTube Shorts / TikTok / Instagram Reels
# Using 720x1280 — perfect vertical ratio
scene.render.resolution_x, scene.render.resolution_y = 720, 1280
scene.render.fps = 30  # 30fps for smooth brainrot

scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
# 9:16 vertical format for YouTube Shorts
scene.render.filepath = "/kaggle/working/money_value_shot_9x16.mp4"

# Enable denoising for cleaner look with fewer samples
scene.cycles.use_denoising = True

bpy.ops.render.render(animation=True)
print("✅ Render complete! Video saved to /kaggle/working/money_value_shot_9x16.mp4")
⚠️ Brainrot mode: ACTIVE 🧠💸🪙