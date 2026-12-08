import bpy, math

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

bpy.ops.mesh.primitive_torus_add(major_radius=2, minor_radius=0.6)
torus = bpy.context.object
bpy.ops.object.shade_smooth()
mat = bpy.data.materials.new("gold")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (1.0, 0.6, 0.1, 1)
bsdf.inputs["Metallic"].default_value = 1.0
bsdf.inputs["Roughness"].default_value = 0.25
torus.data.materials.append(mat)

# one spin over 3 seconds
scene.frame_start, scene.frame_end = 1, 72
for frame, angle in ((1, 0), (73, 2 * math.pi)):
    torus.rotation_euler = (angle, angle, 0)
    torus.keyframe_insert("rotation_euler", frame=frame)

bpy.ops.object.camera_add(location=(0, -9, 4), rotation=(math.radians(66), 0, 0))
scene.camera = bpy.context.object
bpy.ops.object.light_add(type="AREA", location=(3, -4, 6))
bpy.context.object.data.energy = 800
scene.world = bpy.data.worlds.new("world")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.05, 0.08, 0.15, 1)

# use the GPU, and stop if there is none
scene.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "CUDA"
prefs.get_devices()
for d in prefs.devices:
    d.use = d.type == "CUDA"
if not any(d.use for d in prefs.devices):
    raise SystemExit("No GPU found")
scene.cycles.device = "GPU"
scene.cycles.samples = 32
scene.cycles.use_denoising = False
scene.render.use_persistent_data = True

scene.render.resolution_x, scene.render.resolution_y = 1280, 720
scene.render.fps = 24
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.filepath = "/kaggle/working/shot.mp4"
bpy.ops.render.render(animation=True)
