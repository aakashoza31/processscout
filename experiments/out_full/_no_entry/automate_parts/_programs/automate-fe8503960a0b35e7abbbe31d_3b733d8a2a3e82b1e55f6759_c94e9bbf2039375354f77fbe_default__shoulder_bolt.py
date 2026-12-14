import math

import sand3d as s3d


def shoulder_bolt_alone():
    b0 = shoulder_bolt_body()
    return s3d.assembly("shoulder_bolt_alone", b0)


def shoulder_bolt_body():
    return s3d.group(
        "shoulder_bolt_body",
        s3d.transform(shoulder_bolt("shoulder_bolt"), x=0, y=0, z=11, rx=0, ry=0, rz=0),
    )


def shoulder_bolt(
    name, length=43, head_d=22, head_l=5, shaft_d=12, shaft_l=18, mid_d=16, mid_l=20, slot_w=5
):
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True),
        x=-length / 2 + shaft_l / 2,
        ry=90,
    )
    middle = s3d.at(
        s3d.extrude("middle", s3d.circle(mid_d), mid_l, both=True),
        x=-length / 2 + shaft_l + mid_l / 2,
        ry=90,
    )
    head = s3d.at(
        s3d.extrude("head", s3d.circle(head_d), head_l, both=True), x=length / 2 - head_l / 2, ry=90
    )
    bolt = s3d.join(shaft, middle, head)
    return screwdriver_slot(bolt, head_d, slot_w, head_l / 2)


def screwdriver_slot(bolt, width, gap, depth):
    return s3d.pocket(bolt, s3d.rect(width, gap), depth=depth, on=s3d.bbox(bolt, "+X"))
