import math

import sand3d as s3d


def radial_bearing_alone():
    b0 = radial_bearing_body()
    return s3d.assembly("radial_bearing_alone", b0)


def radial_bearing_body():
    return s3d.group(
        "radial_bearing_body",
        s3d.transform(radial_bearing("radial_bearing"), x=0, y=0, z=13.74, rx=0, ry=0, rz=0),
    )


def radial_bearing(name, diameter=25.4, length=7.92, bore_d=9.53):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, 0.25, edges="top bottom")
    return s3d.at(body, rx=90)
