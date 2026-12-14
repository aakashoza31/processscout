import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=2.7, rx=0, ry=0, rz=0),
    )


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
