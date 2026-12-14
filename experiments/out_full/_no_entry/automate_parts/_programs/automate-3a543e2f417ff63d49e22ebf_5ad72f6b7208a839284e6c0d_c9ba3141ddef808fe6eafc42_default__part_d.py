import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=2.54, rx=0, ry=0, rz=0),
    )


def part_d(name, w=41.91, d=25.4, t=5.08, opening_w=22.2, opening_d=15.84):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    opening = s3d.extrude("opening", s3d.rect(opening_w, opening_d), t * 2, both=True)
    return s3d.cut(plate, opening)
