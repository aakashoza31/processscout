import math
import sand3d as s3d


def hinged_display_panel():
    part_a = part_a_body()
    left_pivot_arm = crank_arm(part_a, "left_pivot_arm", x=-1133.52, y=69.83, z=1627.68, rx=-90, ry=2, rz=-90)
    right_pivot_arm = crank_arm(
        part_a,
        "right_pivot_arm",
        x=1133.43,
        y=69.83,
        z=1627.68,
        rx=90,
        ry=14,
        rz=90,
        piece_rz=106,
        piece_x=122.08,
        piece_y=-51.56,
        piece_z=19.05,
    )
    return s3d.assembly("hinged_display_panel", part_a, left_pivot_arm, right_pivot_arm)


def crank_arm(
    parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-103.14, piece_y=83.21, piece_z=-19.05, piece_rz=-90
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_arm = s3d.at(pivot_arm_body(f"{name}", x=piece_x, y=piece_y, z=piece_z, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", pivot_arm, frame, kind="continuous")
    return pivot_arm


def part_a_body():
    display_panel_piece = s3d.transform(
        block("part_a_display_panel", 2266.95, 4.76, 1651), x=-0.04, y=-28.98, z=801.55, rx=-14
    )
    crossbar_1 = s3d.transform(block("part_a_crossbar_1", 2114.55, 101.6, 76.2), x=-0.04, y=-271.07, z=50.4, rx=-14)
    left_side_rail_piece = s3d.transform(
        left_side_rail("part_a_left_side_rail"), x=-1095.42, y=-80.58, z=814.41, rx=-14
    )
    crossbar_2 = s3d.transform(block("part_a_crossbar_2", 2114.55, 101.6, 76.2), x=-0.04, y=-150.2, z=535.18, rx=-14)
    right_side_rail_piece = s3d.transform(
        right_side_rail("part_a_right_side_rail"), x=1095.33, y=-80.58, z=814.41, rx=-14
    )
    crossbar_3 = s3d.transform(block("part_a_crossbar_3", 2114.55, 101.6, 76.2), x=-0.04, y=-10.96, z=1093.65, rx=-14)
    crossbar_4 = s3d.transform(block("part_a_crossbar_4", 2114.55, 101.6, 76.2), x=-0.04, y=109.91, z=1578.42, rx=-14)
    return s3d.group(
        "part_a_body",
        display_panel_piece,
        crossbar_1,
        left_side_rail_piece,
        crossbar_2,
        right_side_rail_piece,
        crossbar_3,
        crossbar_4,
    )


def pivot_arm_body(name, x=-103.14, y=83.21, z=-19.05, rz=-90):
    piece = s3d.transform(pivot_arm(f"{name}_piece"), x=x, y=y, z=z, ry=90, rz=rz)
    return s3d.group(name, piece)


def block(name, sx=2266.95, sy=4.76, sz=1651):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def left_side_rail(name, width=76.2, depth=101.6, length=1651):
    wall = width / 24
    corner = wall
    outer = s3d.extrude(name, s3d.rect(width, depth), length, both=True)
    inner = s3d.extrude("inner", s3d.rect(width - 2 * wall, depth - 2 * wall, r=corner), length + 2, both=True)
    return s3d.cut(outer, inner)


def pivot_arm(
    name,
    thickness=38.1,
    length=301.72,
    height=166.42,
    bore_d=38.1,
    shaft_d=63.5,
    shoulder_y=103.5,
    knee_y=56.9,
    knee_z=-69.9,
    neck_y=50.5,
    neck_z=-46,
):
    radius = shaft_d / 2
    pivot_y = -length / 2 + radius
    pivot_z = height / 2 - radius
    outline = s3d.poly(
        [
            (pivot_y, height / 2),
            (shoulder_y, height / 2),
            (length / 2, -height / 2),
            (knee_y, knee_z),
            (neck_y, neck_z),
            (pivot_y + radius * math.cos(math.radians(260)), pivot_z + radius * math.sin(math.radians(260))),
            s3d.arc(center=(pivot_y, pivot_z), r=radius, start=260, end=90),
        ]
    )
    arm = s3d.extrude(name, outline, thickness, both=True)
    arm = pivot_bore(arm, bore_d, pivot_y, pivot_z)
    return s3d.at(arm, rx=90, rz=90)


def pivot_bore(arm, diameter, y, z):
    return s3d.hole(arm, diameter, on=(y, z))


def right_side_rail(name, w=76.2, d=101.6, h=1651):
    outer = s3d.extrude("outer", s3d.rect(w, d, r=3.175), h, both=True)
    inner = s3d.extrude("inner", s3d.rect(w - 6.35, d - 6.35, r=3.175), h + 2, both=True)
    rail = s3d.cut(outer, inner)
    return s3d.at(rail, z=0)
