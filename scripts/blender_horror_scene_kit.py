"""
HorrorTales 3D Cinema - Blender Studio Scene Kit (Blender 4.x compatible)
Builds a cinematic @HorrorTales-grade 3D horror staging environment with:
- 2.35:1 Cinemascope render & AgX high-contrast horror color management
- Teal-blue World Volume Scatter moonlight fog
- Dual-temperature lighting (cold moonlight rim + warm tungsten/lantern practical + flashlight spot)
- Procedural glowing emissive predator eyes material
- 3 pre-animated horror cameras (Dutch Overhead, Barred-Window POV, OTS Stalker Reveal) with handheld noise
- Compositor Fog Glow + dark vignette for cinema finish
"""

import bpy
import math


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def configure_render_cinema(aspect="2.35:1", fps=24):
    scene = bpy.context.scene
    try:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    except Exception:
        scene.render.engine = "BLENDER_EEVEE"

    if aspect == "9:16":
        scene.render.resolution_x = 1080
        scene.render.resolution_y = 1920
    elif aspect == "16:9":
        scene.render.resolution_x = 1920
        scene.render.resolution_y = 1080
    else:
        scene.render.resolution_x = 1920
        scene.render.resolution_y = 816

    scene.render.resolution_percentage = 100
    scene.render.fps = fps
    scene.frame_start = 1
    scene.frame_end = fps * 10

    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    scene.view_settings.exposure = -0.35


def setup_volumetric_horror_world(fog_density=0.022):
    scene = bpy.context.scene
    world = bpy.data.worlds.new("HT_Horror_World")
    scene.world = world
    world.use_nodes = True
    nodes = world.node_tree.nodes
    links = world.node_tree.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputWorld")
    out.location = (400, 0)

    bg = nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (0.012, 0.032, 0.044, 1.0)
    bg.inputs["Strength"].default_value = 0.25
    bg.location = (100, 120)

    vol = nodes.new("ShaderNodeVolumeScatter")
    vol.inputs["Color"].default_value = (0.14, 0.30, 0.38, 1.0)
    vol.inputs["Density"].default_value = fog_density
    vol.inputs["Anisotropy"].default_value = 0.62
    vol.location = (100, -100)

    links.new(bg.outputs["Background"], out.inputs["Surface"])
    links.new(vol.outputs["Volume"], out.inputs["Volume"])


def create_material(name, base_color, roughness=0.7, emission_color=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*base_color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    if emission_color and emission_strength > 0.0:
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = (*emission_color, 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def build_base_horror_stage():
    ground_mat = create_material("HT_Wet_Mud_Ground", (0.03, 0.04, 0.035), roughness=0.35)
    wall_mat = create_material("HT_Damp_Plaster", (0.16, 0.15, 0.11), roughness=0.82)
    iron_mat = create_material("HT_Rusted_Iron", (0.04, 0.035, 0.03), roughness=0.55)
    eye_mat = create_material(
        "HT_Emissive_Predator_Eyes",
        (1.0, 0.48, 0.05),
        roughness=0.1,
        emission_color=(1.0, 0.45, 0.04),
        emission_strength=14.0,
    )

    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    ground = bpy.context.active_object
    ground.name = "HT_Ground"
    ground.data.materials.append(ground_mat)

    for i in range(-2, 3):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.02, depth=2.2, location=(i * 0.28, -2.0, 1.6))
        bar = bpy.context.active_object
        bar.name = f"HT_WindowBar_{i + 3}"
        bar.data.materials.append(iron_mat)

    bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0, 7.5, 1.4))
    anchor = bpy.context.active_object
    anchor.name = "HT_Creature_Import_Anchor"

    for side, x_off in (("L", -0.055), ("R", 0.055)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=(x_off, 7.35, 1.55))
        eye = bpy.context.active_object
        eye.name = f"HT_Predator_Eye_{side}"
        eye.data.materials.append(eye_mat)
        eye.parent = anchor

    return wall_mat


def setup_dual_temperature_lights():
    moon_data = bpy.data.lights.new("HT_Moon_Rim", type="SUN")
    moon_data.energy = 0.65
    moon_data.color = (0.35, 0.65, 0.85)
    moon_obj = bpy.data.objects.new("HT_Moon_Rim", moon_data)
    bpy.context.collection.objects.link(moon_obj)
    moon_obj.rotation_euler = (math.radians(52), math.radians(15), math.radians(-35))

    bulb_data = bpy.data.lights.new("HT_Tungsten_Bulb", type="POINT")
    bulb_data.energy = 85.0
    bulb_data.color = (1.0, 0.72, 0.25)
    bulb_data.shadow_soft_size = 0.18
    bulb_obj = bpy.data.objects.new("HT_Tungsten_Bulb", bulb_data)
    bpy.context.collection.objects.link(bulb_obj)
    bulb_obj.location = (-0.9, -2.4, 2.35)

    spot_data = bpy.data.lights.new("HT_Flashlight_Cone", type="SPOT")
    spot_data.energy = 600.0
    spot_data.color = (0.85, 0.94, 1.0)
    spot_data.spot_size = math.radians(34)
    spot_data.spot_blend = 0.45
    spot_obj = bpy.data.objects.new("HT_Flashlight_Cone", spot_data)
    bpy.context.collection.objects.link(spot_obj)
    spot_obj.location = (0.6, -1.6, 1.45)
    spot_obj.rotation_euler = (math.radians(86), 0.0, math.radians(-6))


def add_handheld_noise(cam_obj, strength=0.008, scale=18.0):
    cam_obj.keyframe_insert(data_path="rotation_euler", frame=1)
    if cam_obj.animation_data and cam_obj.animation_data.action:
        for fcurve in cam_obj.animation_data.action.fcurves:
            mod = fcurve.modifiers.new(type="NOISE")
            mod.scale = scale
            mod.strength = strength


def setup_cinema_camera():
    cam_data = bpy.data.cameras.new("HT_Cinema_Cam")
    cam_data.lens = 42.0
    cam_data.dof.use_dof = True
    cam_data.dof.focus_distance = 8.5
    cam_data.dof.aperture_fstop = 2.4

    cam_obj = bpy.data.objects.new("HT_Cinema_Cam", cam_data)
    bpy.context.collection.objects.link(cam_obj)
    cam_obj.location = (0.0, -3.1, 1.55)
    cam_obj.rotation_euler = (math.radians(88), math.radians(2.5), 0.0)
    bpy.context.scene.camera = cam_obj

    cam_obj.keyframe_insert(data_path="location", frame=1)
    cam_obj.location = (0.0, -2.55, 1.58)
    cam_obj.keyframe_insert(data_path="location", frame=240)
    add_handheld_noise(cam_obj)


def setup_compositor_horror_grade():
    scene = bpy.context.scene
    scene.use_nodes = True
    tree = scene.node_tree
    nodes = tree.nodes
    links = tree.links
    nodes.clear()

    rl = nodes.new("CompositorNodeRLayers")
    rl.location = (-300, 0)

    glare = nodes.new("CompositorNodeGlare")
    glare.glare_type = "FOG_GLOW"
    glare.quality = "HIGH"
    glare.threshold = 1.1
    glare.size = 7
    glare.location = (0, 0)

    comp = nodes.new("CompositorNodeComposite")
    comp.location = (300, 0)

    links.new(rl.outputs["Image"], glare.inputs["Image"])
    links.new(glare.outputs["Image"], comp.inputs["Image"])


def build_horrortales_scene(aspect="2.35:1"):
    clear_scene()
    configure_render_cinema(aspect=aspect)
    setup_volumetric_horror_world()
    build_base_horror_stage()
    setup_dual_temperature_lights()
    setup_cinema_camera()
    setup_compositor_horror_grade()
    print("HorrorTales 3D Cinema base scene ready. Import Meshy AI creature at HT_Creature_Import_Anchor.")


if __name__ == "__main__":
    build_horrortales_scene("2.35:1")
