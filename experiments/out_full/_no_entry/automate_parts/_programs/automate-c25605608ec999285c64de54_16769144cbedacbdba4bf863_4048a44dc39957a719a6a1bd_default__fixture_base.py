import math

import sand3d as s3d


def fixture_base_alone():
    b0 = fixture_base_body()
    return s3d.assembly("fixture_base_alone", b0)


def fixture_base_body():
    return s3d.group(
        "fixture_base_body",
        s3d.transform(fixture_base("fixture_base"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def fixture_base(name, w=146.05, d=76.2, t=19.05, bore_d=25.4, pitch=41.28, opening=25.4):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=(-pitch, 0))
    square = s3d.at(
        s3d.extrude("square_tool", s3d.rect(opening, opening), t + 2, both=True), x=pitch
    )
    tri_profile = s3d.poly(
        [(0, opening * 0.577), (-opening / 2, -opening * 0.289), (opening / 2, -opening * 0.289)]
    )
    triangle = s3d.at(s3d.extrude("triangle_tool", tri_profile, t + 2, both=True))
    s3d.cut(plate, square, triangle)
    return plate
