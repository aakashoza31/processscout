import math

import sand3d as s3d


def m3_mounting_screw_alone():
    b0 = m3_mounting_screw_body()
    return s3d.assembly("m3_mounting_screw_alone", b0)


def m3_mounting_screw_body():
    return s3d.group(
        "m3_mounting_screw_body",
        s3d.transform(m3_mounting_screw("m3_mounting_screw"), x=0, y=0, z=10.25, rx=0, ry=0, rz=0),
    )


def m3_mounting_screw(
    name,
    shaft_d=3,
    shaft_l=16,
    head_d=5.5,
    head_h=4,
    marking_h=0.5,
    marking_size=3,
    marking_y=2,
    cx=0.11,
    cy=-0.38,
):
    head_z = shaft_l / 2 - marking_h / 2
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True),
        x=cx,
        y=cy,
        z=head_z - head_h / 2 - shaft_l / 2,
    )
    head = s3d.at(
        s3d.extrude(name + "_head", s3d.circle(head_d), head_h, both=True), x=cx, y=cy, z=head_z
    )
    body = s3d.join(shaft, head)
    marking = raised_marking(name + "_mark", "3.16", marking_size, marking_h)
    return s3d.join(body, s3d.at(marking, y=marking_y, z=head_z + head_h / 2))


def raised_marking(name, label, size, height):
    return s3d.extrude(name, s3d.text(label, size), height)
