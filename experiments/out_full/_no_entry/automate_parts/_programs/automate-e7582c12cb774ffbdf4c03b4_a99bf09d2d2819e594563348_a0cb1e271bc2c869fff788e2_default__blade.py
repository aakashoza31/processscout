import math

import sand3d as s3d


def blade_alone():
    b0 = blade_body()
    return s3d.assembly("blade_alone", b0)


def blade_body():
    return s3d.group(
        "blade_body",
        s3d.transform(blade("blade"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def blade(name, length=250, thickness=1.5, height=40):
    profile = s3d.poly(
        [
            (-length / 2, -height / 2),
            (-length / 2, height * 0.10),
            (-length / 2 + 8, height / 2),
            (length * 0.28, height / 2),
            (length / 2, height * 0.20),
            (length * 0.26, -height / 2),
            (length * 0.04, -height / 2),
            (length * 0.02, -height * 0.38),
            (length * 0.00, -height / 2),
            (-length * 0.36, -height / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(plate, 4.5, on=s3d.grid(2, 1, length * 0.20).move(y=0))
    return plate
