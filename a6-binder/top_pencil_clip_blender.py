"""
Option 2: Top-Edge Center Pencil Clip for the A6 Short-Edge Loose-Leaf Binder
Blender Python Script (compatible with Blender 3.x & 4.x)

Mounts cleanly onto the top edge of the 1.4 mm Back Board right in the 38 mm open gap
between the two inner rings (-19 mm and +19 mm) — ZERO reprinting of covers required!

Print orientation:
  - Printed FLAT on its side (XY plane = U-jaw + C-clip cross-section, Z = 26 mm width)
  - ZERO overhangs, ZERO supports, continuous layer-line spring strength!
  - Holds 7.0 ~ 9.0 mm wooden pencils & mechanical pencils snugly.
"""

import math
import os

PARAMS = {
    "board_thickness": 1.40,     # Matches A6_Back_Board thickness
    "jaw_gap": 1.32,             # Slight snug interference for firm, rattle-free grip on 1.4 mm board
    "jaw_depth": 7.0,            # Grip depth onto the top edge of the back board
    "jaw_wall": 1.6,             # U-jaw wall thickness
    "neck_ext": 3.4,             # Extension along +Y so pencil completely clears the 4 rings!
    "clip_width": 26.0,          # Length along X (fits cleanly inside 35.6 mm gap between inner rings)
    "pencil_id": 7.6,            # Nominal inner diameter (grips 7.2 mm wood pencil -> flexes to 9.0 mm mech pencil)
    "clip_wall": 1.6,            # C-clip elastic spring wall thickness
    "open_half_deg": 48.0,       # Opening half-angle at top (mouth ~5.6 mm -> easy snap-in)
}


def build_top_pencil_clip_profile(p):
    """
    Build a single continuous CCW 2D profile (in XY mm) of the Top-Edge Pencil Clip:
      - Bottom: U-jaw gripping the 1.4 mm Back Board (board lies along -Y from y=0 down to y=-jaw_depth)
      - Top:    C-shaped elastic pencil cradle centered above the U-jaw, opening upward (+Y)
    """
    gap = p["jaw_gap"]
    jd = p["jaw_depth"]
    jw = p["jaw_wall"]
    r_in = p["pencil_id"] * 0.5          # 3.80 mm
    cw = p["clip_wall"]                  # 1.60 mm
    r_out = r_in + cw                    # 5.40 mm

    # Center of pencil cradle sits above U-jaw + neck_ext so the pencil cleanly clears the 4 rings!
    cy = jw + p["neck_ext"] + r_out - 0.6
    open_rad = math.radians(p["open_half_deg"])

    # Angles measured from +X: top opening is centered at 90° (+Y), from (90 - open_deg) to (90 + open_deg)
    a_right_open = math.pi * 0.5 - open_rad   # e.g. 42°
    a_left_open = math.pi * 0.5 + open_rad    # e.g. 138°

    # Junction where outer C-clip circle meets the left/right vertical faces of the U-jaw
    x_jaw_out = gap * 0.5 + jw           # 0.66 + 1.6 = 2.26 mm
    x_jaw_in = gap * 0.5                 # 0.66 mm

    # Angle on outer circle where x = +x_jaw_out (lower-right quadrant, below cy)
    a_junc_r = -math.acos(min(0.95, x_jaw_out / r_out))
    a_junc_l = -math.pi - a_junc_r       # symmetric in lower-left quadrant

    def pt_c(r, ang):
        return (r * math.cos(ang), cy + r * math.sin(ang))

    pts = []

    # 1. Right U-jaw outer wall going down to flared mouth tip
    pts.append((x_jaw_out, -jd + 0.6))
    pts.append((x_jaw_out - 0.4, -jd))
    # Flared lead-in entry on right inner jaw
    pts.append((x_jaw_in + 0.55, -jd))
    pts.append((x_jaw_in, -jd + 1.4))
    # Subtle retention nub at y = -jd + 2.5
    pts.append((x_jaw_in - 0.08, -jd + 2.5))
    pts.append((x_jaw_in, -jd + 3.6))
    # Right inner jaw up to bridge floor (y = 0)
    pts.append((x_jaw_in, -0.3))
    pts.append((x_jaw_in - 0.3, 0.0))

    # 2. Bridge floor across to left inner jaw
    pts.append((-x_jaw_in + 0.3, 0.0))
    pts.append((-x_jaw_in, -0.3))
    # Left inner jaw down with subtle retention nub & flared lead-in
    pts.append((-x_jaw_in, -jd + 3.6))
    pts.append((-x_jaw_in + 0.08, -jd + 2.5))
    pts.append((-x_jaw_in, -jd + 1.4))
    pts.append((-x_jaw_in - 0.55, -jd))
    pts.append((-x_jaw_out + 0.4, -jd))
    pts.append((-x_jaw_out, -jd + 0.6))

    # 3. Left U-jaw outer wall up to C-clip junction, then outer C-clip arc CW?
    # Wait: trace CCW! We went from right outer wall down -> inside U -> left outer wall!
    # That means we are tracing CW around the U-jaw! Let's check:
    #   (x_out, -jd) -> (x_in, -jd) -> (x_in, 0) -> (-x_in, 0) -> (-x_in, -jd) -> (-x_out, -jd) -> (-x_out, y_junc)
    #   From (-x_out, y_junc), going UP around the LEFT side of the C-clip to a_left_open is CLOCKWISE!
    #   Let's keep going cleanly in that exact continuous loop, then orient CCW at the end!
    n_arc = 36
    # Left outer arc: from a_junc_l (e.g. -115° = 245°) down to a_left_open (138°) -> CW!
    a_junc_l_pos = a_junc_l + 2.0 * math.pi  # ~245°
    for i in range(n_arc + 1):
        ang = a_junc_l_pos + (a_left_open - a_junc_l_pos) * i / n_arc
        pts.append(pt_c(r_out, ang))

    # Left flared lead-in lip at top opening
    lx_o, ly_o = pt_c(r_out, a_left_open)
    lx_i, ly_i = pt_c(r_in, a_left_open)
    # Gentle outward flare wing (1.4 mm long, angled upward-outward for easy pencil push-in)
    pts.append((lx_o - 0.8, ly_o + 1.3))
    pts.append((lx_i - 0.5, ly_i + 1.5))

    # Inner C-clip arc: CCW from a_left_open (138°) around bottom (270°) to a_right_open (42° = 402°)
    a_right_open_ccw = a_right_open + 2.0 * math.pi
    n_in = 64
    for i in range(n_in + 1):
        ang = a_left_open + (a_right_open_ccw - a_left_open) * i / n_in
        pts.append(pt_c(r_in, ang))

    # Right flared lead-in lip at top opening
    rx_o, ry_o = pt_c(r_out, a_right_open)
    rx_i, ry_i = pt_c(r_in, a_right_open)
    pts.append((rx_i + 0.5, ry_i + 1.5))
    pts.append((rx_o + 0.8, ry_o + 1.3))

    # Right outer arc: CW from a_right_open (42°) down to a_junc_r (-65°)
    for i in range(n_arc + 1):
        ang = a_right_open + (a_junc_r - a_right_open) * i / n_arc
        pts.append(pt_c(r_out, ang))

    # Ensure CCW orientation
    area2 = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    if area2 < 0:
        pts.reverse()
    return pts


def build_in_blender():
    import bpy
    import bmesh
    from mathutils import Vector

    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 0.001
    scene.unit_settings.length_unit = 'MILLIMETERS'

    p = PARAMS
    pts = build_top_pencil_clip_profile(p)
    w = p["clip_width"]

    # Create flat-printed clip mesh (Z = 0 .. clip_width)
    curve_data = bpy.data.curves.new("Clip_Curve", type='CURVE')
    curve_data.dimensions = '2D'
    curve_data.fill_mode = 'BOTH'
    curve_data.extrude = w * 0.5
    spline = curve_data.splines.new('POLY')
    spline.points.add(len(pts) - 1)
    for idx, (x, y) in enumerate(pts):
        spline.points[idx].co = (x, y, 0.0, 1.0)
    spline.use_cyclic_u = True

    clip_obj = bpy.data.objects.new("A6_Top_Pencil_Clip", curve_data)
    scene.collection.objects.link(clip_obj)
    bpy.context.view_layer.objects.active = clip_obj
    bpy.ops.object.select_all(action='DESELECT')
    clip_obj.select_set(True)
    bpy.ops.object.convert(target='MESH')

    bm = bmesh.new()
    bm.from_mesh(clip_obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    non_m = sum(1 for e in bm.edges if not e.is_manifold)
    bm.to_mesh(clip_obj.data)
    bm.free()
    print(f"[Pencil Clip] non-manifold edges: {non_m}")

    # Place bottom strictly on Z = 0 for STL export
    clip_obj.location = (0.0, 0.0, w * 0.5)
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)

    # Export 1:1 mm STL
    script_dir = os.path.dirname(os.path.abspath(__file__))
    stl_dir = os.path.join(script_dir, "stl")
    os.makedirs(stl_dir, exist_ok=True)
    stl_path = os.path.join(stl_dir, "A6_Top_Pencil_Clip.stl")

    bpy.ops.object.select_all(action='DESELECT')
    clip_obj.select_set(True)
    bpy.context.view_layer.objects.active = clip_obj
    try:
        bpy.ops.wm.stl_export(filepath=stl_path, export_selected_objects=True, global_scale=1.0, ascii_format=False)
    except AttributeError:
        try:
            bpy.ops.preferences.addon_enable(module="io_mesh_stl")
        except Exception:
            pass
        bpy.ops.export_mesh.stl(filepath=stl_path, use_selection=True, global_scale=1.0, ascii=False)
    print(f"[Pencil Clip] Exported STL: {stl_path}")

    # =========================================================================
    # Build an assembled visual demo (Back Board top edge + 4 rings + Clip + Pencil!)
    # =========================================================================
    def assign_mat(obj, name, rgba, rough=0.38, metal=0.1):
        mat = bpy.data.materials.new(name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs["Base Color"].default_value = rgba
            bsdf.inputs["Roughness"].default_value = rough
            bsdf.inputs["Metallic"].default_value = metal
        obj.data.materials.append(mat)

    assign_mat(clip_obj, "Mat_Clip_Orange", (0.88, 0.29, 0.05, 1.0), rough=0.35, metal=0.05)

    # Orient clip onto a mock Back Board lying flat on Z=0 (board top edge at Y=0, Z=0..1.4)
    # Clip's original XY profile: board goes along -Y, thickness along X, width along Z (0..26).
    # Rotate so clip width runs along X (-13..+13), board thickness along Z (0..1.4), cradle extends +Y!
    clip_obj.location = (-w * 0.5, 0.0, 0.7)
    clip_obj.rotation_euler = (0.0, math.radians(90.0), 0.0)

    # Mock Back Board section (111 x 70 x 1.4 mm, top edge at Y = 0)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -35.0, 0.7))
    board = bpy.context.active_object
    board.scale = (111.0, 70.0, 1.4)
    assign_mat(board, "Mat_Board", (0.20, 0.21, 0.23, 1.0), rough=0.40, metal=0.12)

    # 4 mock rings at x = -38, -19, +19, +38 mm (ring outer top reaches y ≈ +4.55 mm)
    for hx in (-38.0, -19.0, 19.0, 38.0):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=5.75, minor_radius=1.0, location=(hx, -2.2, 0.7), rotation=(0.0, math.radians(90.0), 0.0)
        )
        t = bpy.context.active_object
        assign_mat(t, f"Mat_Ring_{hx}", (0.88, 0.29, 0.05, 1.0), rough=0.35, metal=0.05)

    # Mock wooden pencil snapped into the top cradle (length 115 mm, diameter 7.4 mm, hexagonal!)
    pencil_y = p["jaw_wall"] + p["neck_ext"] + (p["pencil_id"] * 0.5 + p["clip_wall"]) - 0.6
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=3.7, depth=115.0, location=(0.0, pencil_y, 0.7), rotation=(0.0, math.radians(90.0), 0.0)
    )
    pencil = bpy.context.active_object
    assign_mat(pencil, "Mat_Pencil_Yellow", (0.92, 0.72, 0.14, 1.0), rough=0.32, metal=0.0)

    # Studio floor, camera & lights
    bpy.ops.mesh.primitive_plane_add(size=800.0, location=(0.0, -10.0, -6.5))
    floor = bpy.context.active_object
    assign_mat(floor, "Mat_Floor", (0.06, 0.065, 0.075, 1.0), rough=0.7, metal=0.0)

    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = 55.0
    cam_obj = bpy.data.objects.new("Cam", cam_data)
    scene.collection.objects.link(cam_obj)
    cam_obj.location = (55.0, -85.0, 75.0)
    cam_obj.rotation_euler = (Vector((0.0, -5.0, 1.0)) - cam_obj.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam_obj

    def add_light(name, loc, rot, energy, size):
        ld = bpy.data.lights.new(name, type='AREA')
        ld.energy = energy
        ld.size = size
        lo = bpy.data.objects.new(name, ld)
        scene.collection.objects.link(lo)
        lo.location = loc
        lo.rotation_euler = tuple(math.radians(a) for a in rot)

    add_light("Key", (-90.0, -60.0, 110.0), (40.0, -30.0, -20.0), 65000.0, 100.0)
    add_light("Fill", (100.0, 40.0, 90.0), (-25.0, 35.0, 20.0), 35000.0, 120.0)

    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 28
    scene.cycles.use_denoising = False
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 720
    scene.render.image_settings.file_format = 'PNG'
    render_path = os.path.join(script_dir, "pencil_clip_preview.png")
    scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)
    print(f"[Pencil Clip] Rendered preview: {render_path}")


if __name__ == "__main__":
    build_in_blender()
