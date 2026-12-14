import math

import sand3d as s3d


def center_spool_alone():
    b0 = center_spool_body()
    return s3d.assembly("center_spool_alone", b0)


def center_spool_body():
    return s3d.group(
        "center_spool_body",
        s3d.transform(center_spool("center_spool"), x=0, y=0, z=10.65, rx=0, ry=0, rz=0),
    )


def center_spool(
    name, diameter=44.5, height=21.3, shaft_d=14.35, shaft_length=7, bore_d=12.55, flange_h=7.3
):
    flange = s3d.extrude(name, s3d.circle(diameter), flange_h, both=True)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    upper = s3d.at(s3d.copy(shaft), z=flange_h / 2 + shaft_length / 2)
    lower = s3d.at(shaft, z=-flange_h / 2 - shaft_length / 2)
    s3d.join(flange, upper, lower)
    s3d.hole(flange, bore_d)
    return flange
