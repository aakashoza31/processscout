import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def part_a(name, w=138, d=97, t=5):
    outer = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    inner = s3d.extrude("opening", s3d.rect(w - 10, d - 10), t * 2, both=True)
    return s3d.cut(outer, inner)
