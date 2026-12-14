import math

import sand3d as s3d


def short_blade_alone():
    b0 = short_blade_body()
    return s3d.assembly("short_blade_alone", b0)


def short_blade_body():
    return s3d.group(
        "short_blade_body",
        s3d.transform(short_blade("short_blade"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def short_blade(name, length=80, width=20, thickness=5, bore=10):
    outline = s3d.spline(
        [
            (-length / 2, 0),
            (-length * 0.34, width * 0.28),
            (-length * 0.16, width * 0.43),
            (0, width / 2),
            (length * 0.16, width * 0.43),
            (length * 0.34, width * 0.28),
            (length / 2, 0),
            (length * 0.34, -width * 0.28),
            (length * 0.16, -width * 0.43),
            (0, -width / 2),
            (-length * 0.16, -width * 0.43),
            (-length * 0.34, -width * 0.28),
        ],
        closed=True,
    )
    blade = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(blade, bore)
    return blade
