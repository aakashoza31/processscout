import math

import sand3d as s3d


def shaft_alone():
    b0 = shaft_body()
    return s3d.assembly("shaft_alone", b0)


def shaft_body():
    return s3d.group(
        "shaft_body",
        s3d.transform(shaft("shaft"), x=0, y=0, z=3.33, rx=0, ry=0, rz=0),
    )


def shaft(name, length=125.01, diameter=6.66, bore_d=2):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(body, bore_d, depth=length)
    body = s3d.at(body, rx=90)
    return body
