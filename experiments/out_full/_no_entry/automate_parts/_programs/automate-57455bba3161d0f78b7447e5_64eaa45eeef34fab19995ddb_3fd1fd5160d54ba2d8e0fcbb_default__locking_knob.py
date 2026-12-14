import math

import sand3d as s3d


def locking_knob_alone():
    b0 = locking_knob_body()
    return s3d.assembly("locking_knob_alone", b0)


def locking_knob_body():
    return s3d.group(
        "locking_knob_body",
        s3d.transform(locking_knob("locking_knob"), x=0, y=0, z=11.51, rx=0, ry=0, rz=0),
    )


def locking_knob(name, width=24.19, depth=15, height=23.02, bore_d=7, shaft_d=15, shaft_length=10):
    head_depth = depth - shaft_length
    angle = math.atan(2 * height / width - math.sqrt(3))
    diameter = width / math.cos(angle)
    head = s3d.extrude(name, s3d.polygon(6, diameter), head_depth, both=True)
    head = s3d.at(head, rx=90)
    head = s3d.transform(head, ry=-math.degrees(angle), y=shaft_length / 2)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_length), rx=90, y=depth / 2 - head_depth)
    head = s3d.join(head, shaft)
    head = drill_bore(head, bore_d, depth)
    return head


def drill_bore(ob, diameter, depth):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, depth / 2, 0), normal=(0, 1, 0)))
