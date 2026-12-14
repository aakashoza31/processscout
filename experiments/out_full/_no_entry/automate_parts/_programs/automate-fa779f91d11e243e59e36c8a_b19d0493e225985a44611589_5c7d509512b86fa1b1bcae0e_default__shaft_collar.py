import math

import sand3d as s3d


def shaft_collar_alone():
    b0 = shaft_collar_body()
    return s3d.assembly("shaft_collar_alone", b0)


def shaft_collar_body():
    return s3d.group(
        "shaft_collar_body",
        s3d.transform(shaft_collar("shaft_collar"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def shaft_collar(name, body_d=14, body_l=8, flange_d=16, flange_t=1, bore_d=8):
    body = s3d.extrude("body", s3d.circle(body_d), body_l, both=True)
    s3d.hole(body, bore_d)
    flange = s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True)
    s3d.hole(flange, bore_d)
    body = s3d.at(body, rx=90, y=-0.5)
    flange = s3d.at(flange, rx=90, y=4)
    collar = s3d.join(body, flange)
    return collar
