import math

import sand3d as s3d


def brake_backing_plate_alone():
    b0 = brake_backing_plate_body()
    return s3d.assembly("brake_backing_plate_alone", b0)


def brake_backing_plate_body():
    return s3d.group(
        "brake_backing_plate_body",
        s3d.transform(
            brake_backing_plate("brake_backing_plate"), x=0, y=0, z=77.04, rx=0, ry=0, rz=0
        ),
    )


def brake_backing_plate(name, w=56.42, t=2.5, h=154.08):
    # The outline follows the broad outside arc and the re-entrant inner arc.
    outline = s3d.poly(
        [
            (-25, 65),
            (-20, 77),
            (-13, 77),
            (-2, 68),
            (8, 57),
            (17, 43),
            (23, 27),
            (27, 8),
            (28, -9),
            (24, -27),
            (17, -44),
            (8, -59),
            (-4, -72),
            (-15, -77),
            (-17, -70),
            (-15, -60),
            (-13, -54),
            (-13, -43),
            (-7, -43),
            (-5, -47),
            (-3, -45),
            (-3, -40),
            (-6, -37),
            (-14, -37),
            (-18, -40),
            (-19, -36),
            (-16, -32),
            (-8, -24),
            (-2, -13),
            (1, 0),
            (-1, 12),
            (-5, 28),
            (-10, 40),
            (-17, 47),
            (-23, 51),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, 7, on=[(2.54, 52.08), (16.21, 4.54)])
    s3d.hole(plate, 6.5, on=[(13.52, -20.28), (19.08, -15.24)])
    s3d.hole(plate, 5, on=[(-8.17, -43.95)])
    s3d.hole(plate, 7.5, on=[(8, -37.24)])
    plate = s3d.at(plate, rx=90)
    return plate
