import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=10.3, rx=0, ry=0, rz=0),
    )


def part_b(name, length=4, diameter=20.6, flat_radius=7.36):
    outside = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90)
    bore_profile = s3d.polygon(6, flat_radius * 2 / 0.866)
    bore = s3d.at(s3d.extrude("hex_bore", bore_profile, length * 2, both=True), ry=90)
    s3d.cut(outside, bore)
    return outside
