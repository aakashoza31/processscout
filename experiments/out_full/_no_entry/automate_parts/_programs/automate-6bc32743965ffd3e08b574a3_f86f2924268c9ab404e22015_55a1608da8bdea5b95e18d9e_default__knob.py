import math

import sand3d as s3d


def knob_alone():
    b0 = knob_body()
    return s3d.assembly("knob_alone", b0)


def knob_body():
    return s3d.group(
        "knob_body",
        s3d.transform(knob("knob"), x=0, y=0, z=18.5, rx=0, ry=0, rz=0),
    )


def knob(name, d=37, length=26, bore_d=12, small_d=2.5, depth=3.5, pitch_r=15.5):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)
    s3d.hole(body, bore_d, on=s3d.Frame((0, length / 2, 7), normal=(0, 1, 0)))
    front = s3d.Frame((0, -length / 2 + 1.75, 0), normal=(0, 1, 0))
    s3d.hole(body, small_d, depth=depth, on=s3d.ring(4, pitch_r, on=front))
    return body
