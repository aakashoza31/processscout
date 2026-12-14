import math
import sand3d as s3d


def folding_chair():
    part_c = part_c_body()
    left_leg = side_leg(part_c, "left_leg", x=-238.13, y=-192.6, z=485.77, rx=90)
    right_leg = side_leg(
        part_c,
        "right_leg",
        x=238.12,
        y=112.2,
        z=485.78,
        rx=90,
        rz=180,
        piece_chair_leg_rz=0,
        piece_chair_leg_x=19.05,
        piece_chair_leg_y=-257.17,
        piece_hinge_leaf_rz=-90,
        piece_hinge_leaf_x=0,
        piece_hinge_leaf_y=-46.04,
    )
    front_leg = spinning_leg(part_c, "front_leg", x=238.12, y=-116.4, z=485.78, ry=-90, rz=-90)
    rear_leg = spinning_leg(part_c, "rear_leg", x=-238.13, y=36, z=485.78, rx=90)
    return s3d.assembly("folding_chair", part_c, left_leg, right_leg, front_leg, rear_leg)


def side_leg(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_chair_leg_x=257.18,
    piece_chair_leg_y=19.05,
    piece_chair_leg_rz=90,
    piece_hinge_leaf_x=46.04,
    piece_hinge_leaf_y=0,
    piece_hinge_leaf_rz=0,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(
        leg_body(
            name,
            chair_leg_x=piece_chair_leg_x,
            chair_leg_y=piece_chair_leg_y,
            chair_leg_rz=piece_chair_leg_rz,
            hinge_leaf_x=piece_hinge_leaf_x,
            hinge_leaf_y=piece_hinge_leaf_y,
            hinge_leaf_rz=piece_hinge_leaf_rz,
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def spinning_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(leg_body_(name), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def part_c_body():
    hinge_leaf_1 = s3d.transform(hinge_leaf("part_c_body_hinge_leaf_1"), x=192.09, y=80.45, z=485.78, rz=180)
    hinge_leaf_2 = s3d.transform(hinge_leaf("part_c_body_hinge_leaf_2"), x=-192.09, y=4.25, z=485.77)
    chair_panel_1 = s3d.transform(block("part_c_body_chair_panel_1", 457.2, 304.8, 19.05), y=-40.2, z=466.73)
    chair_panel_2 = s3d.transform(
        block("part_c_body_chair_panel_2", 457.2, 304.8, 19.05), x=0.87, y=156.77, z=640.61, rx=80
    )
    hinge_leaf_6 = s3d.transform(hinge_leaf("part_c_body_hinge_leaf_6"), x=192.09, y=-84.65, z=485.78, rz=180)
    hinge_leaf_8 = s3d.transform(hinge_leaf("part_c_body_hinge_leaf_8"), x=-192.09, y=-160.85, z=485.77)
    return s3d.group(
        "part_c_body", hinge_leaf_1, hinge_leaf_2, chair_panel_1, chair_panel_2, hinge_leaf_6, hinge_leaf_8
    )


def leg_body(
    name, chair_leg_x=257.18, chair_leg_y=19.05, chair_leg_rz=90, hinge_leaf_x=46.04, hinge_leaf_y=0, hinge_leaf_rz=0
):
    leg_obj = s3d.transform(
        block(f"{name}_chair_leg", 63.5, 457.2, 19.05), x=chair_leg_x, y=chair_leg_y, z=-31.75, ry=90, rz=chair_leg_rz
    )
    leaf_obj = s3d.transform(
        hinge_leaf(f"{name}_hinge_leaf"), x=hinge_leaf_x, y=hinge_leaf_y, z=-31.75, rx=90, rz=hinge_leaf_rz
    )
    return s3d.group(name, leg_obj, leaf_obj)


def leg_body_(name):
    leaf_obj = s3d.transform(hinge_leaf(f"{name}_hinge_leaf"), y=-46.04, z=31.75, rx=90, rz=-90)
    leg_obj = s3d.transform(block(f"{name}_chair_leg", 63.5, 457.2, 19.05), x=19.05, y=-257.18, z=31.75, ry=90)
    return s3d.group(name, leaf_obj, leg_obj)


def hinge_leaf(name, width=111.13, depth=63.5, thickness=6.35, shaft_d=19.05):
    radius = shaft_d / 2
    barrel_x = -width / 2 + radius
    overlap = radius / 3
    plate_w = width - 2 * radius + overlap
    plate_x = radius - overlap / 2
    plate = s3d.extrude(name, s3d.rect(plate_w, depth), thickness, both=True)
    plate = s3d.at(plate, x=plate_x, z=-thickness)
    barrel = s3d.extrude("barrel", s3d.circle(shaft_d), depth, both=True)
    barrel = s3d.at(barrel, x=barrel_x, rx=90)
    s3d.join(plate, barrel)
    return plate


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
