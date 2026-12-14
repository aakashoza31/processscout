import math
import sand3d as s3d


def part_a_assembly():
    frame_support = frame_support_body()
    rotating_shaft = axle(frame_support, "rotating_shaft", x=69.82, y=0.01, z=114.34, ry=90)
    return s3d.assembly("part_a_assembly", frame_support, rotating_shaft)


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_shaft = s3d.at(rotating_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_shaft, frame, kind="continuous")
    return rotating_shaft


def frame_support_body():
    frame_piece = s3d.transform(frame("frame_support_piece"), x=6.32, y=0.01, z=76.24)
    return s3d.group("frame_support", frame_piece)


def rotating_shaft_body(name):
    rotating_shaft_piece = s3d.transform(cross_shaft(f"{name}_piece"), z=-69.85, ry=90)
    return s3d.group(name, rotating_shaft_piece)


def frame(name, w=127, d=25.4, h=152.4, hole_d=15.88, pitch=114.3):
    ob = s3d.extrude(name, s3d.rect(w, h), d, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 25.4, h - 25.4), d + 2, both=True)
    s3d.cut(ob, opening)
    ob = s3d.at(ob, rx=90)
    frames = [
        s3d.Frame((63.5, 0, 38.1), normal=(1, 0, 0)),
        s3d.Frame((-63.5, 0, 38.1 - pitch), normal=(-1, 0, 0)),
    ]
    s3d.hole(ob, hole_d, depth=12.7, on=frames)
    return ob


def cross_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 139.7, both=True), ry=90)
