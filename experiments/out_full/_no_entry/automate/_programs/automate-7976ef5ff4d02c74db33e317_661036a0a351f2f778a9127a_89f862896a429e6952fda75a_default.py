import sand3d as s3d
import math


def twin_wheel_shaft():
    part_d = part_d_body()
    part_c_body = crank_wheel(part_d, "part_c_body", x=-12.73, y=-5.18, z=44.53, rx=90, ry=-10.82, rz=90)
    part_e_body = flywheel(part_d, "part_e_body", x=12.64, y=-5.18, z=44.53, rx=-90, ry=-10.82, rz=90)
    sliding_shaft = shaft(part_d, "sliding_shaft", x=-0.04, y=87.2, z=73.49, rx=40.9, ry=-75.63, rz=-131.8)
    shaft_collar = collar(sliding_shaft, "shaft_collar", z=-177.8)
    return s3d.assembly("twin_wheel_shaft", part_d, part_c_body, part_e_body, sliding_shaft, shaft_collar)


def crank_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_c_body = s3d.at(
        part_c_body_fn(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", part_c_body, frame, kind="continuous")
    return part_c_body


def flywheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_e_body = s3d.at(part_e_body_fn(name), on=frame)
    s3d.joint(f"{name}_spin", part_e_body, frame, kind="continuous")
    return part_e_body


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_shaft = s3d.at(sliding_shaft_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_shaft, frame, kind="prismatic", range=(-15.2, 15.2))
    s3d.joint(f"{name}_spin", sliding_shaft, frame, kind="continuous")
    return sliding_shaft


def collar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft_collar = s3d.at(shaft_collar_body(name), on=frame)
    s3d.joint(f"{name}_slide", shaft_collar, frame, kind="prismatic", range=(0, 158.8))
    return shaft_collar


def part_d_body():
    bearing_bracket_piece = bearing_bracket("bearing_bracket")
    bearing_bracket_piece = s3d.transform(bearing_bracket_piece, x=-0.04, y=-6.97, z=53.89, rx=10.82)
    return s3d.group("part_d_body", bearing_bracket_piece)


def part_c_body_fn(name):
    part_c_body_piece = s3d.transform(tube(f"{name}_piece", 76.2, 25.4, 4.57), z=-12.7, ry=90)
    return s3d.group(name, part_c_body_piece)


def part_e_body_fn(name):
    part_e_body_piece = s3d.transform(tube(f"{name}_piece", 76.2, 25.4, 4.57), z=-12.7, ry=90)
    return s3d.group(name, part_e_body_piece)


def sliding_shaft_body(name):
    piece = s3d.transform(hollow_shaft(f"{name}_piece"), z=-76.2, rx=90)
    return s3d.group(name, piece)


def shaft_collar_body(name):
    piece = s3d.transform(sliding_collar(f"{name}_piece"), z=9.52, rx=90)
    return s3d.group(name, piece)


def hollow_shaft(name):
    ob = s3d.extrude(name, s3d.circle(15.88), 152.4, both=True)
    s3d.hole(ob, 12.7)
    return s3d.at(ob, rx=90)


def sliding_collar(name, diameter=12.7, length=19.05, bore_d=2.92, recess_d=6.35, recess_depth=6.35):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    body = s3d.at(body, rx=90, z=0)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Y"))
    s3d.hole(body, recess_d, depth=recess_depth, on=s3d.bbox(body, "-Y"))
    return body


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, ry=90)


def bearing_bracket(
    name, w=22.23, d=12.7, h=25.4, bore_d=15.88, mount_d=4.57, split_w=1.59, bore_z=1.59, mount_z=-9.53
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = bearing_bore(body, bore_d, bore_z)
    body = clamp_bore(body, mount_d, mount_z)
    return split_clamp(body, split_w, d, h, bore_z)


def bearing_bore(body, diameter, height):
    return s3d.hole(body, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))


def clamp_bore(body, diameter, height):
    return s3d.hole(body, diameter, on=s3d.Frame((0, 0, height), normal=(1, 0, 0)))


def split_clamp(body, width, depth, height, bore_height):
    tool = s3d.extrude("split", s3d.rect(width, depth), height / 2 + bore_height)
    tool = s3d.at(tool, z=-height / 2)
    return s3d.cut(body, tool)
