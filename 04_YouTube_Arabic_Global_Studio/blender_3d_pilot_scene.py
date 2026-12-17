"""
Real Headless Blender 3D Scene Builder & Animator (`blender_3d_pilot_scene.py`)
Optimized for 4-Way Parallel Cloud Matrix Rendering (`xvfb-run` + `BLENDER_EEVEE` AgX).
Driven via:
  xvfb-run -a blender -b -noaudio -P blender_3d_pilot_scene.py -- <shot_id> <num_frames> <out_dir> <mode>
Modes:
  - anim  : renders 24fps 3D animated PNG sequence for <shot_id> (1..4)
  - thumb : renders a single 1280x720 16-sample 3D exploded cross-section hero frame

Aesthetic: Fern / Zack D. Films / Hoog tactile 3D brushed metal & studio clay
Story (100% Standalone Engineering & Survival Mystery — Zero Product Ads):
  "How a Flight Black Box Survives a 1,100°C Crash, 3,400G Impact & 6,000m Ocean Abyss"
"""
import math
import os
import random
import sys
import bpy


def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = ["1", "96", "/tmp/shot1", "anim"]
    shot_id = int(argv[0])
    num_frames = int(argv[1])
    out_dir = argv[2]
    mode = argv[3] if len(argv) > 3 else "anim"
    return shot_id, num_frames, out_dir, mode


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for m in list(bpy.data.materials):
        bpy.data.materials.remove(m)


def set_input_safe(node, names, val):
    for n in names:
        if n in node.inputs:
            try:
                node.inputs[n].default_value = val
            except Exception:
                pass
            return


def make_studio_mat(name, rgba, roughness=0.38, metallic=0.0, emission_rgba=None, emission_strength=0.0):
    """Fast, clean Principled BSDF studio material (zero slow per-fragment 3D CPU noise)."""
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()

    out = nodes.new(type="ShaderNodeOutputMaterial")
    bsdf = nodes.new(type="ShaderNodeBsdfPrincipled")
    set_input_safe(bsdf, ["Base Color"], rgba)
    set_input_safe(bsdf, ["Roughness"], roughness)
    set_input_safe(bsdf, ["Metallic"], metallic)
    set_input_safe(bsdf, ["Specular IOR Level", "Specular"], 0.35)

    if emission_rgba and emission_strength > 0:
        set_input_safe(bsdf, ["Emission Color", "Emission"], emission_rgba)
        set_input_safe(bsdf, ["Emission Strength"], emission_strength)

    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def smooth_obj(obj):
    if obj and obj.type == "MESH":
        for poly in obj.data.polygons:
            poly.use_smooth = True


def add_bevel(obj, width=0.03, segments=2):
    mod = obj.modifiers.new(name="Bevel", type="BEVEL")
    mod.width = width
    mod.segments = segments


def configure_render(scene, width, height, samples=4):
    avail = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    if "BLENDER_EEVEE" in avail:
        scene.render.engine = "BLENDER_EEVEE"
    elif "BLENDER_EEVEE_NEXT" in avail:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    else:
        scene.render.engine = "BLENDER_WORKBENCH"

    if hasattr(scene, "eevee"):
        for attr, val in [
            ("taa_render_samples", samples),
            ("samples", samples),
            ("use_gtao", True),
            ("gtao_distance", 0.45),
            ("use_bloom", True),
            ("bloom_intensity", 0.08),
            ("shadow_cube_size", "512"),
            ("shadow_cascade_size", "512"),
        ]:
            if hasattr(scene.eevee, attr):
                try:
                    setattr(scene.eevee, attr, val)
                except Exception:
                    pass

    # Use AgX or Filmic cinematic tone mapping for high-end 3D documentary contrast
    try:
        vt_items = [e.identifier for e in scene.view_settings.bl_rna.properties["view_transform"].enum_items]
        if "AgX" in vt_items:
            scene.view_settings.view_transform = "AgX"
            look_items = [e.identifier for e in scene.view_settings.bl_rna.properties["look"].enum_items]
            if "AgX - Medium High Contrast" in look_items:
                scene.view_settings.look = "AgX - Medium High Contrast"
        elif "Filmic" in vt_items:
            scene.view_settings.view_transform = "Filmic"
    except Exception:
        pass

    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.compression = 15


def setup_studio_world(bg_rgba=(0.035, 0.042, 0.058, 1.0)):
    scene = bpy.context.scene
    world = scene.world or bpy.data.worlds.new("StudioWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = bg_rgba
        bg.inputs["Strength"].default_value = 1.0


def setup_three_point_lights(key_color=(1.0, 0.94, 0.86), rim_color=(0.45, 0.78, 1.0), key_energy=520.0):
    bpy.ops.object.light_add(type="AREA", location=(4.0, -4.4, 5.4))
    key = bpy.context.active_object
    key.data.energy = key_energy
    key.data.size = 3.6
    key.data.color = key_color
    key.rotation_euler = (math.radians(44), 0, math.radians(40))

    bpy.ops.object.light_add(type="AREA", location=(-4.6, -3.0, 3.0))
    fill = bpy.context.active_object
    fill.data.energy = 210.0
    fill.data.size = 4.6
    fill.data.color = (0.80, 0.88, 1.0)
    fill.rotation_euler = (math.radians(55), 0, math.radians(-48))

    bpy.ops.object.light_add(type="AREA", location=(0.0, 5.0, 4.2))
    rim = bpy.context.active_object
    rim.data.energy = 440.0
    rim.data.size = 3.2
    rim.data.color = rim_color
    rim.rotation_euler = (math.radians(-48), 0, 0)


def build_black_box_assembly():
    """Builds an intricate multi-layer 3D Flight Data Recorder (FDR) with separable internal shells."""
    mat_orange = make_studio_mat("SafetyOrange", (0.96, 0.23, 0.03, 1.0), roughness=0.30)
    mat_titanium = make_studio_mat("TitaniumShell", (0.66, 0.70, 0.76, 1.0), roughness=0.24, metallic=0.84)
    mat_silica = make_studio_mat("SilicaInsulation", (0.93, 0.88, 0.74, 1.0), roughness=0.62)
    mat_pcb = make_studio_mat("MemoryPCB", (0.04, 0.44, 0.24, 1.0), roughness=0.32)
    mat_gold = make_studio_mat("GoldTrace", (0.95, 0.74, 0.20, 1.0), roughness=0.22, metallic=0.90)
    mat_chip = make_studio_mat("MemoryChip", (0.08, 0.09, 0.11, 1.0), roughness=0.28,
                               emission_rgba=(0.12, 0.95, 0.58, 1.0), emission_strength=0.85)
    mat_dark = make_studio_mat("DarkSteel", (0.12, 0.13, 0.15, 1.0), roughness=0.36, metallic=0.62)
    mat_stripe = make_studio_mat("ReflectiveStripe", (0.98, 0.88, 0.22, 1.0), roughness=0.22)

    root = bpy.data.objects.new("BlackBoxRoot", None)
    bpy.context.collection.objects.link(root)

    # 1. Base chassis deck + front protective U-handle + corner mounting bolts
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, -0.58))
    base = bpy.context.active_object
    base.scale = (1.70, 0.98, 0.22)
    add_bevel(base, 0.04)
    base.data.materials.append(mat_orange)
    base.parent = root

    for bx in (-1.48, 1.48):
        for by in (-0.76, 0.76):
            bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.075, depth=0.34, location=(bx, by, -0.52))
            bolt = bpy.context.active_object
            bolt.data.materials.append(mat_dark)
            smooth_obj(bolt)
            bolt.parent = root

    # Front carry handle bar
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.62, 0.0, -0.45))
    handle = bpy.context.active_object
    handle.scale = (0.12, 0.56, 0.08)
    add_bevel(handle, 0.02)
    handle.data.materials.append(mat_dark)
    handle.parent = root

    # 2. Inner Solid-State Memory Core (center X=0) with glowing chips & gold bus traces
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.15))
    pcb = bpy.context.active_object
    pcb.scale = (0.82, 0.44, 0.055)
    add_bevel(pcb, 0.01)
    pcb.data.materials.append(mat_pcb)
    pcb.parent = root

    for cx in (-0.46, 0.0, 0.46):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, 0.0, 0.225))
        chip = bpy.context.active_object
        chip.scale = (0.19, 0.27, 0.048)
        add_bevel(chip, 0.01)
        chip.data.materials.append(mat_chip)
        chip.parent = pcb

    for ty in (-0.30, 0.30):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, ty, 0.20))
        trace = bpy.context.active_object
        trace.scale = (0.72, 0.035, 0.015)
        trace.data.materials.append(mat_gold)
        trace.parent = pcb

    # 3. Middle Silica Thermal Barrier Sleeve (slides along +X when exploded)
    bpy.ops.mesh.primitive_cylinder_add(vertices=36, radius=0.56, depth=1.72,
                                        location=(0.0, 0.0, 0.15), rotation=(0, math.radians(90), 0))
    silica = bpy.context.active_object
    smooth_obj(silica)
    silica.data.materials.append(mat_silica)
    silica.parent = root

    # 4. Titanium Inner Armor Cylinder + radial titanium rivet collar
    bpy.ops.mesh.primitive_cylinder_add(vertices=36, radius=0.66, depth=1.82,
                                        location=(0.0, 0.0, 0.15), rotation=(0, math.radians(90), 0))
    titanium = bpy.context.active_object
    smooth_obj(titanium)
    titanium.data.materials.append(mat_titanium)
    titanium.parent = root

    bpy.ops.mesh.primitive_torus_add(major_segments=32, minor_segments=12, major_radius=0.67, minor_radius=0.035,
                                     location=(-0.86, 0.0, 0.15), rotation=(0, math.radians(90), 0))
    ti_collar = bpy.context.active_object
    smooth_obj(ti_collar)
    ti_collar.data.materials.append(mat_dark)
    ti_collar.parent = titanium

    # 5. Outer Bright Safety-Orange Crash Shell + End Flange + Reflective Bands
    bpy.ops.mesh.primitive_cylinder_add(vertices=36, radius=0.75, depth=1.92,
                                        location=(0.0, 0.0, 0.15), rotation=(0, math.radians(90), 0))
    outer_shell = bpy.context.active_object
    smooth_obj(outer_shell)
    outer_shell.data.materials.append(mat_orange)
    outer_shell.parent = root

    for sx in (-0.56, 0.56):
        bpy.ops.mesh.primitive_cylinder_add(vertices=36, radius=0.766, depth=0.15,
                                            location=(sx, 0.0, 0.15), rotation=(0, math.radians(90), 0))
        band = bpy.context.active_object
        smooth_obj(band)
        band.data.materials.append(mat_stripe)
        band.parent = outer_shell

    # 6. Underwater Locator Beacon (ULB Pinger) mounted at front
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.185, depth=1.18,
                                        location=(0.0, -0.74, -0.22), rotation=(0, math.radians(90), 0))
    beacon = bpy.context.active_object
    smooth_obj(beacon)
    beacon.data.materials.append(mat_dark)
    beacon.parent = root

    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.195, depth=0.16,
                                        location=(0.45, -0.74, -0.22), rotation=(0, math.radians(90), 0))
    beacon_ring = bpy.context.active_object
    smooth_obj(beacon_ring)
    beacon_ring.data.materials.append(mat_stripe)
    beacon_ring.parent = beacon

    return {
        "root": root,
        "pcb": pcb,
        "silica": silica,
        "titanium": titanium,
        "outer_shell": outer_shell,
        "beacon": beacon,
    }


def add_studio_floor(rgba=(0.06, 0.07, 0.09, 1.0), z=-0.72):
    bpy.ops.mesh.primitive_plane_add(size=32.0, location=(0, 0, z))
    fl = bpy.context.active_object
    fl.data.materials.append(make_studio_mat("FloorMat", rgba, roughness=0.52))
    return fl


def animate_camera(start_loc, end_loc, target_obj, num_frames, lens=40.0):
    scene = bpy.context.scene
    bpy.ops.object.camera_add(location=start_loc)
    cam = bpy.context.active_object
    cam.data.lens = lens
    scene.camera = cam

    track = cam.constraints.new(type="TRACK_TO")
    track.target = target_obj
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"

    cam.location = start_loc
    cam.keyframe_insert(data_path="location", frame=1)
    cam.location = end_loc
    cam.keyframe_insert(data_path="location", frame=num_frames)
    return cam


def build_shot(shot_id, num_frames):
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = num_frames
    parts = build_black_box_assembly()

    if shot_id == 1:
        # SHOT 1 HOOK: Stylized 3D Aircraft Tail Structural Ribs around the Safety-Orange Black Box + sweeping 3D orbit
        setup_studio_world((0.032, 0.038, 0.055, 1.0))
        setup_three_point_lights(rim_color=(1.0, 0.45, 0.18), key_energy=560.0)
        add_studio_floor((0.055, 0.062, 0.082, 1.0))

        rib_mat = make_studio_mat("AirframeRib", (0.24, 0.27, 0.32, 1.0), roughness=0.35, metallic=0.72)
        for rx in (-1.35, 0.0, 1.35):
            bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=12,
                                             major_radius=1.85, minor_radius=0.055,
                                             location=(rx, 0.15, 0.35), rotation=(0, math.radians(90), 0))
            rib = bpy.context.active_object
            smooth_obj(rib)
            rib.data.materials.append(rib_mat)

        parts["root"].rotation_euler = (0, 0, math.radians(-26))
        parts["root"].keyframe_insert(data_path="rotation_euler", frame=1)
        parts["root"].rotation_euler = (0, 0, math.radians(34))
        parts["root"].keyframe_insert(data_path="rotation_euler", frame=num_frames)
        animate_camera((5.2, -5.8, 2.7), (2.75, -3.15, 1.25), parts["root"], num_frames, lens=38.0)

    elif shot_id == 2:
        # SHOT 2 EXPLODED 3D CROSS-SECTION: Nested shells telescope apart in 3D + glowing 1,100°C thermal rings
        setup_studio_world((0.065, 0.028, 0.022, 1.0))
        setup_three_point_lights(key_color=(1.0, 0.75, 0.48), rim_color=(1.0, 0.30, 0.08), key_energy=580.0)
        add_studio_floor((0.09, 0.05, 0.045, 1.0))

        heat_mat = make_studio_mat("HeatGlow", (1.0, 0.26, 0.04, 1.0), roughness=0.2,
                                   emission_rgba=(1.0, 0.30, 0.04, 1.0), emission_strength=4.2)
        for hx, mr in [(-0.35, 1.18), (0.35, 1.34)]:
            bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=12,
                                             major_radius=mr, minor_radius=0.045,
                                             location=(hx, 0, 0.15), rotation=(0, math.radians(90), 0))
            hring = bpy.context.active_object
            smooth_obj(hring)
            hring.data.materials.append(heat_mat)
            hring.scale = (0.86, 0.86, 0.86)
            hring.keyframe_insert(data_path="scale", frame=1)
            hring.scale = (1.16, 1.16, 1.16)
            hring.keyframe_insert(data_path="scale", frame=num_frames)

        f_open = max(12, int(num_frames * 0.60))
        for obj, dx in [(parts["outer_shell"], 2.45), (parts["titanium"], 1.50), (parts["silica"], 0.76)]:
            obj.location.x = 0.0
            obj.keyframe_insert(data_path="location", frame=5)
            obj.location.x = dx
            obj.keyframe_insert(data_path="location", frame=f_open)

        parts["root"].rotation_euler = (0, 0, math.radians(-8))
        parts["root"].keyframe_insert(data_path="rotation_euler", frame=1)
        parts["root"].rotation_euler = (0, 0, math.radians(16))
        parts["root"].keyframe_insert(data_path="rotation_euler", frame=num_frames)
        animate_camera((3.5, -4.7, 2.05), (2.15, -3.15, 1.22), parts["pcb"], num_frames, lens=40.0)

    elif shot_id == 3:
        # SHOT 3 3,400G BALLISTIC IMPACT: Heavy steel crusher slams down + shockwave ring + 16 flying 3D sparks
        setup_studio_world((0.032, 0.042, 0.062, 1.0))
        setup_three_point_lights(rim_color=(1.0, 0.62, 0.20), key_energy=540.0)
        add_studio_floor()

        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.96, depth=1.65, location=(0, 0, 3.7))
        ram = bpy.context.active_object
        smooth_obj(ram)
        ram.data.materials.append(make_studio_mat("HeavyRam", (0.20, 0.22, 0.26, 1.0), roughness=0.28, metallic=0.85))

        impact_f = max(14, int(num_frames * 0.42))
        ram.location.z = 3.7
        ram.keyframe_insert(data_path="location", frame=1)
        ram.location.z = 1.71
        ram.keyframe_insert(data_path="location", frame=impact_f)
        ram.location.z = 2.08
        ram.keyframe_insert(data_path="location", frame=min(num_frames, impact_f + 12))

        bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=12,
                                         major_radius=0.82, minor_radius=0.042, location=(0, 0, 0.88))
        shock = bpy.context.active_object
        smooth_obj(shock)
        spark_mat = make_studio_mat("ShockGlow", (1.0, 0.72, 0.20, 1.0),
                                    emission_rgba=(1.0, 0.68, 0.16, 1.0), emission_strength=3.8)
        shock.data.materials.append(spark_mat)
        shock.scale = (0.01, 0.01, 0.01)
        shock.keyframe_insert(data_path="scale", frame=max(1, impact_f - 1))
        shock.scale = (3.1, 3.1, 1.0)
        shock.keyframe_insert(data_path="scale", frame=min(num_frames, impact_f + 26))

        # 16 3D glowing kinetic sparks bursting radially on impact
        rng = random.Random(3400)
        for s_i in range(16):
            ang = (2.0 * math.pi * s_i) / 16.0 + rng.uniform(-0.12, 0.12)
            spd = rng.uniform(1.6, 2.9)
            bpy.ops.mesh.primitive_cube_add(size=0.075, location=(0.0, 0.0, 0.88))
            sp = bpy.context.active_object
            sp.data.materials.append(spark_mat)
            sp.scale = (0.01, 0.01, 0.01)
            sp.keyframe_insert(data_path="scale", frame=max(1, impact_f - 1))
            sp.location = (0.0, 0.0, 0.88)
            sp.keyframe_insert(data_path="location", frame=impact_f)
            sp.scale = (1.0, 1.0, 1.0)
            sp.keyframe_insert(data_path="scale", frame=impact_f + 1)
            end_sp_f = min(num_frames, impact_f + 24)
            sp.location = (math.cos(ang) * spd, math.sin(ang) * spd, rng.uniform(-0.55, 0.45))
            sp.keyframe_insert(data_path="location", frame=end_sp_f)
            sp.scale = (0.05, 0.05, 0.05)
            sp.keyframe_insert(data_path="scale", frame=end_sp_f)

        cam = animate_camera((4.25, -4.65, 1.85), (3.45, -3.75, 1.45), parts["root"], num_frames)
        cam.location.z += 0.18
        cam.keyframe_insert(data_path="location", frame=min(num_frames, impact_f + 1))
        cam.location.z -= 0.18
        cam.keyframe_insert(data_path="location", frame=min(num_frames, impact_f + 4))

    else:
        # SHOT 4: 6,000m DEEP OCEAN ABYSS + 28 FLOATING 3D SEA PARTICLES + 3 ULTRASONIC SONAR WAVES
        setup_studio_world((0.008, 0.032, 0.068, 1.0))
        setup_three_point_lights(key_color=(0.32, 0.78, 0.98), rim_color=(0.12, 0.95, 0.86), key_energy=500.0)

        bpy.ops.mesh.primitive_grid_add(x_subdivisions=24, y_subdivisions=24, size=26.0, location=(0, 0, -0.74))
        seafloor = bpy.context.active_object
        for v in seafloor.data.vertices:
            v.co.z += 0.15 * math.sin(v.co.x * 0.85) * math.cos(v.co.y * 0.85)
        smooth_obj(seafloor)
        seafloor.data.materials.append(make_studio_mat("AbyssSand", (0.04, 0.10, 0.15, 1.0), roughness=0.85))

        parts["root"].rotation_euler = (math.radians(9), math.radians(-7), math.radians(20))

        sonar_mat = make_studio_mat("SonarPulse", (0.18, 0.96, 0.88, 1.0),
                                    emission_rgba=(0.18, 0.96, 0.88, 1.0), emission_strength=3.8)

        # 28 drifting 3D deep-ocean suspended marine particles for unmistakable 3D underwater parallax
        rng = random.Random(6000)
        part_mat = make_studio_mat("MarineSnow", (0.45, 0.85, 0.95, 1.0),
                                   emission_rgba=(0.35, 0.85, 0.95, 1.0), emission_strength=1.1)
        for _ in range(28):
            px = rng.uniform(-3.2, 3.2)
            py = rng.uniform(-3.6, 2.2)
            pz = rng.uniform(-0.3, 2.6)
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rng.uniform(0.022, 0.048), location=(px, py, pz))
            mote = bpy.context.active_object
            mote.data.materials.append(part_mat)
            mote.keyframe_insert(data_path="location", frame=1)
            mote.location = (px + rng.uniform(-0.25, 0.25), py + rng.uniform(-0.25, 0.25), pz + rng.uniform(0.25, 0.65))
            mote.keyframe_insert(data_path="location", frame=num_frames)

        for p_idx in range(3):
            start_f = 4 + p_idx * max(16, int(num_frames / 3.2))
            end_f = min(num_frames, start_f + 38)
            bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=12,
                                             major_radius=0.55, minor_radius=0.032,
                                             location=(0.0, -0.74, -0.20))
            ring = bpy.context.active_object
            smooth_obj(ring)
            ring.data.materials.append(sonar_mat)
            ring.scale = (0.01, 0.01, 0.01)
            ring.keyframe_insert(data_path="scale", frame=max(1, start_f - 1))
            ring.scale = (0.35, 0.35, 0.35)
            ring.keyframe_insert(data_path="scale", frame=start_f)
            ring.scale = (4.4, 4.4, 4.4)
            ring.keyframe_insert(data_path="scale", frame=end_f)

        animate_camera((2.75, -3.35, 1.22), (4.65, -5.25, 2.95), parts["root"], num_frames)


def main():
    shot_id, num_frames, out_dir, mode = parse_args()
    os.makedirs(out_dir, exist_ok=True)
    clear_scene()

    scene = bpy.context.scene
    if mode == "thumb":
        configure_render(scene, 1280, 720, samples=16)
        build_shot(2, 60)
        scene.frame_set(45)
        scene.render.filepath = os.path.join(out_dir, "thumb_raw_3d.png")
        bpy.ops.render.render(write_still=True)
        print("BLENDER_3D_THUMB_DONE")
    else:
        configure_render(scene, 720, 1280, samples=4)
        build_shot(shot_id, num_frames)
        scene.render.filepath = os.path.join(out_dir, "frame_")
        bpy.ops.render.render(animation=True)
        print(f"BLENDER_3D_SHOT_{shot_id}_DONE ({num_frames} frames)")


if __name__ == "__main__":
    main()
