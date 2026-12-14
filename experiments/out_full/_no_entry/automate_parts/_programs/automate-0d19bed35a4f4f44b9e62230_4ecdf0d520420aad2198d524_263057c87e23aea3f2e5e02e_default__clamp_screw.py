import math

import sand3d as s3d


def clamp_screw_alone():
    b0 = clamp_screw_body()
    return s3d.assembly("clamp_screw_alone", b0)


def clamp_screw_body():
    return s3d.group(
        "clamp_screw_body",
        s3d.transform(clamp_screw("clamp_screw"), x=0, y=0, z=5.08, rx=0, ry=0, rz=0),
    )


def clamp_screw(name, length=170.44, shaft_d=8, eye_w=20.44, eye_h=10.15, eye_len=10):
    shaft_len = length - eye_len
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_len, both=True)
    shaft = s3d.at(shaft, rx=90, y=-eye_len / 2)
    eye = s3d.extrude("eye", s3d.ellipse(eye_w, eye_h), eye_len, both=True)
    eye = s3d.at(eye, rx=90, y=length / 2 - eye_len / 2)
    eye = s3d.hole(
        eye, 5, depth=20, on=s3d.Frame((0, length / 2 - eye_len / 2, 0), normal=(1, 0, 0))
    )
    return s3d.join(shaft, eye)
