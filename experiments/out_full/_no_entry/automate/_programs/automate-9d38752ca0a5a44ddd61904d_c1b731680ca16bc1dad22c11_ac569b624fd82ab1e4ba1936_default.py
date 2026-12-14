import math
import sand3d as s3d


def piano_hinge():
    pin_carrier = pin_carrier_body()
    red_leaf_carrier = red_leaf(pin_carrier, "red_leaf_carrier", x=16.35, y=-149.04, z=114.26, rx=90, ry=47.43)
    blue_leaf_carrier = blue_leaf(red_leaf_carrier, "blue_leaf_carrier", x=0.3, y=0.82, z=-56.4, rz=88.78)
    return s3d.assembly("piano_hinge", pin_carrier, red_leaf_carrier, blue_leaf_carrier)


def red_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    red_hinge_leaf = s3d.at(red_leaf_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", red_hinge_leaf, frame, kind="continuous")
    return red_hinge_leaf


def blue_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    blue_hinge_leaf = s3d.at(blue_leaf_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", blue_hinge_leaf, frame, kind="continuous")
    return blue_hinge_leaf


def pin_carrier_body():
    hinge_pin_piece = hinge_pin("pin_carrier_piece")
    hinge_pin_piece = s3d.transform(hinge_pin_piece, x=16.35, y=0.96, z=114.26)
    return s3d.group("pin_carrier", hinge_pin_piece)


def red_leaf_carrier_body(name):
    red_leaf_carrier_piece = red_hinge_leaf(f"{name}_piece")
    red_leaf_carrier_piece = s3d.transform(red_leaf_carrier_piece, x=-19.42, y=60.62, z=-144, rx=-90, rz=107.77)
    return s3d.group(name, red_leaf_carrier_piece)


def blue_leaf_carrier_body(name):
    blue_leaf_carrier_piece = blue_hinge_leaf(f"{name}_piece")
    blue_leaf_carrier_piece = s3d.transform(blue_leaf_carrier_piece, x=-62.96, y=0.53, z=-87.6, rx=-90)
    return s3d.group(name, blue_leaf_carrier_piece)


def blue_hinge_leaf(
    name,
    width=125,
    length=292,
    thickness=8,
    barrel_d=41,
    bore_d=25,
    barrel_len=54.4,
    hole_d=24,
    edge_r=2,
    plate_x=-23.34,
    plate_z=-9,
    barrel_x=63.66,
    pitch=116.8,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, length), thickness, both=True), x=plate_x, z=plate_z)
    plate = s3d.fillet(plate, edge_r)
    tongue_x = plate_x + width / 2
    roll = rolled_barrel("roll", barrel_d, bore_d, barrel_len, barrel_x, tongue_x, plate_z, thickness)
    rolls = s3d.at(roll, on=s3d.grid(1, 2, 0, pitch))
    plate = s3d.join(plate, rolls)
    return mounting_holes(plate, hole_d, thickness, plate_x, length / 2 - 30, plate_z)


def rolled_barrel(name, d, bore, length, cx, edge, z, t):
    angle = -110
    end = 190
    outer = d / 2
    inner = bore / 2
    a = math.radians(angle)
    b = math.radians(end)
    profile = s3d.poly(
        [
            (edge, z - t / 2),
            (cx + outer * math.cos(a), outer * math.sin(a)),
            s3d.arc(center=(cx, 0), r=outer, start=angle, end=end),
            (cx + inner * math.cos(b), inner * math.sin(b)),
            s3d.arc(center=(cx, 0), r=inner, start=end, end=angle),
            (edge, z + t / 2),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)


def mounting_holes(ob, d, t, x, pitch, z):
    frame = s3d.Frame((x - t / 2, 0, z - t / 2), normal=(0, 0, -1))
    ob = s3d.hole(ob, d, on=s3d.grid(1, 2, 0, pitch * 2, on=frame), csk=(d + t, 2 * math.degrees(math.atan(0.5))))
    return s3d.hole(
        ob, d, on=s3d.Frame((x - t * 4, 0, z - t / 2), normal=(0, 0, -1)), csk=(d + t, 2 * math.degrees(math.atan(0.5)))
    )


def hinge_pin(name, shaft_d=24.5, shaft_l=290, flange_d=41, flange_t=8):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=-3)
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True), rx=90, y=146)
    s3d.join(shaft, flange)
    return shaft


def red_hinge_leaf(
    name,
    length=292,
    barrel_d=41,
    bore_d=25,
    thickness=8,
    barrel_x=-63.66,
    plate_right=85.84,
    plate_left=-37.16,
    plate_z=-9,
    knuckle_length=54.4,
    pitch=116.8,
    hole_d=24,
    countersink_d=32,
):
    plate_width = plate_right - plate_left
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(plate_width, length), thickness, both=True),
        x=(plate_right + plate_left) / 2,
        z=plate_z,
    )
    plate = red_hinge_leaf_mounting_holes(plate, hole_d, countersink_d, plate_right, length, plate_z, thickness)
    curl = rolled_knuckle(barrel_d, bore_d, barrel_x, plate_left, plate_z, thickness, knuckle_length)
    curls = s3d.at(curl, on=s3d.grid(1, 3, 0, pitch))
    return s3d.join(plate, curls)


def red_hinge_leaf_mounting_holes(plate, diameter, sink, right, length, z, thickness):
    outer_x = right - 58
    frames = s3d.grid(1, 2, 0, length - 60, on=s3d.Frame((outer_x, 0, z + thickness / 2)))
    s3d.hole(plate, diameter, on=frames, csk=(sink, 53.14))
    s3d.hole(plate, diameter, on=s3d.Frame((right - 30, 0, z + thickness / 2)), csk=(sink, 53.14))
    return plate


def rolled_knuckle(diameter, bore, cx, edge, z, thickness, length):
    outer = diameter / 2
    inner = bore / 2
    lip_angle = -15
    root_angle = 285
    profile = s3d.poly(
        [
            (edge, z - thickness / 2),
            (cx + outer * math.cos(math.radians(root_angle)), outer * math.sin(math.radians(root_angle))),
            s3d.arc(center=(cx, 0), r=outer, start=root_angle, end=lip_angle),
            (cx + inner * math.cos(math.radians(lip_angle)), inner * math.sin(math.radians(lip_angle))),
            s3d.arc(center=(cx, 0), r=inner, start=lip_angle, end=root_angle),
            (edge, z + thickness / 2),
        ]
    )
    return s3d.at(s3d.extrude("curl", profile, length, both=True), rx=90)
