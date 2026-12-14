import math

import sand3d as s3d


def linear_bearing_alone():
    b0 = linear_bearing_body()
    return s3d.assembly("linear_bearing_alone", b0)


def linear_bearing_body():
    return s3d.group(
        "linear_bearing_body",
        s3d.transform(linear_bearing("linear_bearing"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def linear_bearing(name, w=25, d=25, length=45, bore_d=8, shaft_d=15, shaft_length=40):
    flange_t = 5
    flange = s3d.extrude(name, s3d.rect(w, d, r=4), flange_t)
    flange = s3d.at(flange, z=-22.5)
    tube = s3d.extrude("tube", s3d.circle(shaft_d), shaft_length)
    tube = s3d.at(tube, z=-17.5)
    s3d.join(flange, tube)
    s3d.hole(flange, bore_d)
    return flange
