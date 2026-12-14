import math
import sand3d as s3d


def gear_pair():
    input_gear = input_gear_body()
    output_gear = gear(input_gear, "output_gear", x=-1.22, y=0.23, z=95.28, rx=-106.94, ry=41.21, rz=75.77)
    return s3d.assembly("gear_pair", input_gear, output_gear, output_gear=output_gear)


def gear(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    output_gear = s3d.at(output_gear_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", output_gear, frame, kind="continuous")
    return output_gear


def input_gear_body():
    spur_gear_1 = spur_gear("spur_gear_1")
    spur_gear_1 = s3d.transform(spur_gear_1, x=11.08, y=0.02, z=98.5, rx=73.06, ry=41.21, rz=75.77)
    return s3d.group("input_gear", spur_gear_1)


def output_gear_body(name):
    output_gear_piece = spur_gear(f"{name}_piece")
    output_gear_piece = s3d.transform(output_gear_piece, x=10.89, y=-19.67, z=12.7, rz=-133.1)
    return s3d.group(name, output_gear_piece)


def spur_gear(
    name,
    width=140.01,
    depth=137.88,
    thickness=25.4,
    root_d=110.47,
    bore_d=43.81,
    recess_d=96.1,
    hub_d=61.53,
    center_y=-0.61,
    key_width=14.08,
    key_end=27.32,
    teeth=9,
):
    gear = s3d.extrude(name, s3d.circle(root_d), thickness, both=True)
    add_teeth(gear, root_d / 2, depth / 2 - center_y, thickness, teeth)
    recess(gear, recess_d, hub_d, thickness)
    s3d.hole(gear, bore_d)
    s3d.pocket(
        gear,
        s3d.rect(key_width, key_end + center_y),
        on=s3d.Frame((0, -(key_end + center_y) / 2, thickness / 2)),
    )
    return s3d.at(gear, y=center_y)


def add_teeth(gear, root_r, tip_r, thickness, count):
    half_angle = 360 / count / 4
    base_x = root_r * math.cos(math.radians(half_angle))
    base_y = root_r * math.sin(math.radians(half_angle))
    tip_half = tip_r * math.tan(math.radians(half_angle)) * 0.75
    tooth = s3d.extrude(
        "tooth",
        s3d.poly([(base_x, -base_y), (tip_r, -tip_half), (tip_r, tip_half), (base_x, base_y)]),
        thickness,
        both=True,
    )
    s3d.join(gear, s3d.at(tooth, on=s3d.ring(count, 0, start=90)))


def recess(gear, outer_d, inner_d, thickness):
    profile = s3d.poly(
        [
            (inner_d / 2, thickness * 0.4),
            (outer_d / 2, thickness * 0.4),
            (outer_d / 2, thickness / 2),
            (inner_d / 2, thickness / 2),
        ]
    )
    tool = s3d.revolve("recess", profile)
    lower = s3d.transform(s3d.copy(tool), mirror="z")
    s3d.cut(gear, tool, lower)
