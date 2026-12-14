import math

import sand3d as s3d


def letter_mounting_plate_alone():
    b0 = letter_mounting_plate_body()
    return s3d.assembly("letter_mounting_plate_alone", b0)


def letter_mounting_plate_body():
    return s3d.group(
        "letter_mounting_plate_body",
        s3d.transform(
            letter_mounting_plate("letter_mounting_plate"), x=0, y=0, z=1.72, rx=0, ry=0, rz=0
        ),
    )


def letter_mounting_plate(
    name, width=91.95, depth=31.75, thickness=3.43, sheet=3.17, tab_d=3.67, main_width=88.9
):
    left = -width / 2
    tab_x = (width - tab_d) / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(main_width, depth), sheet, both=True),
        x=left + main_width / 2,
        z=(sheet - thickness) / 2,
    )
    tab = s3d.at(s3d.extrude("mounting ear", s3d.circle(tab_d), thickness, both=True), x=tab_x)
    s3d.join(plate, tab)
    s3d.hole(plate, 2.54, on=(tab_x, 0))
    stencil(plate, thickness)
    return plate


def stencil(plate, thickness):
    # Measured corners of the straight-sided M, i, k, y and l stencil openings.
    # Curved bowls and the dot are drilled separately below.
    letter_outlines = [
        [
            (-44.38, -14.3),
            (-41.85, -14.3),
            (-41.85, 7.6),
            (-36.3, -6.0),
            (-33.25, -6.0),
            (-29.89, 7.6),
            (-29.89, -14.3),
            (-27.35, -14.3),
            (-27.35, 12.7),
            (-31.4, 12.7),
            (-35.8, -1.1),
            (-41.85, 12.7),
            (-44.38, 12.7),
        ],
        [(-24.68, -14.3), (-22.14, -14.3), (-22.14, -1.68), (-24.68, -1.68)],
        [
            (-19.68, -14.3),
            (-17.14, -14.3),
            (-17.14, -7.4),
            (-13.65, -14.3),
            (-10.9, -14.3),
            (-15.35, -0.75),
            (-11.0, 5.55),
            (-13.8, 5.55),
            (-17.14, 1.7),
            (-17.14, 11.1),
            (-19.68, 11.1),
        ],
        [
            (4.4, -3.21),
            (8.5, -3.21),
            (12.0, -11.1),
            (15.5, -3.21),
            (19.5, -3.21),
            (13.4, -15.88),
            (10.8, -15.88),
        ],
        [(20.5, -14.3), (23.04, -14.3), (23.04, 12.7), (20.5, 12.7)],
    ]
    for outline in letter_outlines:
        tool = s3d.extrude("stencil", s3d.poly(outline), thickness * 2, both=True)
        s3d.cut(plate, tool)
    s3d.hole(plate, 2.54, on=(-23.52, 1.27))
    s3d.hole(plate, 12.1, on=(-4.41, -7.76))
    s3d.hole(plate, 11.67, on=(31.48, -8.34))
