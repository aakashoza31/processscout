import math

import sand3d as s3d


def mounting_bolt_alone():
    b0 = mounting_bolt_body()
    return s3d.assembly("mounting_bolt_alone", b0)


def mounting_bolt_body():
    return s3d.group(
        "mounting_bolt_body",
        s3d.transform(mounting_bolt("mounting_bolt"), x=0, y=0, z=4.76, rx=0, ry=0, rz=0),
    )


def mounting_bolt(name, shaft_d=6.35, shaft_l=25.4, head_w=11, head_l=6.36):
    head = s3d.extrude("head", s3d.polygon(6, head_w), head_l, both=True)
    head = s3d.at(head, rx=90, y=-12.7)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, rx=90, y=3.18)
    s3d.join(head, shaft)
    return head
