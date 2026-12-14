import sand3d as s3d
import math


def part_a_assembly():
    part_a = part_a_body()
    part_b_body = sliding_spinning_body(part_a, "part_b_body", x=53.46, y=26, z=1.83, ry=-90, rz=180)
    return s3d.assembly("part_a_assembly", part_a, part_b_body)


def sliding_spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    part_b = s3d.at(part_b_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", part_b, frame, kind="prismatic", range=(-11.5, 11.5))
    s3d.joint(f"{name}_spin", part_b, frame_2, kind="continuous")
    return part_b


def part_a_body():
    piece = part_a("part_a")
    piece = s3d.transform(piece, x=0.03, y=0, z=4.53, rx=180, ry=0, rz=180)
    return s3d.group("part_a_body", piece)


def part_b_body(name):
    piece = part_b(f"{name}_piece")
    piece = s3d.transform(piece, x=-53.43, y=26, z=-0.9, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def part_a(name, w=114.83, d=60, t=1.8):
    frame = s3d.extrude(name, s3d.rect(w, d, r=5), t, both=True)
    frame = s3d.at(frame, z=-1.8)
    opening = s3d.at(s3d.extrude("opening", s3d.rect(w - 12, d - 12), t + 2, both=True), z=-1.8)
    frame = s3d.cut(frame, opening)
    s3d.hole(frame, 2.8, on=(0, 27))
    s3d.hole(frame, 2.8, on=(52.57, -26))
    s3d.hole(frame, 2.8, on=(-52.57, -26))
    pins = s3d.at(s3d.cylinder("pin", 2.5, 3.6), x=-53.43, y=26, z=0.9)
    pin2 = s3d.at(s3d.cylinder("pin", 2.5, 3.6), x=53.43, y=26, z=0.9)
    pin3 = s3d.at(s3d.cylinder("pin", 2.5, 3.6), x=0, y=-27, z=0.9)
    s3d.join(frame, pins, pin2, pin3)
    return frame


def part_b(name, w=114.83, d=60, t=5.4):
    rim = s3d.extrude(name, s3d.rect(w, d, r=4), t / 3, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 12, d - 12), t / 3 + 2, both=True)
    s3d.cut(rim, opening)
    rim = s3d.at(rim, z=-1.8)
    s3d.hole(
        rim, 2.8, depth=1.8, on=[s3d.Frame((0, -27, -1.8)), s3d.Frame((53.43, 26, -1.8)), s3d.Frame((-53.43, 26, -1.8))]
    )
    pins = s3d.extrude("pin", s3d.circle(2.5), 3.6, both=True)
    pins = s3d.at(pins, z=0.9)
    pin_frames = [s3d.Frame((-52.57, -26, 0)), s3d.Frame((52.57, -26, 0)), s3d.Frame((0, 27, 0))]
    s3d.join(rim, s3d.at(pins, on=pin_frames))
    pads = s3d.extrude("pad", s3d.circle(10), 1.8, both=True)
    pads = s3d.at(pads, z=-1.8)
    pad_frames = [
        s3d.Frame((-51.58, -25, -1.8)),
        s3d.Frame((52.42, 25, -1.8)),
        s3d.Frame((-52.42, 25, -1.8)),
        s3d.Frame((51.58, -25, -1.8)),
    ]
    s3d.join(rim, s3d.at(pads, on=pad_frames))
    return rim
