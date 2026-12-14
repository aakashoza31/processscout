import math

import sand3d as s3d


def hex_head_bolt_alone():
    b0 = hex_head_bolt_body()
    return s3d.assembly("hex_head_bolt_alone", b0)


def hex_head_bolt_body():
    return s3d.group(
        "hex_head_bolt_body",
        s3d.transform(hex_head_bolt("hex_head_bolt"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def hex_head_bolt(name, width=13.25, across_flats=11.48, shaft_d=8, shaft_l=20, head_h=5):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, z=-2.5)
    head = s3d.extrude("head", s3d.polygon(6, width), head_h, both=True)
    head = s3d.at(head, z=10)
    s3d.join(shaft, head)
    return shaft
