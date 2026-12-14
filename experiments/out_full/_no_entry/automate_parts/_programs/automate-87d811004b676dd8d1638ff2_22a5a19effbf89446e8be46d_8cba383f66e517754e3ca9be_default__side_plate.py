import math

import sand3d as s3d


def side_plate_alone():
    b0 = side_plate_body()
    return s3d.assembly("side_plate_alone", b0)


def side_plate_body():
    return s3d.group(
        "side_plate_body",
        s3d.transform(side_plate("side_plate"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def side_plate(name, thickness=6.35, width=50.8, height=101.6, bore_d=12.7):
    rise = width / 3**0.5
    low = rise
    high = height - rise
    outline = s3d.poly(
        [
            (-width / 2, low - height / 2),
            (-width / 2, high - height / 2),
            (width / 2, height / 2),
            (width / 2, -height / 2),
        ]
    )
    plate = s3d.extrude(
        name, outline, thickness, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    )
    s3d.hole(plate, bore_d, on=s3d.Frame(origin=(0, -12.7, -0.01), normal=(1, 0, 0), up=(0, 0, 1)))
    return plate
