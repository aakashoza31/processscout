import math

import sand3d as s3d


def linear_bearing_alone():
    b0 = linear_bearing_body()
    return s3d.assembly("linear_bearing_alone", b0)


def linear_bearing_body():
    return s3d.group(
        "linear_bearing_body",
        s3d.transform(linear_bearing("linear_bearing"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def linear_bearing(name, d=100, h=100, bore_d=33, bore_r=25):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), h), z=-h / 2)
    s3d.hole(body, bore_d, on=s3d.ring(4, bore_r))
    s3d.chamfer(body, 5, edges="top bottom", angle=45)
    return body
