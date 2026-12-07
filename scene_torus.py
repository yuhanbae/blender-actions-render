import bpy, os
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
bpy.ops.mesh.primitive_torus_add(major_radius=2.2, minor_radius=0.55, location=(0,0,1.4))
t=bpy.context.active_object
m=bpy.data.materials.new("Torus"); m.diffuse_color=(0.2,0.55,0.95,1); t.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=24, location=(0,0,0))
p=bpy.context.active_object
mp=bpy.data.materials.new("Plane"); mp.diffuse_color=(0.75,0.72,0.68,1); p.data.materials.append(mp)
bpy.ops.object.light_add(type='AREA', location=(5,-5,7)); bpy.context.active_object.data.energy=900
bpy.ops.object.camera_add(location=(8,-9,5))
import mathutils
c=bpy.context.active_object
c.rotation_euler=(mathutils.Vector((0,0,1.4))-c.location).to_track_quat('-Z','Y').to_euler()
bpy.context.scene.camera=c
sc=bpy.context.scene
sc.render.engine='BLENDER_EEVEE_NEXT' if bpy.app.version>=(4,2) else 'BLENDER_EEVEE'
sc.render.resolution_x=800; sc.render.resolution_y=600
sc.eevee.taa_samples=24
sc.render.filepath=os.environ.get("OUT","/tmp/torus.png")
bpy.ops.render.render(write_still=True)
print("TORUS_OK "+bpy.app.version_string+" "+sc.render.filepath)
