"""Headless Blender test scene: proves the ARM64-phone -> Actions -> render path works."""
import bpy, sys, json, os

# clean scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# ground plane
bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
plane = bpy.context.active_object
mat = bpy.data.materials.new("Ground"); mat.diffuse_color = (0.18, 0.2, 0.22, 1)
plane.data.materials.append(mat)

# Suzanne (the Blender monkey) — the canonical test mesh
bpy.ops.mesh.primitive_monkey_add(size=2, location=(0, 0, 1.2))
monkey = bpy.context.active_object
mat2 = bpy.data.materials.new("Monkey"); mat2.diffuse_color = (0.85, 0.35, 0.1, 1)
monkey.data.materials.append(mat2)

# lights + camera
bpy.ops.object.light_add(type='AREA', location=(4, -4, 6))
bpy.context.active_object.data.energy = 800
bpy.ops.object.light_add(type='SUN', location=(-3, 2, 8))
bpy.ops.object.camera_add(location=(7, -8, 5))
cam = bpy.context.active_object
import mathutils
cam.rotation_euler = (mathutils.Vector((0, 0, 1.2)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
bpy.context.scene.camera = cam

# engine + output
bpy.context.scene.render.engine = 'BLENDER_EEVEE_NEXT' if bpy.app.version >= (4, 2) else 'BLENDER_EEVEE'
bpy.context.scene.render.resolution_x = 640
bpy.context.scene.render.resolution_y = 480
bpy.context.scene.eevee.taa_samples = 16 if hasattr(bpy.context.scene, 'eevee') else 16
bpy.context.scene.render.filepath = os.environ.get("OUT", "/tmp/render.png")
bpy.context.scene.render.image_settings.file_format = 'PNG'

meta = {
    "blender_version": list(bpy.app.version),
    "blender_version_string": bpy.app.version_string,
    "engine": bpy.context.scene.render.engine,
    "build_platform": bpy.app.build_platform.decode() if isinstance(bpy.app.build_platform, bytes) else bpy.app.build_platform,
    "objects": len(bpy.data.objects),
    "python": sys.version.split()[0],
}
print("RENDER_META " + json.dumps(meta))
bpy.ops.render.render(write_still=True)
print("RENDER_WROTE " + bpy.context.scene.render.filepath)
