import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def part_c(name, w=113, t=3.1, h=120, wheel_d=39, bore_d=28.66):
    # Measured freeform perimeter in the front-view X,Z plane.
    outline = [
        (16, 60),
        (8, 58),
        (0, 60),
        (-5, 56),
        (-4, 50),
        (1, 42),
        (5, 24),
        (8, 12),
        (7, 8),
        (6, 5),
        (7, 1),
        (4, -4),
        (-2, -9),
        (-11, -13),
        (-28, -17),
        (-38, -19),
        (-41, -16),
        (-45, -19),
        (-46, -23),
        (-54, -29),
        (-56.5, -34),
        (-53, -38),
        (-47, -38),
        (-38, -40),
        (-29, -49),
        (-22, -53),
        (-13, -53),
        (-5, -50),
        (-4, -51),
        (-5, -56),
        (-2, -60),
        (1, -60),
        (4, -57),
        (6, -51),
        (12, -41),
        (17, -36),
        (22, -36),
        (30, -36),
        (38, -33),
        (44, -27),
        (46, -20),
        (45, -12),
        (43, -6),
        (45, -5),
        (51, -6),
        (55, -5),
        (56.5, -2),
        (54, 1),
        (47, 7),
        (43, 12),
        (41, 18),
        (43, 25),
        (42, 32),
        (39, 39),
        (34, 43),
        (27, 48),
        (22, 53),
        (18, 59),
    ]
    plate = s3d.extrude(name, s3d.spline(outline, closed=True), t, both=True)
    wheel_windows(plate, 24.04, 29.46, bore_d, wheel_d, t, 126)
    wheel_windows(plate, 26.44, -16.69, bore_d, wheel_d, t, 18)
    wheel_windows(plate, -16.6, -33.59, bore_d, wheel_d, t, 126)
    # Measured web openings between the circular spoke fields and end lugs.
    windows = [
        [(5, 56), (10, 56), (13, 51), (19, 48), (12, 44), (7, 40)],
        [(12, 12), (20, 10), (28, 11), (26, 7), (18, 0), (13, 1)],
        [(40, 12), (44, 7), (50, 3), (32, 3)],
        [(-6, -11), (5, -10), (0, -23), (-3, -20), (-8, -16)],
        [(7, -21), (11, -28), (16, -33), (9, -42), (5, -51), (4, -42)],
        [(-45, -35), (-35, -27), (-36, -38)],
    ]
    for points in windows:
        s3d.pocket(plate, s3d.poly(points, fillet=1))
    # Mounting pin holes at the rounded boundary lugs.
    for x, z in [
        (0.18, 54.71),
        (16.05, 55.58),
        (52.54, -2.67),
        (-41.38, -20.5),
        (-51.36, -33.66),
        (0.18, -55.5),
        (10, 5),
    ]:
        s3d.hole(plate, 1.8, on=(x, z))
    return s3d.at(plate, rx=90)


def wheel_windows(plate, x, z, d, outer_d, t, start):
    r = d / 2
    window = s3d.poly([(5, 0), s3d.arc(center=(0, 0), r=r, start=-30, end=30)], fillet=3)
    frame = s3d.Frame((x, z, t / 2))
    s3d.pocket(plate, window, depth=t, on=s3d.ring(5, 0, start=start, on=frame))
    s3d.hole(plate, 1.8, on=(x, z))
    s3d.hole(plate, 0.65, on=s3d.ring(10, (d + outer_d) / 4, on=frame))
