import math

import sand3d as s3d


def part_g_alone():
    b0 = part_g_body()
    return s3d.assembly("part_g_alone", b0)


def part_g_body():
    return s3d.group(
        "part_g_body",
        s3d.transform(part_g("part_g"), x=0, y=0, z=11.2, rx=0, ry=0, rz=0),
    )


def part_g(name, w=32.5, d=40, h=22.39):
    outer = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 10, d - 10), h + 2, both=True)
    return s3d.cut(outer, opening)
