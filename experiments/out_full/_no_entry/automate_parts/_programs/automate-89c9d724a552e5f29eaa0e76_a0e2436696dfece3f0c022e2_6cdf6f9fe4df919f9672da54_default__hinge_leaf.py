import math

import sand3d as s3d


def hinge_leaf_alone():
    b0 = hinge_leaf_body()
    return s3d.assembly("hinge_leaf_alone", b0)


def hinge_leaf_body():
    return s3d.group(
        "hinge_leaf_body",
        s3d.transform(hinge_leaf("hinge_leaf"), x=0, y=0, z=22.32, rx=0, ry=0, rz=0),
    )


def hinge_leaf(name):
    profile = s3d.poly(
        [
            (-25, 20),
            (-22, 22.325),
            (22, 22.325),
            (25, 19.325),
            (25, -7),
            (22, -15),
            (15, -21),
            (8, -22.325),
            (1, -20),
            (-25, 10),
        ]
    )
    plate = s3d.transform(s3d.extrude(name, profile, 1.5, both=True), rx=90, rz=90)
    s3d.hole(plate, 5, on=s3d.Frame((0, 12, -9.33), normal=(1, 0, 0)))
    s3d.hole(
        plate,
        4,
        on=[
            s3d.Frame((0, 15, 16.32), normal=(1, 0, 0)),
            s3d.Frame((0, -19, 16.32), normal=(1, 0, 0)),
        ],
        csk=(7, 90),
    )
    return plate
