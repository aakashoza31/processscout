import math

import sand3d as s3d


def left_handle_plate_alone():
    b0 = left_handle_plate_body()
    return s3d.assembly("left_handle_plate_alone", b0)


def left_handle_plate_body():
    return s3d.group(
        "left_handle_plate_body",
        s3d.transform(left_handle_plate("left_handle_plate"), x=0, y=0, z=46.95, rx=0, ry=0, rz=0),
    )


def left_handle_plate(name, thickness=5, length=175.36, height=93.89, corner=10, bore=8):
    outline = s3d.poly(
        [
            (-length / 2, -9.5),
            (-length / 2 + 2, -21.5),
            (length / 2 - corner, -height / 2),
            s3d.arc(center=(length / 2 - corner, -height / 2 + corner), r=corner, start=-90, end=0),
            (length / 2, 9.3),
            (-45.5, height / 2),
            (-47.2, 42.5),
            (-51.7, 43.8),
            (-67.7, -13),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = window(plate, thickness)
    s3d.hole(plate, bore, on=(76.68, 0.9))
    plate = s3d.transform(plate, rx=90, rz=90)
    return s3d.transform(plate, x=1.768)


def window(plate, thickness):
    profile = s3d.poly([(-42.1, 25.45), (44.8, 2), (46, -22), (-52, -8)], fillet=thickness)
    return s3d.pocket(plate, profile, on=plate.face("top"))
