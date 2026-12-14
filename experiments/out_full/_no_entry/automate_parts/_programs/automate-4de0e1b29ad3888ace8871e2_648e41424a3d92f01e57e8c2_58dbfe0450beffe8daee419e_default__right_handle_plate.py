import math

import sand3d as s3d


def right_handle_plate_alone():
    b0 = right_handle_plate_body()
    return s3d.assembly("right_handle_plate_alone", b0)


def right_handle_plate_body():
    return s3d.group(
        "right_handle_plate_body",
        s3d.transform(
            right_handle_plate("right_handle_plate"), x=0, y=0, z=46.95, rx=0, ry=0, rz=0
        ),
    )


def right_handle_plate(name, thickness=5, length=175.36, height=93.89, corner=10, bore_d=8):
    end = length / 2
    bottom = -height / 2
    outline = s3d.poly(
        [
            (-end, -10),
            (-end + 2, -22),
            (end - corner, bottom),
            s3d.arc(center=(end - corner, bottom + corner), r=corner, start=270, end=360),
            (end, 9.5),
            (-45.68, height / 2),
            (-47, 42.7),
            (-52, 44),
            (-68, -13),
        ]
    )
    plate = s3d.extrude(name, outline, thickness)
    plate = handle_opening(plate, thickness)
    plate = s3d.hole(plate, bore_d, on=(end - corner - 1, 0.9))
    return s3d.at(plate, on=s3d.Frame(origin=(-4.268, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))


def handle_opening(plate, thickness):
    profile = s3d.poly(
        [
            (-41.57, 25.14),
            (43.2, 1.26),
            s3d.tangent_arc((46.5, -3.7)),
            (44, -19.7),
            s3d.tangent_arc((39.5, -23.9)),
            (-45.7, -9.9),
            s3d.tangent_arc((-49.8, -4.9)),
        ]
    )
    return s3d.pocket(plate, profile, depth=thickness, on=plate.face("top"))
