import math

import sand3d as s3d


def side_plate_alone():
    b0 = side_plate_body()
    return s3d.assembly("side_plate_alone", b0)


def side_plate_body():
    return s3d.group(
        "side_plate_body",
        s3d.transform(side_plate("side_plate"), x=0, y=0, z=42.11, rx=0, ry=0, rz=0),
    )


def side_plate(name, thickness=6.35, length=127, height=84.22, hole_d=6.35, shaft_d=10.16):
    r = thickness / 2
    profile = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, height / 2 - r),
            (length / 2 - r, height / 2),
            (-length / 2, -height / 2),
        ]
    )
    plate = s3d.extrude(
        name, profile, thickness, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    )
    holes = [
        s3d.Frame((0, y, z), normal=(1, 0, 0))
        for y, z in ((50.8, 8.69), (50.8, -16.71), (43.18, 21.39), (-12.7, -16.71))
    ]
    s3d.hole(plate, hole_d, on=holes)
    s3d.hole(plate, shaft_d, on=s3d.Frame((0, 58.42, 37.03), normal=(1, 0, 0)))
    return plate
