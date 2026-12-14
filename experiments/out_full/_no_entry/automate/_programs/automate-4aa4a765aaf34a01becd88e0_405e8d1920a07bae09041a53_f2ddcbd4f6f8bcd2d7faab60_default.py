import sand3d as s3d
import math


def linear_roller_guide():
    part_c = part_c_body()
    left_rear_axle = wheel_axle(part_c, "left_rear_axle", x=23.35, y=-114.91, z=18.13, rx=45, rz=90)
    sliding_rod = rod(part_c, "sliding_rod", x=0.01, y=0.05, z=40.05, rx=-90)
    right_rear_axle = wheel_axle(part_c, "right_rear_axle", x=-23.32, y=-114.91, z=18.13, ry=-45)
    left_rear_wheel = wheel(part_c, "left_rear_wheel", x=-22.61, y=-114.91, z=17.42, ry=-45)
    left_front_wheel = wheel(part_c, "left_front_wheel", x=-22.61, y=35.09, z=17.42, ry=-45)
    right_rear_wheel = wheel(part_c, "right_rear_wheel", x=22.64, y=-114.91, z=17.42, rx=36.24, ry=28.75, rz=56.73)
    left_front_axle = wheel_axle(part_c, "left_front_axle", x=23.35, y=35.09, z=18.13, rx=45, rz=90)
    right_front_wheel = wheel(part_c, "right_front_wheel", x=22.64, y=35.09, z=17.42, ry=45)
    right_front_axle = wheel_axle(part_c, "right_front_axle", x=-23.32, y=35.09, z=18.13, ry=-45)
    return s3d.assembly(
        "linear_roller_guide",
        part_c,
        left_rear_axle,
        sliding_rod,
        right_rear_axle,
        left_rear_wheel,
        left_front_wheel,
        right_rear_wheel,
        left_front_axle,
        right_front_wheel,
        right_front_axle,
    )


def wheel_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle = s3d.at(axle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", axle, frame, kind="continuous")
    return axle


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod_body = s3d.at(sliding_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", rod_body, frame, kind="prismatic", range=(-100, 100))
    return rod_body


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_body_ob = s3d.at(wheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", wheel_body_ob, frame, kind="continuous")
    return wheel_body_ob


def part_c_body():
    guide_rail_piece = guide_rail("guide_rail_piece")
    guide_rail_piece = s3d.transform(guide_rail_piece, x=0.01, y=-39.91, z=17.55)
    return s3d.group("part_c_body", guide_rail_piece)


def axle_body(name):
    piece = roller_axle(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-0.5, rx=-90)
    return s3d.group(name, piece)


def sliding_rod_body(name):
    piece = tube(f"{name}_piece", d=40, length=1000, bore=38)
    piece = s3d.transform(piece, rx=90)
    return s3d.group(name, piece)


def wheel_body(name):
    piece = tube(f"{name}_piece", d=24, length=7, bore=6)
    piece = s3d.transform(piece, rx=90)
    return s3d.group(name, piece)


def roller_axle(name, width=10, length=19, shaft_d=6, shaft_length=10, rear_length=5):
    front_length = length - shaft_length - rear_length
    rear = axle_end(name, width, rear_length)
    rear = s3d.at(rear, y=(-length + rear_length) / 2)
    front = axle_end(name + "_end", width, front_length)
    front = s3d.at(front, y=(length - front_length) / 2)
    shaft = s3d.extrude(name + "_shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, rx=90, y=(rear_length - front_length) / 2)
    return s3d.join(rear, front, shaft)


def axle_end(name, width, length):
    diameter = width / math.cos(math.radians(30))
    end = s3d.extrude(name, s3d.polygon(6, diameter), length, both=True)
    return s3d.at(end, rx=90, ry=90)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def guide_rail(
    name,
    w=80,
    length=200,
    h=35,
    chamfer=5,
    trough_d=45,
    trough_z=22.5,
    bore_d=8,
    side_depth=15,
    bottom_depth=10,
    slot_w=11,
    slot_l=21,
    slot_pitch=40,
    recess_d=30,
    recess_depth=12,
    end_pitch=150,
    side_pitch=30,
    recess_radius=32,
):
    rail = s3d.extrude(
        name, s3d.rect(w, h, chamfer=chamfer), length, both=True, on=s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1))
    )
    s3d.hole(rail, trough_d, on=s3d.Frame((0, 0, trough_z), normal=(0, 1, 0)))
    s3d.pocket(rail, s3d.rect(slot_w, slot_l), depth=h - bottom_depth, on=s3d.grid(1, 3, 0, slot_pitch).move(z=h / 2))
    quadrant_holes(
        rail, w, h, bore_d, side_depth, bottom_depth, side_pitch, end_pitch, length, trough_z - h / 2 - chamfer
    )
    diagonal_recess(rail, recess_d, recess_depth, trough_z, -end_pitch / 2, recess_radius)
    quarter = s3d.at(s3d.box("quarter", w / 2, length / 2, h), x=-w / 4, y=-length / 4, z=-h / 2)
    rail = s3d.intersect(rail, quarter)
    rail = s3d.join(rail, s3d.transform(s3d.copy(rail), mirror="x"))
    rail = s3d.join(rail, s3d.transform(s3d.copy(rail), mirror="y"))
    return rail


def quadrant_holes(rail, width, height, diameter, depth, base_depth, pitch, end_pitch, length, z):
    s3d.hole(rail, diameter, depth=depth, on=s3d.Frame((-width / 2, -pitch / 2, z), normal=(-1, 0, 0)))
    s3d.hole(rail, diameter, depth=depth, on=s3d.Frame((-width / 2, -pitch * 1.5, z), normal=(-1, 0, 0)))
    s3d.hole(
        rail,
        diameter,
        depth=base_depth,
        on=s3d.Frame((-(length - end_pitch) / 2, -pitch, -height / 2), normal=(0, 0, -1)),
    )
    s3d.hole(
        rail, diameter, depth=base_depth, on=s3d.Frame((0, -end_pitch / 2 - pitch / 2, -height / 2), normal=(0, 0, -1))
    )
    s3d.hole(
        rail, diameter, depth=base_depth, on=s3d.Frame((0, -end_pitch / 2 + pitch / 2, -height / 2), normal=(0, 0, -1))
    )


def diagonal_recess(rail, diameter, depth, trough_z, y, radius):
    x = (radius + depth / 2) / math.sqrt(2)
    z = trough_z - radius / math.sqrt(2) + depth / (2 * math.sqrt(2))
    s3d.hole(rail, diameter, depth=depth, on=s3d.Frame((-x, y, z), normal=(-1, 0, 1)))
