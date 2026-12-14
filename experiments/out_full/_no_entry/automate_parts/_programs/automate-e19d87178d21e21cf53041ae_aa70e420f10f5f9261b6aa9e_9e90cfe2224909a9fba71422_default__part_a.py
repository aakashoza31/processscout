import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=342.9, rx=0, ry=0, rz=0),
    )


def part_a(name):
    face = s3d.Frame(normal=(0, -1, 0), up=(0, 0, 1))
    outer = s3d.extrude(name, s3d.rect(1016, 685.8), 10.16, both=True, on=face)
    inner = s3d.extrude("opening", s3d.rect(970.28, 640.08), 12, both=True, on=face)
    return s3d.cut(outer, inner)
