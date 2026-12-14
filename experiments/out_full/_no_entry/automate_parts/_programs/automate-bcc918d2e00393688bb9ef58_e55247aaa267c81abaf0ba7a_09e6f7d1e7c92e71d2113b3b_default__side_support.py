import math

import sand3d as s3d


def side_support_alone():
    b0 = side_support_body()
    return s3d.assembly("side_support_alone", b0)


def side_support_body():
    return s3d.group(
        "side_support_body",
        s3d.transform(side_support("side_support"), x=0, y=0, z=42.11, rx=0, ry=0, rz=0),
    )


def side_support(name, t=6.35, length=127, height=84.22, hole_d=6.35, shaft_d=10.16):
    profile = s3d.poly(
        [(height / 2, -length / 2), (-height / 2, -length / 2), (height / 2, length / 2)]
    )
    plate = s3d.at(s3d.extrude(name, profile, t, both=True), ry=90)
    face = plate.face("+X")
    points = [(-50.8, 8.69), (-43.18, 21.39), (-50.8, -16.71), (12.7, -16.71)]
    s3d.hole(plate, hole_d, on=[face.move(x=y, y=z) for y, z in points])
    return plate
