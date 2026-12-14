import math

import sand3d as s3d


def output_shaft_alone():
    b0 = output_shaft_body()
    return s3d.assembly("output_shaft_alone", b0)


def output_shaft_body():
    return s3d.group(
        "output_shaft_body",
        s3d.transform(output_shaft("output_shaft"), x=0, y=0, z=34.5, rx=0, ry=0, rz=0),
    )


def output_shaft(name, body_d=14, body_l=64, flange_d=20, flange_l=5, bore_d=4.5):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_l, both=True), z=-32)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(body_d), body_l, both=True), z=2.5)
    s3d.join(flange, shaft)
    s3d.hole(flange, bore_d)
    return flange
