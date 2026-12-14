import math

import sand3d as s3d


def short_shoulder_pin_alone():
    b0 = short_shoulder_pin_body()
    return s3d.assembly("short_shoulder_pin_alone", b0)


def short_shoulder_pin_body():
    return s3d.group(
        "short_shoulder_pin_body",
        s3d.transform(short_shoulder_pin("short_shoulder_pin"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def short_shoulder_pin(name, shaft_d=6, shaft_l=14, head_d=10, head_l=4):
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l - 1), x=-5, ry=90)
    head = s3d.at(s3d.cylinder("head", head_d, head_l), x=-9, ry=90)
    tip = s3d.at(s3d.cone("tip_chamfer", shaft_d, 2, d2=shaft_d - 2), x=8, ry=90)
    back = s3d.at(s3d.cone("head_chamfer", head_d - 2, 1, d2=head_d), x=-10, ry=90)
    s3d.join(head, shaft, tip, back)
    return head
