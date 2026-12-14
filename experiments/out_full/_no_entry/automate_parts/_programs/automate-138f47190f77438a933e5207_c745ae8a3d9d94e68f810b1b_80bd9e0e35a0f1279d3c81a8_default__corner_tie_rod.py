import math

import sand3d as s3d


def corner_tie_rod_alone():
    b0 = corner_tie_rod_body()
    return s3d.assembly("corner_tie_rod_alone", b0)


def corner_tie_rod_body():
    return s3d.group(
        "corner_tie_rod_body",
        s3d.transform(corner_tie_rod("corner_tie_rod"), x=0, y=0, z=10.82, rx=0, ry=0, rz=0),
    )


def corner_tie_rod(name, shaft_d=8, length=208, spacing=12):
    radius = spacing / 2
    half = length / 2
    path = [
        (0, -half, -radius),
        (0, half, -radius),
        (0, half + radius, 0),
        (0, half, radius),
        (0, -half, radius),
        (0, -half - radius, 0),
    ]
    return s3d.wire(name, path, shaft_d, closed=True, fillet=radius)
