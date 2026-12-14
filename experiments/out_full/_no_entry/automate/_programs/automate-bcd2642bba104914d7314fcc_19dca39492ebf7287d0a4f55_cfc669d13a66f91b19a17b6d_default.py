import sand3d as s3d
import math


def kayak_paddle():
    fixed_blade_half = fixed_blade_half_body()
    sliding_shaft = shaft(fixed_blade_half, "sliding_shaft", y=-350, z=38.5, rx=90)
    sliding_blade_half = paddle_half(sliding_shaft, "sliding_blade_half", z=-520, rx=180)
    return s3d.assembly("kayak_paddle", fixed_blade_half, sliding_shaft, sliding_blade_half)


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_shaft_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 1320.3))
    return body


def paddle_half(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_blade_half_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-520, 0))
    return body


def fixed_blade_half_body():
    paddle_shaft_1 = s3d.transform(tube("paddle_shaft_1", bore=27, d=29, length=1100), y=-720, z=38.5)
    paddle_blade_1 = s3d.transform(paddle_blade("paddle_blade_1"), y=-1469.93, z=31.4, rx=180)
    return s3d.group("fixed_blade_half", paddle_shaft_1, paddle_blade_1)


def sliding_shaft_body(name):
    piece = s3d.transform(tube(f"{name}_piece", bore=25, d=27, length=700), z=-350, rx=90)
    return s3d.group(name, piece)


def sliding_blade_half_body(name):
    paddle_shaft = s3d.transform(tube(f"{name}_paddle_shaft", bore=27, d=29, length=1100), z=550, rx=90)
    blade_piece = s3d.transform(paddle_blade(f"{name}_paddle_blade"), y=7.1, z=1299.93, rx=90, rz=180)
    return s3d.group(name, paddle_shaft, blade_piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def paddle_blade(name, length=400.83, width=201.46, thickness=62.8):
    skin = thickness / 16
    blade = s3d.loft(
        name,
        s3d.station(0, width / 100, skin, y=thickness * 0.38, n=4),
        s3d.station(length * 0.05, width * 0.75, skin, y=thickness * 0.43, n=4),
        s3d.station(length * 0.15, width * 0.98, skin, y=thickness * 0.52, n=4),
        s3d.station(length * 0.25, width, skin, y=thickness * 0.62, n=4),
        s3d.station(length * 0.5, width * 0.80, skin, y=thickness * 0.80, n=4),
        s3d.station(length * 0.75, width * 0.47, skin * 2, y=thickness * 0.70, n=4),
        s3d.station(length, width * 0.14, thickness * 0.44, y=thickness * 0.38, n=4),
    )
    return s3d.at(blade, rx=90, y=length / 2, z=-thickness / 2)
