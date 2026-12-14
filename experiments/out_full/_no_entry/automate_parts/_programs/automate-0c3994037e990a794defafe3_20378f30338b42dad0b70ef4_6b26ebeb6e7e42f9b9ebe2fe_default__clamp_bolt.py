import math

import sand3d as s3d


def clamp_bolt_alone():
    b0 = clamp_bolt_body()
    return s3d.assembly("clamp_bolt_alone", b0)


def clamp_bolt_body():
    return s3d.group(
        "clamp_bolt_body",
        s3d.transform(clamp_bolt("clamp_bolt"), x=0, y=0, z=14.5, rx=0, ry=0, rz=0),
    )


def clamp_bolt(name, shaft_d=4.5, shaft_length=25, head_flat=6.928):
    head_h = 4
    head_r = head_flat / (2 * 0.866)
    bevel_h = (head_r - 3.21) / 1.9626
    head = s3d.extrude("head", s3d.polygon(6, head_r * 2), head_h, both=True)
    head = s3d.at(head, z=-12.5)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), z=2)
    bevel = s3d.at(s3d.cone("bevel", 6.42, bevel_h, d2=head_r * 2), z=-14.5)
    bevel = s3d.intersect(bevel, s3d.copy(head))
    s3d.join(head, shaft, bevel)
    return head
