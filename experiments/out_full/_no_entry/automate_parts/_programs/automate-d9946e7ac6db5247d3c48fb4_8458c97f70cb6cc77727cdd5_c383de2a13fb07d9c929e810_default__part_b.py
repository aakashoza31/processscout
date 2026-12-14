import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=2.7, rx=0, ry=0, rz=0),
    )


def part_b(name, w=114.83, d=60, t=5.4):
    rim = s3d.extrude(name, s3d.rect(w, d, r=4), t / 3, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 12, d - 12), t / 3 + 2, both=True)
    s3d.cut(rim, opening)
    rim = s3d.at(rim, z=-1.8)
    s3d.hole(
        rim,
        2.8,
        depth=1.8,
        on=[s3d.Frame((0, -27, -1.8)), s3d.Frame((53.43, 26, -1.8)), s3d.Frame((-53.43, 26, -1.8))],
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
