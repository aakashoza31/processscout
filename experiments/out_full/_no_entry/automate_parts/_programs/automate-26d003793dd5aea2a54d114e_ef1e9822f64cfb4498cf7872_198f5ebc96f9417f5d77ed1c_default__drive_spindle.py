import math

import sand3d as s3d


def drive_spindle_alone():
    b0 = drive_spindle_body()
    return s3d.assembly("drive_spindle_alone", b0)


def drive_spindle_body():
    return s3d.group(
        "drive_spindle_body",
        s3d.transform(drive_spindle("drive_spindle"), x=0, y=0, z=12.75, rx=0, ry=0, rz=0),
    )


def drive_spindle(name, body_d=12, body_h=20, stem_d=8, stem_h=5.5):
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h, both=True), z=2.75)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_h, both=True), z=-10)
    s3d.join(body, stem)
    s3d.hole(body, 2, on=body.face("bottom"), depth=stem_h)
    return body
