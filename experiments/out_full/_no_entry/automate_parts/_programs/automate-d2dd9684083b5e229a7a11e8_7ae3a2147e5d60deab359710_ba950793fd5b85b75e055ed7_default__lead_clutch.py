import math

import sand3d as s3d


def lead_clutch_alone():
    b0 = lead_clutch_body()
    return s3d.assembly("lead_clutch_alone", b0)


def lead_clutch_body():
    return s3d.group(
        "lead_clutch_body",
        s3d.transform(lead_clutch("lead_clutch"), x=0, y=0, z=11.4, rx=0, ry=0, rz=0),
    )


def lead_clutch(name, body_d=7, shoulder_d=7.96, lower_h=14.8, upper_h=8):
    lower = s3d.at(s3d.extrude("lower", s3d.circle(body_d), lower_h, both=True), z=-4)
    upper = s3d.at(s3d.extrude("upper", s3d.circle(shoulder_d), upper_h, both=True), z=7.4)
    return s3d.join(lower, upper)
