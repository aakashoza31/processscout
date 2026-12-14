import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def part_a(name, d_shaft=3, shaft_len=8, d_base=5.5, base_len=2):
    base = s3d.at(s3d.extrude("base", s3d.circle(d_base), base_len, both=True), z=-4)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(d_shaft), shaft_len, both=True), z=1)
    s3d.join(base, shaft)
    return base
