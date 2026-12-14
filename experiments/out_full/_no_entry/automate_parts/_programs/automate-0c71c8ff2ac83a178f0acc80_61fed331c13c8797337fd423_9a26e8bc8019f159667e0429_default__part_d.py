import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=307.98, rx=0, ry=0, rz=0),
    )


def part_d(
    name, shaft_length=565.15, shaft_d=22.86, head_bottom_d=25.4, head_top_d=42.67, head_length=50.8
):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, z=-head_length / 2)
    head = s3d.at(
        s3d.cone("head", head_bottom_d, head_length, d2=head_top_d),
        z=(shaft_length - head_length) / 2,
    )
    s3d.join(shaft, head)
    return shaft
