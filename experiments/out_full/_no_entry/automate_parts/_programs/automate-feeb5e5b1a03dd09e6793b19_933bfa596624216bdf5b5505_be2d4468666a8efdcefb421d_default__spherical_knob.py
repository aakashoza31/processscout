import math

import sand3d as s3d


def spherical_knob_alone():
    b0 = spherical_knob_body()
    return s3d.assembly("spherical_knob_alone", b0)


def spherical_knob_body():
    return s3d.group(
        "spherical_knob_body",
        s3d.transform(spherical_knob("spherical_knob"), x=0, y=0, z=25.82, rx=0, ry=0, rz=0),
    )


def spherical_knob(name, diameter=52.02, bore_d=6.35):
    ball = s3d.at(s3d.sphere(name, diameter), z=-diameter / 2)
    return s3d.hole(ball, bore_d)
