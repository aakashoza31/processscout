import math
import sand3d as s3d


def pruning_shears():
    upper_half = upper_half_body()
    lower_half = shear_half(upper_half, "lower_half", y=25.6, z=3)
    return s3d.assembly("pruning_shears", upper_half, lower_half)


def shear_half(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_half = s3d.at(lower_half_body(name), on=frame)
    s3d.joint(f"{name}_spin", lower_half, frame, kind="continuous")
    return lower_half


def upper_half_body():
    upper_blade_piece = s3d.transform(upper_blade("upper_blade_piece"), x=6.42, y=1.81, z=5)
    pivot_pin_piece = s3d.transform(pivot_pin("pivot_pin_piece"), y=25.6, z=4)
    pivot_fastener_piece = s3d.transform(pivot_fastener("pivot_fastener_piece"), y=25.6, z=6)
    right_handle_piece = s3d.transform(right_handle("right_handle_piece"), x=11.29, y=-22.89, z=5)
    return s3d.group("upper_half", upper_blade_piece, pivot_pin_piece, pivot_fastener_piece, right_handle_piece)


def lower_half_body(name):
    lower_blade_piece = s3d.transform(lower_blade(f"{name}_lower_blade"), x=-6.42, y=-23.79, z=2)
    left_handle_piece = s3d.transform(left_handle(f"{name}_left_handle"), x=-11.29, y=-48.49, z=2)
    return s3d.group(name, lower_blade_piece, left_handle_piece)


def lower_blade(
    name,
    w=26.58,
    length=121.65,
    t=8.76,
    pivot_x=6.42,
    pivot_y=23.79,
    pivot_d=16,
    plate_t=3,
    grip_t=5,
    neck_w=6,
):
    hub = s3d.at(s3d.extrude(name, s3d.circle(pivot_d), plate_t), x=pivot_x, y=pivot_y, z=-plate_t)
    limit = s3d.at(s3d.extrude("limit", s3d.rect(neck_w * 2, pivot_d), plate_t), x=pivot_x, y=pivot_y, z=-plate_t)
    hub = s3d.intersect(hub, limit)
    s3d.hole(hub, neck_w, on=s3d.Frame((pivot_x, pivot_y, 0)))
    path = s3d.spline(
        [(pivot_x - neck_w / 2, 14, 0), (-3, 0, 0), (-9, -18, 0), (-10, -33, 0), (-5, -59, 0)],
        tangents=((-0.5, -1, 0), (0.3, -1, 0)),
    )
    handle = s3d.extrude("handle", s3d.stroke(path, grip_t), grip_t, both=True)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(neck_w, grip_t), plate_t * 2, both=True), x=pivot_x - neck_w / 2, y=14)
    blade = cutting_tip("blade", pivot_x, pivot_y + neck_w, length / 2, neck_w, plate_t)
    return s3d.join(hub, handle, neck, blade)


def cutting_tip(name, x, y, end, width, thickness):
    blank = s3d.extrude(name, s3d.poly([(x, y), (x + width, y), (x, end)]), thickness * 2, both=True)
    side = s3d.extrude("taper", s3d.poly([(y, -thickness), (y, thickness), (end, 0)]), width * 2, both=True)
    side = s3d.at(side, rx=90, rz=90, x=x + width / 2)
    return s3d.intersect(blank, side)


def upper_blade(name, width=26.58, length=121.65, thickness=6, hub_d=16, hub_width=12, bore_d=6, counter_d=8):
    hx, hy = -6.42, 23.79
    hub = s3d.at(s3d.extrude(name, s3d.circle(hub_d), thickness / 2), x=hx, y=hy)
    clip = s3d.at(s3d.extrude("flats", s3d.rect(hub_width, hub_d), thickness / 2), x=hx, y=hy)
    hub = s3d.intersect(hub, clip)
    hub = pivot_hole(hub, hx, hy, bore_d, counter_d, thickness / 2)
    tail = curved_handle(width, length, thickness, hx, hy, hub_width)
    point = s3d.extrude(
        "tip",
        s3d.poly([(hx - hub_width / 2, hy), (hx - hub_width / 2, 33), (hx, length / 2), (hx, hy)]),
        thickness,
        both=True,
    )
    return s3d.join(hub, tail, point)


def pivot_hole(ob, x, y, d, cd, t):
    return s3d.hole(ob, d, on=s3d.Frame((x, y, t)), cbore=(cd, t * 2 / 3))


def curved_handle(w, l, t, hx, hy, hw):
    outline = s3d.poly(
        [
            (hx, hy - 8),
            (hx, hy - 13),
            (-4.4, 12),
            s3d.spline([(-4.4, 12), (2, -1), (7, -15), (9, -30), (7.5, -45), (3.5, -59)]),
            s3d.tangent_arc((7, -60)),
            s3d.spline([(7, -60), (11, -46), (12.65, -30), (10.5, -14), (5, 1), (-1.5, 14)]),
            (-0.42, 14),
            (-0.42, hy - 5),
        ]
    )
    return s3d.extrude("handle", outline, t - 1, both=True)


def pivot_pin(name, shaft_d=4, flange_d=8, length=2):
    lower = s3d.at(s3d.cylinder("lower", flange_d, length), z=-2)
    upper = s3d.at(s3d.cylinder("upper", shaft_d, length), z=0)
    s3d.join(lower, upper)
    return lower


def left_handle(name, width=20.4, length=78.04, thick=10, wall=2.5):
    section_width = thick - 0.9
    path = handle_path(width, length, 0)
    ob = s3d.sweep(name, s3d.rect(section_width, thick, r=wall), path)
    ob = s3d.fillet(ob, wall, edges="start")
    return hollow_handle(ob, handle_path(width, length, wall), thick - 1 - 2 * wall, thick / 2, wall / 10)


def handle_path(width, length, inset):
    return s3d.spline(
        [
            (0, -length / 2 + 1 + inset, 0),
            (-3.1, -length * 0.30 + 1, 0),
            (-5.9, -length * 0.02 + 1, 0),
            (0, length * 0.27 + 1, 0),
            (width / 2 - 3.5 + inset * 0.56, length / 2 - 1.8 + inset * 0.83, 0),
        ],
        tangents=((0, 1, 0), (0.56, 0.83, 0)),
    )


def hollow_handle(ob, path, width, height, offset):
    tool = s3d.sweep("channel", s3d.rect(width, height), path)
    return s3d.cut(ob, s3d.transform(tool, x=offset))


def pivot_fastener(name, head_d=8, stem_d=6, bore_d=4, height=4):
    step_h = height / 2
    stem = s3d.extrude("stem", s3d.circle(stem_d), step_h, both=True)
    s3d.at(stem, z=-step_h / 2)
    s3d.hole(stem, bore_d, depth=step_h, on=stem.face("bottom"))
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), step_h, both=True), z=step_h / 2)
    s3d.join(stem, head)
    return stem


def right_handle(name, width=22.26, length=79.67, thickness=10, grip_width=8.8, wall=2.5, corner=3):
    path = right_handle_handle_path(width, length, wall)
    grip = s3d.extrude(name, s3d.stroke(path, grip_width), thickness)
    grip = s3d.fillet(grip, corner, edges="top bottom")
    bore_path = right_handle_handle_path(width, length, wall, end_inset=wall)
    void = s3d.at(
        s3d.extrude("hollow", s3d.stroke(bore_path, thickness - 2 * corner), thickness - 2 * wall), x=-wall / 8, z=wall
    )
    grip = s3d.cut(grip, void)
    return s3d.transform(grip, x=-wall / 8, y=wall / 3, z=-thickness / 2)


def right_handle_handle_path(width, length, wall, end_inset=0):
    return s3d.spline(
        [
            (-width / 4, length / 2 - wall, 0),
            (wall / 4, length / 4, 0),
            (width / 4 + wall / 5, 0, 0),
            (width / 5 + wall / 4, -length / 4, 0),
            (-width / 12, -length / 2 + wall + end_inset, 0),
        ],
        tangents=((0, -1, 0), (-0.5, -1, 0)),
    )
