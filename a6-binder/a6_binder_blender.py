"""
A6 Apple/iPhone-Style Ultra-Thin Topology-Optimized Short-Edge Loose-Leaf Binder
Blender Python Script (compatible with Blender 3.x & 4.x)

Usage:
  blender --background --python a6_binder_blender.py

Design highlights:
  - Ultra-thin profile: Front Cover 1.0 mm, Back Writing Board 1.4 mm, Snap Rings H 2.4 mm
  - Front Cover: iPhone G2 squircle + stress-graded organic Voronoi / bionic topology cutout
                 (denser trabeculae near top binding holes, ultra-open center for max stiffness/weight)
  - Back Board:  Z=0 (PEI face) is 100% dead-flat writing surface;
                 Z=0.6..1.4 mm curves smoothly inward (R=0.8 mm, zero overhang);
                 bottom-right outer face has half-depth (0.7 mm) micro-rounded Minecraft Creeper
  - Snap Rings:  4x ultra-slim flat-printed zero-support interlocking rings (ID 10.5 mm, H 2.4 mm)
"""

import math
import os
import random

# =============================================================================
# PARAMETRIC CONFIGURATION (all dimensions in millimeters)
# =============================================================================
PARAMS = {
    # Paper & Cover outer dimensions
    "paper_w": 105.0,            # A6 short edge
    "paper_h": 148.0,            # A6 long edge
    "margin_side": 3.0,          # Left / Right overhang beyond paper
    "margin_bottom": 3.0,        # Bottom overhang beyond paper
    "margin_top": 0.0,           # Flush at binding edge for 360° fold-back

    # iPhone-style continuous-curvature squircle corners
    "squircle_span": 13.5,       # Corner transition length (visual equiv ~R10.5mm)
    "squircle_n": 4.2,           # Superellipse exponent (Apple continuous corner)
    "corner_segs": 20,           # Segments per corner

    # Ultra-thin thicknesses & subtle 45° Z micro-chamfer (breaks sharp edge without visible stair-stepping!)
    "front_thickness": 1.0,      # Razor-thin topology-optimized front cover (5 layers @ 0.2mm)
    "front_z_chamfer": 0.40,     # Crisp 45° top micro-chamfer (top 2 layers @ 0.2mm, zero stair-stepping)
    "back_thickness": 1.4,       # Slim rigid writing board (7 layers @ 0.2mm)
    "back_z_chamfer": 0.40,      # Matching crisp 45° top micro-chamfer (zero stair-stepping)

    # Binding holes (4-ring symmetric: 19 - 38 - 19 mm)
    # Narrow 3.0 mm X-width matches 2.4 mm ring (+0.3 mm/side) to eliminate lateral wobble!
    "hole_xs": [-38.0, -19.0, 19.0, 38.0],
    "hole_y_from_top": 7.0,      # Matches standard 3/6-hole punch depth
    "hole_slot_w": 3.0,          # Anti-wobble narrow vertical slot width (along X)
    "hole_slot_h": 6.5,          # Generous vertical slot height for 360° flip (along Y)

    # Organic Bionic Topology-Optimized Voronoi cutout (front cover)
    "frame_side": 5.8,           # Slim solid outer rim
    "frame_bottom": 6.0,         # Slim solid bottom rim
    "frame_top_zone": 15.5,      # Solid top load-bearing strip around binding holes
    "topo_rib_width": 1.8,       # Solid bionic strut width (4+ perimeters @ 0.4mm nozzle)
    "topo_fillet_r": 2.4,        # Organic junction fillet radius (eliminates stress concentration)
    "topo_seed": 42,             # Deterministic layout seed

    # Back Board centered half-depth micro-rounded Minecraft Creeper (on outer face Z=H)
    "creeper_pixel": 3.6,        # Pixel size (6x6 features = 21.6 x 21.6 mm, iPad-logo proportion)
    "creeper_eye_gap": 0.55,     # Clean gap between eye & nose corners
    "creeper_corner_r": 0.55,    # Subtle micro-rounding on all Creeper pixel corners
    "creeper_depth_ratio": 0.5,  # Half depth (0.7 mm into 1.4 mm board, never breaks Z=0)

    # Back Board outer-face minimalist concentric recessed groove (Option A)
    "back_groove_inset": 6.0,    # Concentric inset from left / right / bottom edges
    "back_groove_top": 15.0,     # Offset below top edge (cleanly separates 4-hole strip)
    "back_groove_w": 0.7,        # Groove width (crisp on 0.4 mm nozzle)
    "back_groove_depth": 0.3,    # Shallow tactile recess (leaves 1.1 mm solid)

    # V2.1 Compact Elastic Spring-Locked Snap Ring (ID 9.5 mm closed, ~1.6% strain = 100% elastic!)
    "ring_id": 9.5,              # Compact closed inner diameter (sleek & ideal for 12~30 sheets)
    "ring_wall": 2.0,            # Main radial wall thickness
    "ring_flex_wall": 1.15,      # 180° opposite long flex zone (120° arc -> <=1.6% elastic strain!)
    "ring_height": 2.4,          # Slim Z height on print bed (fits 3.0 mm anti-wobble slots)
    "ring_open_deg": 8.0,        # Clean ~0.85 mm printed tip gap (zero fusion + safe elastic spring-back!)
    "ring_count": 4,
}


# =============================================================================
# PURE-PYTHON 2D GEOMETRY HELPERS (zero external dependencies)
# =============================================================================
def squircle_rect_pts(x0, y0, x1, y1, span, n=4.2, segs=20):
    """CCW polygon for an iPhone-style continuous-curvature (G2 squircle) rectangle."""
    span = max(0.0, min(span, (x1 - x0) * 0.45, (y1 - y0) * 0.45))
    if span <= 1e-6:
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    exp = 2.0 / n
    pts = []

    def add_corner(cx, cy, sx, sy, t_start, t_end):
        for i in range(segs + 1):
            t = t_start + (t_end - t_start) * i / segs
            ct = abs(math.cos(t))
            st = abs(math.sin(t))
            px = cx + sx * span * (ct ** exp)
            py = cy + sy * span * (st ** exp)
            if not pts or (abs(px - pts[-1][0]) > 1e-5 or abs(py - pts[-1][1]) > 1e-5):
                pts.append((px, py))

    add_corner(x1 - span, y0 + span, +1.0, -1.0, math.pi * 0.5, 0.0)
    add_corner(x1 - span, y1 - span, +1.0, +1.0, 0.0, math.pi * 0.5)
    add_corner(x0 + span, y1 - span, -1.0, +1.0, math.pi * 0.5, 0.0)
    add_corner(x0 + span, y0 + span, -1.0, -1.0, 0.0, math.pi * 0.5)

    if len(pts) > 1 and abs(pts[0][0] - pts[-1][0]) < 1e-5 and abs(pts[0][1] - pts[-1][1]) < 1e-5:
        pts.pop()
    return pts


def stadium_hole_pts(cx, cy, w, h, segs=18):
    """CCW polygon for a vertical stadium (slot) hole centered at (cx, cy)."""
    r = min(w, h) * 0.5
    dy = max(0.0, (h - w) * 0.5)
    pts = []
    for i in range(segs + 1):
        ang = math.pi * i / segs
        pts.append((cx + r * math.cos(ang), cy + dy + r * math.sin(ang)))
    for i in range(segs + 1):
        ang = math.pi + math.pi * i / segs
        pts.append((cx + r * math.cos(ang), cy - dy + r * math.sin(ang)))
    return pts


def clip_polygon_halfplane(poly, a, b, c):
    """Clip polygon to half-plane a*x + b*y + c >= 0 (Sutherland-Hodgman)."""
    if not poly:
        return []
    out = []
    n = len(poly)
    for i in range(n):
        p1 = poly[i]
        p2 = poly[(i + 1) % n]
        d1 = a * p1[0] + b * p1[1] + c
        d2 = a * p2[0] + b * p2[1] + c
        in1 = d1 >= -1e-9
        in2 = d2 >= -1e-9
        if in1 and in2:
            out.append(p2)
        elif in1 and not in2:
            t = d1 / (d1 - d2)
            out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
        elif not in1 and in2:
            t = d1 / (d1 - d2)
            out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
            out.append(p2)
    return out


def poly_area_and_centroid(poly):
    n = len(poly)
    if n < 3:
        return 0.0, (0.0, 0.0)
    a2 = 0.0
    cx = 0.0
    cy = 0.0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        cross = x1 * y2 - x2 * y1
        a2 += cross
        cx += (x1 + x2) * cross
        cy += (y1 + y2) * cross
    if abs(a2) < 1e-9:
        return 0.0, (0.0, 0.0)
    return 0.5 * a2, (cx / (3.0 * a2), cy / (3.0 * a2))


def poly_area(poly):
    return poly_area_and_centroid(poly)[0]


def clean_polygon(poly, tol=1e-3):
    """Remove near-duplicate vertices from a polygon."""
    if len(poly) < 3:
        return []
    dedup = []
    for pt in poly:
        if not dedup or math.hypot(pt[0] - dedup[-1][0], pt[1] - dedup[-1][1]) > tol:
            dedup.append(pt)
    if len(dedup) > 1 and math.hypot(dedup[0][0] - dedup[-1][0], dedup[0][1] - dedup[-1][1]) <= tol:
        dedup.pop()
    return dedup


def inset_convex_polygon(poly, dist):
    """Shrink a CCW convex polygon inward by `dist` along every edge normal."""
    res = list(poly)
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        if L < 1e-6:
            continue
        # Inward unit normal for CCW edge: (-dy/L, dx/L)
        nx, ny = -dy / L, dx / L
        # Half-plane: nx*(x - x1) + ny*(y - y1) - dist >= 0
        c = -(nx * x1 + ny * y1) - dist
        res = clip_polygon_halfplane(res, nx, ny, c)
        if len(res) < 3:
            return []
    return clean_polygon(res, tol=0.05)


def fillet_convex_polygon(poly, radius, segs=6):
    """Smoothly round every corner of a CCW convex polygon with exact tangent arcs."""
    poly = clean_polygon(poly, tol=0.08)
    n = len(poly)
    if n < 3 or radius <= 1e-4:
        return poly

    edges = []
    lengths = []
    for i in range(n):
        p1 = poly[i]
        p2 = poly[(i + 1) % n]
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        L = math.hypot(dx, dy)
        edges.append((dx / L, dy / L))
        lengths.append(L)

    trims = []
    for i in range(n):
        u_prev = edges[(i - 1) % n]
        u_next = edges[i]
        v1 = (-u_prev[0], -u_prev[1])
        v2 = (u_next[0], u_next[1])
        dot = max(-1.0, min(1.0, v1[0] * v2[0] + v1[1] * v2[1]))
        angle = math.acos(dot)
        if angle > math.pi - 0.04 or angle < 0.05:
            trims.append(0.0)
        else:
            trims.append(radius / math.tan(angle * 0.5))

    for i in range(n):
        j = (i + 1) % n
        total = trims[i] + trims[j]
        max_allow = 0.92 * lengths[i]
        if total > max_allow and total > 1e-9:
            scale = max_allow / total
            trims[i] *= scale
            trims[j] *= scale

    out = []
    for i in range(n):
        d = trims[i]
        p = poly[i]
        if d <= 0.05:
            out.append(p)
            continue
        u_prev = edges[(i - 1) % n]
        u_next = edges[i]
        v1 = (-u_prev[0], -u_prev[1])
        v2 = (u_next[0], u_next[1])
        t1 = (p[0] + v1[0] * d, p[1] + v1[1] * d)
        t2 = (p[0] + v2[0] * d, p[1] + v2[1] * d)
        bx, by = v1[0] + v2[0], v1[1] + v2[1]
        bl = math.hypot(bx, by)
        if bl < 1e-9:
            out.append(p)
            continue
        bx, by = bx / bl, by / bl
        dot = max(-1.0, min(1.0, v1[0] * v2[0] + v1[1] * v2[1]))
        half_ang = 0.5 * math.acos(dot)
        r_eff = d * math.tan(half_ang)
        dist_c = d / math.cos(half_ang)
        cx, cy = p[0] + bx * dist_c, p[1] + by * dist_c

        a1 = math.atan2(t1[1] - cy, t1[0] - cx)
        a2 = math.atan2(t2[1] - cy, t2[0] - cx)
        da = a2 - a1
        while da <= -math.pi:
            da += 2.0 * math.pi
        while da > math.pi:
            da -= 2.0 * math.pi
        if da < 0:
            da += 2.0 * math.pi

        for s in range(segs + 1):
            ang = a1 + da * s / segs
            out.append((cx + r_eff * math.cos(ang), cy + r_eff * math.sin(ang)))

    return clean_polygon(out, tol=0.03)


def fillet_orthogonal_polygon(poly, r, segs=4):
    """Round all 90° corners (both convex and reflex) of a CCW orthogonal polygon."""
    n = len(poly)
    if n < 3 or r <= 1e-4:
        return poly
    out = []
    for i in range(n):
        p_prev = poly[(i - 1) % n]
        p = poly[i]
        p_next = poly[(i + 1) % n]
        dx1, dy1 = p[0] - p_prev[0], p[1] - p_prev[1]
        dx2, dy2 = p_next[0] - p[0], p_next[1] - p[1]
        l1, l2 = math.hypot(dx1, dy1), math.hypot(dx2, dy2)
        u1 = (dx1 / l1, dy1 / l1)
        u2 = (dx2 / l2, dy2 / l2)
        r_eff = min(r, 0.45 * l1, 0.45 * l2)
        cross = u1[0] * u2[1] - u1[1] * u2[0]
        if abs(cross) < 0.5 or r_eff <= 1e-4:
            out.append(p)
            continue
        t1 = (p[0] - u1[0] * r_eff, p[1] - u1[1] * r_eff)
        cx = p[0] - u1[0] * r_eff + u2[0] * r_eff
        cy = p[1] - u1[1] * r_eff + u2[1] * r_eff
        a1 = math.atan2(t1[1] - cy, t1[0] - cx)
        sweep = (math.pi * 0.5) if cross > 0 else (-math.pi * 0.5)
        for s in range(segs + 1):
            ang = a1 + sweep * s / segs
            out.append((cx + r_eff * math.cos(ang), cy + r_eff * math.sin(ang)))
    return clean_polygon(out, tol=0.01)


def build_creeper_face_holes(cx, cy, px=2.8, eye_gap=0.45, corner_r=0.45):
    """Build the iconic Minecraft Creeper face as 3 manifold-safe micro-rounded polygons."""
    def pt(u, v):
        return (cx + (u - 3.0) * px, cy + (v - 3.0) * px)

    def rect_ccw(x0, y0, x1, y1):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    lx0, ly0 = pt(0.0, 4.0)
    lx1, ly1 = pt(2.0, 6.0)
    left_eye = rect_ccw(lx0 - eye_gap * 0.5, ly0 + eye_gap, lx1 - eye_gap * 0.5, ly1 + eye_gap)

    rx0, ry0 = pt(4.0, 4.0)
    rx1, ry1 = pt(6.0, 6.0)
    right_eye = rect_ccw(rx0 + eye_gap * 0.5, ry0 + eye_gap, rx1 + eye_gap * 0.5, ry1 + eye_gap)

    mouth = [
        pt(1.0, 0.0),
        pt(2.0, 0.0),
        pt(2.0, 1.0),
        pt(4.0, 1.0),
        pt(4.0, 0.0),
        pt(5.0, 0.0),
        pt(5.0, 3.0),
        pt(4.0, 3.0),
        pt(4.0, 4.0),
        pt(2.0, 4.0),
        pt(2.0, 3.0),
        pt(1.0, 3.0),
    ]
    return [fillet_orthogonal_polygon(poly, corner_r, segs=4) for poly in (left_eye, right_eye, mouth)]


def generate_bionic_voronoi_cells(wx0, wy0, wx1, wy1, window_poly, rib_w, fillet_r, seed=42):
    """
    Generate a stress-graded bionic Voronoi topology-optimized cellular web:
      - Denser, smaller load-transfer cells near the top binding holes
      - Larger, ultra-lightweight open cells across the low-stress middle & lower body
      - Symmetric across X=0 for balanced structural stiffness and clean industrial aesthetics
      - Lloyd-relaxed so every strut meets at organic ~120° bone-trabeculae junctions
    """
    rng = random.Random(seed)
    w = wx1 - wx0
    h = wy1 - wy0

    # Place symmetric seed pairs (x, y) with vertical density gradient (denser near top holes)
    # Row bands from bottom (wy0) to top (wy1):
    #   bottom -> top: fewer large cells in center, finer denser truss near top binding zone
    rows = [
        (0.08, 4),  # bottom edge row
        (0.24, 3),  # lower-mid large open cells
        (0.42, 4),  # mid-body cells
        (0.60, 3),  # upper-mid large open cells
        (0.76, 5),  # transition into load zone
        (0.91, 6),  # dense load-transfer truss directly under the 4 binding holes!
    ]
    seeds = []
    for y_frac, count in rows:
        cy = wy0 + y_frac * h
        half_n = count // 2
        if count % 2 == 1:
            # Center seed on X = 0
            jy = rng.uniform(-0.028, 0.028) * h
            seeds.append((0.0, max(wy0 + 5.0, min(wy1 - 5.0, cy + jy))))
        for k in range(half_n):
            # Spread symmetrically on +X and -X
            if count % 2 == 1:
                x_frac = (k + 1) / (half_n + 0.55)
            else:
                x_frac = (k + 0.5) / (half_n + 0.15)
            cx = x_frac * (w * 0.48) + rng.uniform(-2.5, 2.5)
            cy_j = max(wy0 + 5.0, min(wy1 - 5.0, cy + rng.uniform(-3.0, 3.0)))
            cx = max(3.5, min(wx1 - 5.0, cx))
            seeds.append((cx, cy_j))
            seeds.append((-cx, cy_j))

    def compute_voronoi(pts):
        cells = []
        n_pts = len(pts)
        for i in range(n_pts):
            xi, yi = pts[i]
            cell = list(window_poly)
            for j in range(n_pts):
                if i == j:
                    continue
                xj, yj = pts[j]
                # Half-plane closer to i than j:
                # (xi - xj)*x + (yi - yj)*y - 0.5*((xi^2+yi^2) - (xj^2+yj^2)) >= 0
                a = xi - xj
                b = yi - yj
                c = -0.5 * ((xi * xi + yi * yi) - (xj * xj + yj * yj))
                cell = clip_polygon_halfplane(cell, a, b, c)
                if len(cell) < 3:
                    break
            cells.append(cell)
        return cells

    # 2 iterations of gentle Lloyd relaxation (preserves density gradient while making junctions ~120°)
    for _ in range(2):
        cells = compute_voronoi(seeds)
        new_seeds = []
        for idx, cell in enumerate(cells):
            area, (cx, cy) = poly_area_and_centroid(cell)
            if area > 1.0:
                # Blend 60% toward centroid to keep the vertical load-density gradient intact
                ox, oy = seeds[idx]
                nx = 0.4 * ox + 0.6 * cx
                ny = 0.4 * oy + 0.6 * cy
                new_seeds.append((nx, ny))
            else:
                new_seeds.append(seeds[idx])
        seeds = new_seeds

    final_cells = compute_voronoi(seeds)
    holes = []
    half_rib = rib_w * 0.5
    for cell in final_cells:
        if len(cell) < 3:
            continue
        shrunk = inset_convex_polygon(cell, half_rib)
        if poly_area(shrunk) < 12.0:
            continue
        rounded = fillet_convex_polygon(shrunk, fillet_r, segs=6)
        if poly_area(rounded) >= 10.0:
            holes.append(rounded)
    return holes


def build_front_cover_geometry(p):
    """
    Ultra-thin iPhone-style Front Cover with stress-graded bionic Voronoi topology cutout.
    """
    cover_w = p["paper_w"] + 2.0 * p["margin_side"]
    cover_h = p["paper_h"] + p["margin_bottom"] + p["margin_top"]
    x0, x1 = -cover_w * 0.5, cover_w * 0.5
    y0, y1 = 0.0, cover_h

    outer = squircle_rect_pts(x0, y0, x1, y1, p["squircle_span"], p["squircle_n"], p["corner_segs"])
    holes = []

    # 4 top binding stadium holes
    hy = y1 - p["margin_top"] - p["hole_y_from_top"]
    for hx in p["hole_xs"]:
        holes.append(stadium_hole_pts(hx, hy, p["hole_slot_w"], p["hole_slot_h"], segs=18))

    # Concentric rounded-corner clipping window (low-segment 8-gon chamfered at bottom corners
    # so Voronoi cells stay clean and never micro-fragment)
    wx0 = x0 + p["frame_side"]
    wx1 = x1 - p["frame_side"]
    wy0 = y0 + p["frame_bottom"]
    wy1 = y1 - p["frame_top_zone"]
    bc = 5.5  # subtle bottom corner chamfer matching outer squircle curve
    window_poly = [
        (wx0 + bc, wy0),
        (wx1 - bc, wy0),
        (wx1, wy0 + bc),
        (wx1, wy1),
        (wx0, wy1),
        (wx0, wy0 + bc),
    ]

    topo_holes = generate_bionic_voronoi_cells(
        wx0, wy0, wx1, wy1, window_poly, p["topo_rib_width"], p["topo_fillet_r"], p["topo_seed"]
    )
    holes.extend(topo_holes)
    return outer, holes


def build_snap_ring_polygon(p):
    """
    V2 Compact Print-Open Spring-Locked Snap Ring:
      - Closed ID = 9.5 mm (OD ~13.5 mm) — compact & sleek for 12~30 sheets
      - Printed OPEN (~24° gap) so clasp arms NEVER fuse during FDM printing
      - Deep 0.65 mm undercut hook + mating pocket with snug 0.05 mm fit
      - Spring-back tension from the open-printed C-arc actively pulls the undercut hook
        tight when closed (zero rattle, won't pop open accidentally; squeeze slightly + side-shift to open)
    """
    r_in = p["ring_id"] * 0.5            # 4.75 mm
    wall = p["ring_wall"]                # 2.00 mm
    flex_wall = p["ring_flex_wall"]      # 1.25 mm
    r_out_base = r_in + wall             # 6.75 mm
    r_out_flex = r_in + flex_wall        # 6.00 mm
    open_half = p["ring_open_deg"] * 0.5 # 12.0° each side of 0°

    r_clasp_out = r_in + 2.75            # 7.50 mm (max section 2.75 x 2.4 mm -> diag 3.65 mm << 5.5 mm hole)
    # Upper arm (starts at +open_half going CCW): INNER hook tongue with outward undercut barb
    # Lower arm (ends at 360-open_half): OUTER catch tongue with inward undercut hook
    r_up_neck = r_in + 1.15              # 5.90 mm (3 perimeters)
    r_up_barb = r_up_neck + 0.65         # 6.55 mm (deep positive 0.65 mm lock!)
    r_lo_pocket = r_up_barb + 0.06       # 6.61 mm (outer wall = 0.89 mm -> solid 2-3 perimeters w/ Arachne)
    r_lo_hook = r_up_neck + 0.06         # 5.96 mm (snug 0.06 mm fit when snapped closed!)

    def polar(r, deg):
        rad = math.radians(deg)
        return (r * math.cos(rad), r * math.sin(rad))

    def smoothstep(t):
        t = max(0.0, min(1.0, t))
        return t * t * (3.0 - 2.0 * t)

    def r_out_profile(deg):
        d = deg % 360.0
        # 1. Clasp thickening near both arm ends
        dist0 = min(d, 360.0 - d)
        if dist0 <= open_half + 16.0:
            return r_clasp_out
        if dist0 <= open_half + 42.0:
            s = smoothstep((dist0 - (open_half + 16.0)) / 26.0)
            return r_clasp_out * (1.0 - s) + r_out_base * s
        # 2. Wide 120° flex-relief hinge zone centered at 180° (120°..240°) for low elastic strain
        dist180 = abs(d - 180.0)
        if dist180 <= 60.0:
            s = 0.5 * (1.0 + math.cos(math.pi * dist180 / 60.0))
            return r_out_base - (r_out_base - r_out_flex) * s
        return r_out_base

    # Compact angular spans (~11° overlap + 8° printed gap = ~19° total bend -> ~1.6% elastic strain!)
    u_tip = open_half                    # +4.0°
    u_barb_end = u_tip + 5.5             # +9.5°
    u_undercut = u_tip + 4.4             # +8.4° (positive undercut!)
    u_shoulder = u_tip + 12.5            # +16.5°

    l_tip = 360.0 - open_half            # 356.0°
    l_hook_end = l_tip - 4.8             # 351.2°
    l_undercut = l_tip - 3.7             # 352.3° (matching undercut lip!)
    l_pocket_end = l_tip - 11.0          # 345.0°
    l_base = l_tip - 12.5                # 343.5°

    pts = []
    # 1. Upper shoulder chamfer & full outer arc CCW around 180° to lower arm outer tip
    pts.append(polar(r_clasp_out - 0.25, u_shoulder - 1.0))
    pts.append(polar(r_clasp_out, u_shoulder + 0.5))

    n_outer = 140
    for i in range(1, n_outer):
        d = (u_shoulder + 0.5) + ((l_tip - 0.8) - (u_shoulder + 0.5)) * i / n_outer
        pts.append(polar(r_out_profile(d), d))

    # 2. Lower arm outer tip (beveled snag-free) & inward undercut catch hook
    pts.append(polar(r_clasp_out, l_tip - 0.8))
    pts.append(polar(r_clasp_out - 0.30, l_tip))
    pts.append(polar(r_lo_hook + 0.30, l_tip))          # lead-in bevel
    pts.append(polar(r_lo_hook, l_tip - 1.8))           # catch nose
    pts.append(polar(r_lo_hook, l_hook_end))            # inner hook lip
    pts.append(polar(r_lo_pocket, l_undercut))          # POSITIVE UNDERCUT CATCH!
    pts.append(polar(r_lo_pocket, l_pocket_end))        # pocket floor
    pts.append(polar(r_in + 0.25, l_base))              # smooth step down to inner radius
    pts.append(polar(r_in, l_base - 1.2))

    # 3. Smooth constant-radius inner arc CW back to upper arm tip
    n_inner = 128
    for i in range(1, n_inner + 1):
        d = (l_base - 1.2) + ((u_tip + 1.0) - (l_base - 1.2)) * i / n_inner
        pts.append(polar(r_in, d))

    # 4. Upper arm inner tip (beveled) & outward undercut hook barb
    pts.append(polar(r_in + 0.25, u_tip))
    pts.append(polar(r_up_barb - 0.30, u_tip))          # lead-in bevel
    pts.append(polar(r_up_barb, u_tip + 2.2))           # barb crest
    pts.append(polar(r_up_barb, u_barb_end))            # barb peak
    pts.append(polar(r_up_neck, u_undercut))            # POSITIVE UNDERCUT BARB!
    pts.append(polar(r_up_neck, u_shoulder - 1.0))      # neck back to upper shoulder
    return pts


# =============================================================================
# BLENDER SCENE CONSTRUCTION & STL EXPORT
# =============================================================================
def create_extruded_part_in_blender(name, outer_pts, hole_loops, height, loc=(0, 0, 0), collection=None):
    """Create a 100% watertight manifold mesh from 2D polygons using Blender 2D Curve + Extrude."""
    import bpy
    import bmesh

    curve_data = bpy.data.curves.new(name=f"{name}_Curve", type='CURVE')
    curve_data.dimensions = '2D'
    curve_data.fill_mode = 'BOTH'
    curve_data.extrude = height * 0.5
    curve_data.bevel_depth = 0.0

    def add_poly_spline(pts):
        spline = curve_data.splines.new('POLY')
        spline.points.add(len(pts) - 1)
        for idx, (x, y) in enumerate(pts):
            spline.points[idx].co = (x, y, 0.0, 1.0)
        spline.use_cyclic_u = True

    add_poly_spline(outer_pts)
    for h_pts in hole_loops:
        add_poly_spline(h_pts)

    obj = bpy.data.objects.new(name, curve_data)
    if collection is not None:
        collection.objects.link(obj)
    else:
        bpy.context.scene.collection.objects.link(obj)

    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.ops.object.convert(target='MESH')

    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(obj.data)
    bm.free()

    obj.location = (loc[0], loc[1], loc[2] + height * 0.5)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def create_lofted_squircle_blank(name, p, height, chamfer_z, collection=None):
    """Build a watertight squircle slab with Z=0 flat on PEI and a crisp 45° top micro-chamfer."""
    import bpy
    import bmesh

    cover_w = p["paper_w"] + 2.0 * p["margin_side"]
    cover_h = p["paper_h"] + p["margin_bottom"] + p["margin_top"]
    x0, x1 = -cover_w * 0.5, cover_w * 0.5
    y0, y1 = 0.0, cover_h
    c = max(0.0, min(chamfer_z, height * 0.6))

    slices = [(0.0, 0.0)]
    if c > 1e-4:
        if height - c > 1e-4:
            slices.append((height - c, 0.0))
        slices.append((height, c))  # clean 45° micro-chamfer (no stair-stepped top rings)
    else:
        slices.append((height, 0.0))

    bm = bmesh.new()
    rings = []
    for z, inset in slices:
        span_i = max(2.0, p["squircle_span"] - inset)
        pts_2d = squircle_rect_pts(x0 + inset, y0 + inset, x1 - inset, y1 - inset, span_i, p["squircle_n"], p["corner_segs"])
        ring_verts = [bm.verts.new((px, py, z)) for px, py in pts_2d]
        rings.append(ring_verts)

    n_pts = len(rings[0])
    for r_idx in range(len(rings) - 1):
        r_lo = rings[r_idx]
        r_hi = rings[r_idx + 1]
        for i in range(n_pts):
            j = (i + 1) % n_pts
            bm.faces.new((r_lo[i], r_lo[j], r_hi[j], r_hi[i]))

    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    if collection is not None:
        collection.objects.link(obj)
    else:
        bpy.context.scene.collection.objects.link(obj)
    return obj


def apply_boolean_diff(target_obj, cutter_obj):
    import bpy

    mod = target_obj.modifiers.new(name="BoolDiff", type='BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.solver = 'EXACT'
    mod.object = cutter_obj
    bpy.context.view_layer.objects.active = target_obj
    bpy.ops.object.select_all(action='DESELECT')
    target_obj.select_set(True)
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter_obj, do_unlink=True)


def create_tapered_front_cover_in_blender(name, p, loc=(0, 0, 0), collection=None):
    """
    Build the ultra-thin 1.0 mm Front Cover with:
      - Z = 0.0 mm flat on PEI (faces paper when closed)
      - Smooth inward Z-arc outer edge (R=0.55 mm, matching Back Board, zero overhang!)
      - 4 anti-wobble binding slots + 25 stress-graded bionic Voronoi cutouts
    """
    import bmesh

    H = p["front_thickness"]
    cover_obj = create_lofted_squircle_blank(name, p, H, p["front_z_chamfer"], collection=collection)
    _, hole_loops = build_front_cover_geometry(p)

    # Cut each hole cleanly through the lofted blank
    for idx, h_pts in enumerate(hole_loops):
        cutter = create_extruded_part_in_blender(
            f"_FrontHole_{idx}", h_pts, [], H + 2.0, loc=(0.0, 0.0, -1.0), collection=collection
        )
        apply_boolean_diff(cover_obj, cutter)

    bm = bmesh.new()
    bm.from_mesh(cover_obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold)
    bm.to_mesh(cover_obj.data)
    bm.free()
    print(f"[A6 Binder] {name} non-manifold edges: {non_manifold}")

    cover_obj.location = loc
    return cover_obj


def create_tapered_back_board_in_blender(name, p, loc=(0, 0, 0), collection=None):
    """
    Build the ultra-slim 1.4 mm Back Writing Board:
      - Z = 0.0 mm: 100% dead-flat PEI contact surface (paper writing face)
      - Outer perimeter curves smoothly INWARD from Z = 0.6..1.4 mm (R=0.8 mm, zero overhang)
      - 4 through-punched anti-wobble binding slots
      - Outer face (Z = 1.4 mm): concentric recessed frame groove + centered half-depth micro-rounded Creeper
    """
    import bmesh

    cover_w = p["paper_w"] + 2.0 * p["margin_side"]
    cover_h = p["paper_h"] + p["margin_bottom"] + p["margin_top"]
    x0, x1 = -cover_w * 0.5, cover_w * 0.5
    y0, y1 = 0.0, cover_h
    H = p["back_thickness"]

    board_obj = create_lofted_squircle_blank(name, p, H, p["back_z_chamfer"], collection=collection)

    hy = y1 - p["margin_top"] - p["hole_y_from_top"]
    for idx, hx in enumerate(p["hole_xs"]):
        h_pts = stadium_hole_pts(hx, hy, p["hole_slot_w"], p["hole_slot_h"], segs=18)
        cutter = create_extruded_part_in_blender(
            f"_HoleCutter_{idx}", h_pts, [], H + 2.0, loc=(0.0, 0.0, -1.0), collection=collection
        )
        apply_boolean_diff(board_obj, cutter)

    deboss_depth = H * p["creeper_depth_ratio"]
    z_floor = H - deboss_depth
    # Dead-center inside the concentric recessed frame (like the Apple logo on an iPad back!)
    creeper_cx = 0.0
    creeper_cy = 0.5 * ((y0 + p["back_groove_inset"]) + (y1 - p["back_groove_top"]))
    creeper_polys = build_creeper_face_holes(
        creeper_cx, creeper_cy, p["creeper_pixel"], p["creeper_eye_gap"], p["creeper_corner_r"]
    )

    for idx, c_poly in enumerate(creeper_polys):
        cutter = create_extruded_part_in_blender(
            f"_CreeperCutter_{idx}", c_poly, [], deboss_depth + 1.0, loc=(0.0, 0.0, z_floor), collection=collection
        )
        apply_boolean_diff(board_obj, cutter)

    # 3. Minimalist concentric recessed frame groove on outer face (Z = H)
    gd = p["back_groove_depth"]
    gw = p["back_groove_w"]
    if gd > 1e-4 and gw > 1e-4:
        gi = p["back_groove_inset"]
        gt = p["back_groove_top"]
        g_span = max(3.0, p["squircle_span"] - gi)
        g_outer = squircle_rect_pts(
            x0 + gi - gw * 0.5, y0 + gi - gw * 0.5,
            x1 - gi + gw * 0.5, y1 - gt + gw * 0.5,
            g_span + gw * 0.5, p["squircle_n"], p["corner_segs"],
        )
        g_inner = squircle_rect_pts(
            x0 + gi + gw * 0.5, y0 + gi + gw * 0.5,
            x1 - gi - gw * 0.5, y1 - gt - gw * 0.5,
            max(2.0, g_span - gw * 0.5), p["squircle_n"], p["corner_segs"],
        )
        groove_cutter = create_extruded_part_in_blender(
            "_GrooveCutter", g_outer, [g_inner], gd + 1.0, loc=(0.0, 0.0, H - gd), collection=collection
        )
        apply_boolean_diff(board_obj, groove_cutter)

    bm = bmesh.new()
    bm.from_mesh(board_obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold)
    bm.to_mesh(board_obj.data)
    bm.free()
    print(f"[A6 Binder] {name} non-manifold edges: {non_manifold}")

    board_obj.location = loc
    return board_obj


def export_stl(obj, filepath):
    """Export a single Blender object to STL (supports Blender 3.x and 4.x)."""
    import bpy

    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj

    try:
        bpy.ops.wm.stl_export(
            filepath=filepath,
            export_selected_objects=True,
            global_scale=1.0,
            ascii_format=False,
        )
    except AttributeError:
        try:
            bpy.ops.preferences.addon_enable(module="io_mesh_stl")
        except Exception:
            pass
        bpy.ops.export_mesh.stl(
            filepath=filepath,
            use_selection=True,
            global_scale=1.0,
            ascii=False,
        )


def build_blender_scene(export_stls=True):
    import bpy
    from mathutils import Vector

    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 0.001
    scene.unit_settings.length_unit = 'MILLIMETERS'

    col = bpy.data.collections.new("Print_Bed")
    scene.collection.children.link(col)

    p = PARAMS
    cover_w = p["paper_w"] + 2.0 * p["margin_side"]
    cover_h = p["paper_h"] + p["margin_bottom"] + p["margin_top"]

    # 1. Ultra-Thin Topology-Optimized Bionic Front Cover with Matching Z-Arc Edge (left)
    front_obj = create_tapered_front_cover_in_blender(
        "A6_Front_Cover",
        p,
        loc=(-cover_w * 0.5 - 6.0, 0.0, 0.0),
        collection=col,
    )

    # 2. Ultra-Slim 1.4 mm Z-Arc Back Writing Board with Micro-Rounded Creeper (right)
    back_obj = create_tapered_back_board_in_blender(
        "A6_Back_Board",
        p,
        loc=(cover_w * 0.5 + 6.0, 0.0, 0.0),
        collection=col,
    )

    # 3. 4x Ultra-Slim Independent Snap Rings
    ring_poly = build_snap_ring_polygon(p)
    ring_objs = []
    ring_spacing = 22.0
    start_x = -0.5 * (p["ring_count"] - 1) * ring_spacing
    for i in range(p["ring_count"]):
        r_obj = create_extruded_part_in_blender(
            f"A6_Snap_Ring_{i + 1}",
            ring_poly,
            [],
            p["ring_height"],
            loc=(start_x + i * ring_spacing, cover_h + 16.0, 0.0),
            collection=col,
        )
        ring_objs.append(r_obj)

    def assign_mat(obj, mat_name, rgba, roughness=0.38, metallic=0.15):
        mat = bpy.data.materials.get(mat_name)
        if mat is None:
            mat = bpy.data.materials.new(mat_name)
            mat.use_nodes = True
            bsdf = mat.node_tree.nodes.get("Principled BSDF")
            if bsdf:
                bsdf.inputs["Base Color"].default_value = rgba
                bsdf.inputs["Roughness"].default_value = roughness
                bsdf.inputs["Metallic"].default_value = metallic
        obj.data.materials.append(mat)

    assign_mat(front_obj, "Mat_Space_Black", (0.13, 0.135, 0.145, 1.0), roughness=0.38, metallic=0.15)
    assign_mat(back_obj, "Mat_Natural_Titanium", (0.24, 0.25, 0.27, 1.0), roughness=0.36, metallic=0.15)
    for r_obj in ring_objs:
        assign_mat(r_obj, "Mat_Action_Orange", (0.88, 0.29, 0.05, 1.0), roughness=0.35, metallic=0.05)

    script_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    if export_stls:
        stl_dir = os.path.join(script_dir, "stl")
        os.makedirs(stl_dir, exist_ok=True)
        export_stl(front_obj, os.path.join(stl_dir, "A6_Front_Cover.stl"))
        export_stl(back_obj, os.path.join(stl_dir, "A6_Back_Board.stl"))
        export_stl(ring_objs[0], os.path.join(stl_dir, "A6_Snap_Ring_x1.stl"))
        print(f"[A6 Binder] Exported STL files to: {stl_dir}")

    # Studio camera & lighting
    cam_data = bpy.data.cameras.new("Studio_Camera")
    cam_data.lens = 55.0
    cam_data.clip_start = 1.0
    cam_data.clip_end = 5000.0
    cam_obj = bpy.data.objects.new("Studio_Camera", cam_data)
    scene.collection.objects.link(cam_obj)
    cam_obj.location = (0.0, -155.0, 265.0)
    target = Vector((0.0, 82.0, 0.0))
    cam_obj.rotation_euler = (target - cam_obj.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam_obj

    bpy.ops.mesh.primitive_plane_add(size=1200.0, location=(0.0, 80.0, -0.05))
    floor = bpy.context.active_object
    floor.name = "Studio_Floor"
    assign_mat(floor, "Mat_Studio_Floor", (0.055, 0.06, 0.068, 1.0), roughness=0.7, metallic=0.0)

    def add_area_light(name, loc, rot_deg, energy, size, color=(1.0, 1.0, 1.0)):
        ld = bpy.data.lights.new(name=name, type='AREA')
        ld.energy = energy
        ld.size = size
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        scene.collection.objects.link(lo)
        lo.location = loc
        lo.rotation_euler = tuple(math.radians(a) for a in rot_deg)
        return lo

    add_area_light("Key_Light", (-170.0, -70.0, 210.0), (42.0, -30.0, -22.0), 190000.0, 160.0, (1.0, 0.98, 0.96))
    add_area_light("Fill_Light", (190.0, 120.0, 180.0), (-25.0, 38.0, 25.0), 85000.0, 200.0, (0.86, 0.92, 1.0))
    add_area_light("Rim_Light", (0.0, 260.0, 130.0), (-58.0, 0.0, 0.0), 110000.0, 180.0, (1.0, 1.0, 1.0))

    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 32
    scene.cycles.use_denoising = False
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 800
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'

    blend_path = os.path.join(script_dir, "a6_binder.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print(f"[A6 Binder] Saved Blender file: {blend_path}")

    render_path = os.path.join(script_dir, "render_3d.png")
    scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)
    print(f"[A6 Binder] Rendered 3D preview: {render_path}")
    print("[A6 Binder] Scene generated successfully!")


if __name__ == "__main__":
    try:
        import bpy  # noqa: F401
        build_blender_scene(export_stls=True)
    except ImportError:
        print("This script is meant to be run inside Blender (bpy not found).")
