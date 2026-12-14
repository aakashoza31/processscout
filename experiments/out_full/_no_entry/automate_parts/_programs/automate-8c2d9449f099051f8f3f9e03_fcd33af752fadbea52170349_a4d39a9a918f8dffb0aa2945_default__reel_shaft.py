import math

import sand3d as s3d


def reel_shaft_alone():
    b0 = reel_shaft_body()
    return s3d.assembly("reel_shaft_alone", b0)


def reel_shaft_body():
    return s3d.group(
        "reel_shaft_body",
        s3d.transform(reel_shaft("reel_shaft"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def reel_shaft(name, length=609.6, diameter=50.8, bore_diameter=47.62):
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(shaft, bore_diameter)
    return s3d.at(shaft, rx=90)
