import math

import sand3d as s3d


def long_shoulder_pin_alone():
    b0 = long_shoulder_pin_body()
    return s3d.assembly("long_shoulder_pin_alone", b0)


def long_shoulder_pin_body():
    return s3d.group(
        "long_shoulder_pin_body",
        s3d.transform(long_shoulder_pin("long_shoulder_pin"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def long_shoulder_pin(name, length=28, shaft_d=6, shoulder_d=10, shoulder_len=4, chamfer_len=1):
    head_length = shoulder_len + chamfer_len
    shaft_length = length - head_length
    head = s3d.extrude(name, s3d.circle(shoulder_d), head_length, both=True)
    head = end_chamfer(head, chamfer_len, "bottom")
    head = s3d.at(head, x=(head_length - length) / 2, ry=90)
    stem = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    stem = end_chamfer(stem, chamfer_len, "top")
    stem = s3d.at(stem, x=head_length / 2, ry=90)
    return s3d.join(head, stem)


def end_chamfer(ob, size, end):
    return s3d.chamfer(ob, size, edges=end, angle=45)
