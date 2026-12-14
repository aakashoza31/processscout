import math

import sand3d as s3d


def shaft_bearing_alone():
    b0 = shaft_bearing_body()
    return s3d.assembly("shaft_bearing_alone", b0)


def shaft_bearing_body():
    return s3d.group(
        "shaft_bearing_body",
        s3d.transform(shaft_bearing("shaft_bearing"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def shaft_bearing(name, d=20, h=10, bore_d=5, bore_depth=5):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d, depth=bore_depth, on=s3d.local(body, z=h / 2))
    return body
