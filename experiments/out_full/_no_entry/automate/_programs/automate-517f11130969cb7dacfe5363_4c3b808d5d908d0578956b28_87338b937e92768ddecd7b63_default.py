import sand3d as s3d
import math


def bobbin():
    fixed_half = fixed_half_body()
    turning_half = half(fixed_half, "turning_half", z=0.95)
    return s3d.assembly("bobbin", fixed_half, turning_half, fixed_half=fixed_half, turning_half=turning_half)


def half(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turning_half = s3d.at(turning_half_body(f"{name}_role"), on=frame)
    s3d.joint(f"{name}_spin", turning_half, frame, kind="continuous")
    return turning_half


def fixed_half_body():
    piece = s3d.transform(bobbin_half("fixed_half_piece"), z=4.7, rx=180)
    return s3d.group("fixed_half", piece)


def turning_half_body(name):
    piece = s3d.transform(bobbin_half(f"{name}_piece"), z=1.25)
    return s3d.group(name, piece)


def bobbin_half(name, diameter=50, thickness=4.5):
    flange = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness / 3), z=-thickness / 2)
    hub = s3d.at(s3d.cylinder("hub", 25, thickness * 4 / 9), z=-0.75)
    s3d.join(flange, hub)
    s3d.hole(flange, 15, depth=3.5, on=s3d.Frame((0, 0, 1.25)))
    s3d.hole(flange, 3.5, depth=1.1, on=[s3d.Frame((0, -10, 1.8)), s3d.Frame((0, 10, 1.8))])
    s3d.hole(flange, 3, depth=1, on=[s3d.Frame((-10, 0, 1.25)), s3d.Frame((10, 0, 1.25))])
    return flange
