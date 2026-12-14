import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=111, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, width=227, thickness=18.09, height=222, sheet=5, hole_d=3.2):
    a = width / 2
    b = height / 2
    outline = s3d.mirror(
        s3d.poly(
            [
                (-a, 0),
                (-a, 4),
                (-96, 21),
                (-96, 52),
                (-87, 61),
                (-87, 76),
                (-a, 102),
                (-a, 107),
                (-109.5, b),
                (-105.5, b),
                (-64, 70),
                (-43, 70),
                (-2, b),
                (6, b),
                (47.5, 70),
                (64, 70),
                (105.5, b),
                (109.5, b),
                (a, 107),
                (a, 103),
                (75.5, 65),
                (75.5, 42),
                (a, 4),
                (a, 0),
            ]
        ),
        flip="y",
    )
    plate = s3d.extrude(name, outline, sheet, both=True)
    cut_windows(plate, sheet)
    cut_fasteners(plate, hole_d, width, height)
    cut_keyways(plate, sheet)
    plate = s3d.at(plate, rx=90, y=(thickness - sheet) / 2)
    boss = s3d.at(
        s3d.cylinder("rear pin", 10, thickness - sheet),
        rx=90,
        x=-102,
        y=(thickness / 2 - sheet),
        z=0,
    )
    return s3d.join(plate, boss)


def cut_windows(plate, sheet):
    top = s3d.extrude(
        "upper aperture",
        s3d.poly(
            [
                (-34.5, 61),
                (-1, 95),
                (6, 95),
                (38.5, 63),
                (38.5, 44),
                (22, 28),
                (-18, 28),
                (-34.5, 44),
            ]
        ),
        sheet * 2,
        both=True,
    )
    bottom = s3d.transform(s3d.copy(top), mirror="y")
    left = s3d.extrude(
        "left aperture",
        s3d.poly(
            [
                (-76, 4),
                (-52.5, 28),
                (-36, 28),
                (-15.5, 8),
                (-15.5, -8),
                (-36, -28),
                (-52.5, -28),
                (-76, -4),
            ]
        ),
        sheet * 2,
        both=True,
    )
    right = s3d.extrude(
        "right aperture",
        s3d.poly(
            [
                (20, 8),
                (47.5, 35.5),
                (64, 35.5),
                (74, 25),
                (74, -25),
                (64, -35.5),
                (47.5, -35.5),
                (20, -8),
            ]
        ),
        sheet * 2,
        both=True,
    )
    return s3d.cut(plate, top, bottom, left, right)


def cut_fasteners(plate, d, width, height):
    s3d.hole(plate, d, on=s3d.grid(2, 2, width - 12, height - 12))
    s3d.hole(plate, d, on=s3d.grid(1, 2, 0, height - 12).move(x=2.5))
    s3d.hole(plate, d, on=s3d.grid(2, 1, width - 12, 0))
    s3d.hole(plate, d, on=s3d.grid(1, 3, 0, 19).move(x=3))
    s3d.hole(plate, d, on=s3d.grid(2, 2, 20, 20).move(x=-81, y=35))
    s3d.hole(plate, d, on=s3d.grid(2, 2, 20, 20).move(x=-81, y=-35))
    s3d.hole(plate, d, on=s3d.grid(2, 1, 20, 0).move(x=89))
    s3d.hole(plate, d, on=s3d.grid(1, 2, 0, 10).move(x=-78, y=60))
    return plate


def cut_keyways(plate, sheet):
    tool = s3d.extrude("keyway", s3d.rect(9, 20), sheet * 2, both=True)
    cap = s3d.at(
        s3d.extrude("ends", s3d.slot(17, 6), sheet * 2, both=True), on=s3d.grid(1, 2, 0, 20)
    )
    s3d.join(tool, cap)
    twin = s3d.at(s3d.copy(tool), x=-81, y=-35)
    s3d.at(tool, x=-81, y=35)
    other = s3d.at(s3d.extrude("right keyway", s3d.rect(11, 24), sheet * 2, both=True), x=89)
    return s3d.cut(plate, tool, twin, other)
