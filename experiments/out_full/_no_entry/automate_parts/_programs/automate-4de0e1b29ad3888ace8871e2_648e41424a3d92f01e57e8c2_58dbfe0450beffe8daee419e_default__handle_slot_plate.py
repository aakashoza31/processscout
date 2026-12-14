import math

import sand3d as s3d


def handle_slot_plate_alone():
    b0 = handle_slot_plate_body()
    return s3d.assembly("handle_slot_plate_alone", b0)


def handle_slot_plate_body():
    return s3d.group(
        "handle_slot_plate_body",
        s3d.transform(handle_slot_plate("handle_slot_plate"), x=0, y=0, z=44.59, rx=0, ry=0, rz=0),
    )


def handle_slot_plate(name, thickness=10, width=133.2, height=89.17, corner=10, slot_radius=5):
    outline = s3d.poly(
        [
            (-44.07, height / 2),
            (width / 2, 13.22),
            s3d.arc(center=(49.02, -34.59), r=corner, start=8.86, end=-98.86),
            s3d.arc(center=(-56.6, -18.12), r=corner, start=-98.86, end=-198.86),
            (-50.28, 40.65),
            (-45.05, 39.34),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = slot_opening(plate, thickness, slot_radius)
    return s3d.at(plate, rx=90, rz=90)


def slot_opening(plate, thickness, radius):
    outline = s3d.poly(
        [
            (-39.83, 22.36),
            s3d.arc(center=(43.34, -6.12), r=radius, start=74, end=-8.86),
            s3d.arc(center=(40.95, -21.44), r=radius, start=-8.86, end=-98.86),
            s3d.arc(center=(-43.08, -7.07), r=radius, start=-98.86, end=-198.86),
        ]
    )
    return s3d.pocket(plate, outline, depth=thickness, on=plate.face("top"))
