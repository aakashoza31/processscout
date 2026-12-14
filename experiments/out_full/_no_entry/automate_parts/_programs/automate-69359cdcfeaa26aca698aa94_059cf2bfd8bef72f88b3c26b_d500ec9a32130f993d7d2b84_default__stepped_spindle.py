import math

import sand3d as s3d


def stepped_spindle_alone():
    b0 = stepped_spindle_body()
    return s3d.assembly("stepped_spindle_alone", b0)


def stepped_spindle_body():
    return s3d.group(
        "stepped_spindle_body",
        s3d.transform(stepped_spindle("stepped_spindle"), x=0, y=0, z=21.25, rx=0, ry=0, rz=0),
    )


def stepped_spindle(name, body_d=19, body_l=30, stem_d=14, stem_l=12.5, bore_d=4.5):
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l, both=True), z=body_l / 2 - 8.75)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), z=-15)
    part = s3d.join(body, stem)
    s3d.hole(part, bore_d)
    return part
