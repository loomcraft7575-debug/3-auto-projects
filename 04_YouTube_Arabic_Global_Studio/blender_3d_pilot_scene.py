"""
Real Headless Blender 3D Scene Builder & Animator (`blender_3d_pilot_scene.py`)
Driven via: xvfb-run -a blender -b -P blender_3d_pilot_scene.py -- <shot_id> <num_frames> <out_dir> <mode>
Modes:
  - anim  : renders 24fps 3D animated PNG sequence for <shot_id> (1..4)
  - thumb : renders a single 1280x720 high-impact 3D exploded cross-section hero frame

Aesthetic: Fern / Zack D. Films stylized 3D tactile clay & brushed metal studio
Story (100% Standalone Science/Engineering — Zero Ads):
  "How a Flight Black Box Survives a 1,100°C Crash & 6,000m Deep Ocean Pressure"
"""
import math
import os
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
            node.inputs[n].default_value = val
            return


def make_clay_mat(name, rgba, roughness=0.42, metallic=0.0, emission_rgba=None, emission_strength=0.0):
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
    set_input_safe(bsdf, ["Specular IOR Level", "Specular"], 0.25)

    if emission_rgba and emission_strength > 0:
        set_input_safe(bsdf, ["Emission Color", "Emission"], emission_rgba)
        set_input_safe(bsdf, ["Emission Strength"], emission_strength)

    # Subtle tactile clay micro-bump
    tex_coord = nodes.new(type="ShaderNodeTexCoord")
    noise = nodes.new(type="ShaderNodeTexNoise")
    set_input_safe(noise, ["Scale"], 38.0)
    set_input_safe(noise, ["Detail"], 3.0)
    bump = nodes.new(type="ShaderNodeBump")
    set_input_safe(bump, ["Strength"], 0.025)

    links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def smooth_obj(obj):
    if obj and obj.type == "MESH":
        for poly in obj.data.polygons:
            poly.use_smooth = True


def add_bevel(obj, width=0.03, segments=3):
    mod = obj.modifiers.new(name="Bevel", type="BEVEL")
    mod.width = width
    mod.segments = segments


def configure_render(scene, width, height):
    avail = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    if "BLENDER_EEVEE_NEXT" in avail:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    elif "BLENDER_EEVEE" in avail:
        scene.render.engine = "BLENDER_EEVEE"
    else:
        scene.render.engine = "BLENDER_WORKBENCH"

    if hasattr(scene, "eevee"):
        if hasattr(scene.eevee, "taa_render_samples"):
            scene.eevee.taa_render_samples = 16
        if hasattr(scene.eevee, "use_gtao"):
            scene.eevee.use_gtao = True
        if hasattr(scene.eevee, "use_bloom"):
            scene.eevee.use_bloom = True

    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.image_settings.file_format = "PNG"


def setup_studio_world(bg_rgba=(0.045, 0.052, 0.068, 1.0)):
    scene = bpy.context.scene
    world = scene.world or bpy.data.worlds.new("StudioWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = bg_rgba
        bg.inputs["Strength"].default_value = 1.0


def setup_three_point_lights(key_color=(1.0, 0.95, 0.88), rim_color=(0.55, 0.78, 1.0)):
    bpy.ops.object.light_add(type="AREA", location=(4.2, -4.5, 5.5))
    key = bpy.context.active_object
    key.data.energy = 450.0
    key.data.size = 3.5
    key.data.color = key_color
    key.rotation_euler = (math.radians(45), 0, math.radians(42))

    bpy.ops.object.light_add(type="AREA", location=(-4.8, -3.2, 3.2))
    fill = bpy.context.active_object
    fill.data.energy = 180.0
    fill.data.size = 4.5
    fill.data.color = (0.82, 0.9, 1.0)
    fill.rotation_euler = (math.radians(55), 0, math.radians(-48))

    bpy.ops.object.light_add(type="AREA", location=(0.0, 5.2, 4.4))
    rim = bpy.context.active_object
    rim.data.energy = 380.0
    rim.data.size = 3.2
    rim.data.color = rim_color
    rim.rotation_euler = (math.radians(-48), 0, 0)


def build_black_box_assembly():
    """Builds a detailed multi-layer 3D Flight Data Recorder (FDR) with separable internal layers."""
    mat_orange = make_clay_mat("SafetyOrange", (0.94, 0.24, 0.04, 1.0), roughness=0.35)
    mat_titanium = make_clay_mat("TitaniumShell", (0.62, 0.65, 0.70, 1.0), roughness=0.28, metallic=0.75)
    mat_silica = make_clay_mat("SilicaInsulation", (0.92, 0.88, 0.76, 1.0), roughness=0.65)
    mat_pcb = make_clay_mat("MemoryPCB", (0.06, 0.42, 0.24, 1.0), roughness=0.35)
    mat_chip = make_clay_mat("MemoryChip", (0.10, 0.11, 0.13, 1.0), roughness=0.3,
                             emission_rgba=(0.15, 0.85, 0.55, 1.0), emission_strength=0.45)
    mat_dark = make_clay_mat("DarkSteel", (0.13, 0.14, 0.16, 1.0), roughness=0.4, metallic=0.5)
    mat_stripe = make_clay_mat("ReflectiveStripe", (0.96, 0.88, 0.25, 1.0), roughness=0.25)

    root = bpy.data.objects.new("BlackBoxRoot", None)
    bpy.context.collection.objects.link(root)

    # 1. Base chassis deck
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, -0.58))
    base = bpy.context.active_object
    base.scale = (1.65, 0.95, 0.22)
    add_bevel(base, 0.04)
    base.data.materials.append(mat_orange)
    base.parent = root

    # Front handle & bolts
    for bx in (-1.45, 1.45):
        for by in (-0.75, 0.75):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.32, location=(bx, by, -0.52))
            bolt = bpy.context.active_object
            bolt.data.materials.append(mat_dark)
            smooth_obj(bolt)
            bolt.parent = root

    # 2. Inner Solid-State Memory Core (center X=0)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.15))
    pcb = bpy.context.active_object
    pcb.scale = (0.78, 0.42, 0.06)
    pcb.data.materials.append(mat_pcb)
    pcb.parent = root

    chips = []
    for cx in (-0.42, 0.0, 0.42):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, 0.0, 0.23))
        chip = bpy.context.active_object
        chip.scale = (0.18, 0.26, 0.045)
        add_bevel(chip, 0.01)
        chip.data.materials.append(mat_chip)
        chip.parent = pcb
        chips.append(chip)

    # 3. Middle Silica Thermal Barrier Sleeve (slides along +X when exploded)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.56, depth=1.72,
                                        location=(0.0, 0.0, 0.15), rotation=(0, math.radians(90), 0))
    silica = bpy.context.active_object
    smooth_obj(silica)
    silica.data.materials.append(mat_silica)
    silica.parent = root

    # 4. Titanium Inner Armor Cylinder (slides further when exploded)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.66, depth=1.82,
                                        location=(0.0, 0.0, 0.15), rotation=(0, math.radians(90), 0))
    titanium = bpy.context.active_object
    smooth_obj(titanium)
    titanium.data.materials.append(mat_titanium)
    titanium.parent = root

    # 5. Outer Bright Safety-Orange Crash Shell + End Caps + Reflective Bands
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.74, depth=1.92,
                                        location=(0.0, 0.0, 0.15), rotation=(0, math.radians(90), 0))
    outer_shell = bpy.context.active_object
    smooth_obj(outer_shell)
    outer_shell.data.materials.append(mat_orange)
    outer_shell.parent = root

    for sx in (-0.55, 0.55):
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.755, depth=0.14,
                                            location=(sx, 0.0, 0.15), rotation=(0, math.radians(90), 0))
        band = bpy.context.active_object
        smooth_obj(band)
        band.data.materials.append(mat_stripe)
        band.parent = outer_shell

    # 6. Underwater Locator Beacon (ULB Pinger) mounted at front
    bpy.ops.mesh.primitive_cylinder_add(vertices=36, radius=0.18, depth=1.15,
                                        location=(0.0, -0.72, -0.22), rotation=(0, math.radians(90), 0))
    beacon = bpy.context.active_object
    smooth_obj(beacon)
    beacon.data.materials.append(mat_dark)
    beacon.parent = root

    return {
        "root": root,
        "pcb": pcb,
        "silica": silica,
        "titanium": titanium,
        "outer_shell": outer_shell,
        "beacon": beacon,
    }


def add_studio_floor(rgba=(0.08, 0.09, 0.11, 1.0), z=-0.72):
    bpy.ops.mesh.primitive_plane_add(size=30.0, location=(0, 0, z))
    fl = bpy.context.active_object
    fl.data.materials.append(make_clay_mat("FloorMat", rgba, roughness=0.55))
    return fl


def animate_camera(start_loc, end_loc, target_obj, num_frames):
    scene = bpy.context.scene
    bpy.ops.object.camera_add(location=start_loc)
    cam = bpy.context.active_object
    cam.data.lens = 42.0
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
        # HOOK: Bright safety-orange 3D Black Box rotating dramatically as camera dollies in
        setup_studio_world((0.045, 0.05, 0.065, 1.0))
        setup_three_point_lights()
        add_studio_floor()
        parts["root"].rotation_euler = (0, 0, math.radians(-22))
        parts["root"].keyframe_insert(data_path="rotation_euler", frame=1)
        parts["root"].rotation_euler = (0, 0, math.radians(38))
        parts["root"].keyframe_insert(data_path="rotation_euler", frame=num_frames)
        animate_camera((4.8, -5.4, 2.5), (3.1, -3.5, 1.45), parts["root"], num_frames)

    elif shot_id == 2:
        # EXPLODED 3D CROSS-SECTION: Armor layers slide apart in 3D space revealing glowing memory PCB + heat shield
        setup_studio_world((0.07, 0.04, 0.035, 1.0))
        setup_three_point_lights(key_color=(1.0, 0.72, 0.45), rim_color=(1.0, 0.35, 0.12))
        add_studio_floor((0.11, 0.07, 0.06, 1.0))

        # Glowing 1,100°C thermal ring around outer shell
        bpy.ops.mesh.primitive_torus_add(major_radius=1.15, minor_radius=0.055,
                                         location=(-0.3, 0, 0.15), rotation=(0, math.radians(90), 0))
        heat_ring = bpy.context.active_object
        smooth_obj(heat_ring)
        heat_mat = make_clay_mat("HeatGlow", (1.0, 0.25, 0.05, 1.0), roughness=0.2,
                                 emission_rgba=(1.0, 0.28, 0.04, 1.0), emission_strength=3.5)
        heat_ring.data.materials.append(heat_mat)

        f_open = max(12, int(num_frames * 0.62))
        for obj, dx in [(parts["outer_shell"], 2.35), (parts["titanium"], 1.45), (parts["silica"], 0.72)]:
            obj.location.x = 0.0
            obj.keyframe_insert(data_path="location", frame=6)
            obj.location.x = dx
            obj.keyframe_insert(data_path="location", frame=f_open)

        heat_ring.scale = (0.85, 0.85, 0.85)
        heat_ring.keyframe_insert(data_path="scale", frame=1)
        heat_ring.scale = (1.18, 1.18, 1.18)
        heat_ring.keyframe_insert(data_path="scale", frame=num_frames)
        animate_camera((3.4, -4.6, 2.0), (2.2, -3.3, 1.25), parts["pcb"], num_frames)

    elif shot_id == 3:
        # 3,400G CRUSH & IMPACT TEST: Heavy steel ram slams down onto titanium cylinder + shockwave ring
        setup_studio_world((0.04, 0.05, 0.07, 1.0))
        setup_three_point_lights()
        add_studio_floor()

        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.95, depth=1.6, location=(0, 0, 3.6))
        ram = bpy.context.active_object
        smooth_obj(ram)
        ram.data.materials.append(make_clay_mat("HeavyRam", (0.22, 0.24, 0.28, 1.0), roughness=0.3, metallic=0.8))

        impact_f = max(14, int(num_frames * 0.42))
        ram.location.z = 3.6
        ram.keyframe_insert(data_path="location", frame=1)
        ram.location.z = 1.70
        ram.keyframe_insert(data_path="location", frame=impact_f)
        ram.location.z = 2.05
        ram.keyframe_insert(data_path="location", frame=min(num_frames, impact_f + 12))

        # Shockwave torus expanding outward right at impact_f
        bpy.ops.mesh.primitive_torus_add(major_radius=0.8, minor_radius=0.04, location=(0, 0, 0.88))
        shock = bpy.context.active_object
        smooth_obj(shock)
        shock.data.materials.append(make_clay_mat("ShockRing", (0.95, 0.75, 0.25, 1.0),
                                                  emission_rgba=(1.0, 0.72, 0.2, 1.0), emission_strength=2.8))
        shock.scale = (0.01, 0.01, 0.01)
        shock.keyframe_insert(data_path="scale", frame=impact_f - 1)
        shock.scale = (2.8, 2.8, 1.0)
        shock.keyframe_insert(data_path="scale", frame=min(num_frames, impact_f + 28))

        cam = animate_camera((4.2, -4.6, 1.8), (3.6, -3.9, 1.5), parts["root"], num_frames)
        # Micro camera impact shake at impact_f
        cam.location.z += 0.16
        cam.keyframe_insert(data_path="location", frame=impact_f + 1)
        cam.location.z -= 0.16
        cam.keyframe_insert(data_path="location", frame=impact_f + 4)

    else:
        # SHOT 4: 6,000m DEEP OCEAN ABYSS + 37.5 kHz ULTRASONIC SONAR RINGS PULSING OUTWARD
        setup_studio_world((0.012, 0.038, 0.075, 1.0))
        setup_three_point_lights(key_color=(0.38, 0.78, 0.96), rim_color=(0.15, 0.92, 0.85))

        # Sculpted uneven ocean-floor terrain mesh
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=24, y_subdivisions=24, size=24.0, location=(0, 0, -0.74))
        seafloor = bpy.context.active_object
        for v in seafloor.data.vertices:
            v.co.z += 0.14 * math.sin(v.co.x * 0.9) * math.cos(v.co.y * 0.9)
        smooth_obj(seafloor)
        seafloor.data.materials.append(make_clay_mat("AbyssSand", (0.05, 0.11, 0.16, 1.0), roughness=0.85))

        parts["root"].rotation_euler = (math.radians(8), math.radians(-6), math.radians(18))

        # 3 Pulsing 3D Ultrasonic Beacon Rings
        sonar_mat = make_clay_mat("SonarPulse", (0.2, 0.95, 0.88, 1.0),
                                  emission_rgba=(0.2, 0.95, 0.88, 1.0), emission_strength=3.2)
        for p_idx in range(3):
            start_f = 4 + p_idx * max(16, int(num_frames / 3.2))
            end_f = min(num_frames, start_f + 38)
            bpy.ops.mesh.primitive_torus_add(major_radius=0.55, minor_radius=0.03,
                                             location=(0.0, -0.72, -0.20))
            ring = bpy.context.active_object
            smooth_obj(ring)
            ring.data.materials.append(sonar_mat)
            ring.scale = (0.01, 0.01, 0.01)
            ring.keyframe_insert(data_path="scale", frame=max(1, start_f - 1))
            ring.scale = (0.35, 0.35, 0.35)
            ring.keyframe_insert(data_path="scale", frame=start_f)
            ring.scale = (4.2, 4.2, 4.2)
            ring.keyframe_insert(data_path="scale", frame=end_f)

        animate_camera((2.9, -3.5, 1.3), (4.6, -5.2, 2.9), parts["root"], num_frames)


def main():
    shot_id, num_frames, out_dir, mode = parse_args()
    os.makedirs(out_dir, exist_ok=True)
    clear_scene()

    scene = bpy.context.scene
    if mode == "thumb":
        configure_render(scene, 1280, 720)
        build_shot(2, 60)
        scene.frame_set(45)
        scene.render.filepath = os.path.join(out_dir, "thumb_raw_3d.png")
        bpy.ops.render.render(write_still=True)
        print("BLENDER_3D_THUMB_DONE")
    else:
        configure_render(scene, 720, 1280)
        build_shot(shot_id, num_frames)
        scene.render.filepath = os.path.join(out_dir, "frame_")
        bpy.ops.render.render(animation=True)
        print(f"BLENDER_3D_SHOT_{shot_id}_DONE ({num_frames} frames)")


if __name__ == "__main__":
    main()
