"""
Option 1: Side-Edge Flush Pencil Clip for the A6 Short-Edge Loose-Leaf Binder
Blender Python Script (compatible with Blender 3.x & 4.x)

Clips directly onto the right long edge (151 mm) of the 1.4 mm Back Board —
ZERO neck protrusion, ZERO ring interference, fits full-length 140~150 mm pencils flush!

Print orientation:
  - Printed FLAT on its side (XY plane = U-jaw + C-clip profile, Z = 24 mm width)
  - ZERO overhangs, ZERO supports, continuous layer-line spring strength!
  - Holds 7.0 ~ 9.0 mm wooden pencils & mechanical pencils snugly (~1.9 g).
"""

import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from top_pencil_clip_blender import build_top_pencil_clip_profile  # noqa: E402

PARAMS = {
    "board_thickness": 1.40,     # Matches A6_Back_Board thickness
    "jaw_gap": 1.32,             # Snug interference grip on 1.4 mm board
    "jaw_depth": 7.0,            # Grip depth onto the right side edge
    "jaw_wall": 1.5,             # Slim U-jaw wall thickness
    "neck_ext": 0.0,             # Flush against side edge (no rings to clear!)
    "clip_width": 24.0,          # Compact length along Y (151 mm long edge)
    "pencil_id": 7.6,            # Grips 7.2 mm wood pencil -> flexes to 9.0 mm mech pencil
    "clip_wall": 1.6,            # C-clip elastic spring wall thickness
    "open_half_deg": 48.0,       # Easy one-hand snap-in mouth
}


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

    curve_data = bpy.data.curves.new("SideClip_Curve", type='CURVE')
    curve_data.dimensions = '2D'
    curve_data.fill_mode = 'BOTH'
    curve_data.extrude = w * 0.5
    spline = curve_data.splines.new('POLY')
    spline.points.add(len(pts) - 1)
    for idx, (x, y) in enumerate(pts):
        spline.points[idx].co = (x, y, 0.0, 1.0)
    spline.use_cyclic_u = True

    clip_obj = bpy.data.objects.new("A6_Side_Pencil_Clip", curve_data)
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
    print(f"[Side Pencil Clip] non-manifold edges: {non_m}")

    # Place strictly on Z = 0 for STL export
    clip_obj.location = (0.0, 0.0, w * 0.5)
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)

    stl_dir = os.path.join(SCRIPT_DIR, "stl")
    os.makedirs(stl_dir, exist_ok=True)
    stl_path = os.path.join(stl_dir, "A6_Side_Pencil_Clip.stl")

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
    print(f"[Side Pencil Clip] Exported STL: {stl_path}")

    # =========================================================================
    # Visual assembly preview: Back Board (111 x 151 x 1.4) + Side Clip + Full-Length Pencil!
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

    # Orient clip onto the RIGHT edge (x = +55.5) of the Back Board lying flat on Z = 0..1.4
    # Exact basis: local X (thickness) -> world Z, local Y (cradle) -> world +X, local Z (width 0..24) -> world +Y
    from mathutils import Matrix
    clip_obj.matrix_world = Matrix((
        (0.0, 1.0, 0.0, 55.5),
        (0.0, 0.0, 1.0, 63.0),
        (1.0, 0.0, 0.0, 0.7),
        (0.0, 0.0, 0.0, 1.0),
    ))

    # Mock Back Board (111 x 151 x 1.4 mm, centered X=0, Y=0..151)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 75.5, 0.7))
    board = bpy.context.active_object
    board.scale = (111.0, 151.0, 1.4)
    assign_mat(board, "Mat_Board", (0.20, 0.21, 0.23, 1.0), rough=0.40, metal=0.12)

    # 4 mock rings along top edge (Y = 151)
    for hx in (-38.0, -19.0, 19.0, 38.0):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=5.75, minor_radius=1.0, location=(hx, 148.8, 0.7), rotation=(0.0, math.radians(90.0), 0.0)
        )
        t = bpy.context.active_object
        assign_mat(t, f"Mat_Ring_{hx}", (0.88, 0.29, 0.05, 1.0), rough=0.35, metal=0.05)

    # Full-length hexagonal pencil (148 mm long, diameter 7.4 mm) clipped flush along right edge!
    pencil_x = 55.5 + p["jaw_wall"] + (p["pencil_id"] * 0.5 + p["clip_wall"]) - 0.6
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=3.7, depth=148.0, location=(pencil_x, 75.5, 0.7), rotation=(math.radians(90.0), 0.0, 0.0)
    )
    pencil = bpy.context.active_object
    assign_mat(pencil, "Mat_Pencil_Yellow", (0.92, 0.72, 0.14, 1.0), rough=0.32, metal=0.0)

    bpy.ops.mesh.primitive_plane_add(size=900.0, location=(0.0, 75.0, -5.0))
    floor = bpy.context.active_object
    assign_mat(floor, "Mat_Floor", (0.06, 0.065, 0.075, 1.0), rough=0.7, metal=0.0)

    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = 52.0
    cam_obj = bpy.data.objects.new("Cam", cam_data)
    scene.collection.objects.link(cam_obj)
    cam_obj.location = (135.0, -45.0, 140.0)
    cam_obj.rotation_euler = (Vector((15.0, 78.0, 1.0)) - cam_obj.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam_obj

    def add_light(name, loc, rot, energy, size):
        ld = bpy.data.lights.new(name, type='AREA')
        ld.energy = energy
        ld.size = size
        lo = bpy.data.objects.new(name, ld)
        scene.collection.objects.link(lo)
        lo.location = loc
        lo.rotation_euler = tuple(math.radians(a) for a in rot)

    add_light("Key", (-90.0, -40.0, 180.0), (40.0, -30.0, -20.0), 120000.0, 140.0)
    add_light("Fill", (170.0, 130.0, 140.0), (-25.0, 35.0, 20.0), 65000.0, 150.0)

    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 28
    scene.cycles.use_denoising = False
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 720
    scene.render.image_settings.file_format = 'PNG'
    render_path = os.path.join(SCRIPT_DIR, "side_pencil_clip_preview.png")
    scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)
    print(f"[Side Pencil Clip] Rendered preview: {render_path}")


if __name__ == "__main__":
    build_in_blender()
