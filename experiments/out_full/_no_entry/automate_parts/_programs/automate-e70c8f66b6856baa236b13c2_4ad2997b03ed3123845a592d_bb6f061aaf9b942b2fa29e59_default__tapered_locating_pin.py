import math

import sand3d as s3d


def tapered_locating_pin_alone():
    b0 = tapered_locating_pin_body()
    return s3d.assembly("tapered_locating_pin_alone", b0)


def tapered_locating_pin_body():
    return s3d.group(
        "tapered_locating_pin_body",
        s3d.transform(
            tapered_locating_pin("tapered_locating_pin"), x=0, y=0, z=20, rx=0, ry=0, rz=0
        ),
    )


def tapered_locating_pin(name, shaft_d=10, shaft_length=34.34, cone_d=20, cone_length=5.66):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, z=2.83)
    taper = s3d.at(s3d.cone("taper", cone_d, cone_length, d2=shaft_d), z=-20)
    s3d.join(shaft, taper)
    return shaft
