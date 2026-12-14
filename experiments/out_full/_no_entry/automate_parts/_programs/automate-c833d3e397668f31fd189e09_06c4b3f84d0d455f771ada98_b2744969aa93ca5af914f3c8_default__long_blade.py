import math

import sand3d as s3d


def long_blade_alone():
    b0 = long_blade_body()
    return s3d.assembly("long_blade_alone", b0)


def long_blade_body():
    return s3d.group(
        "long_blade_body",
        s3d.transform(long_blade("long_blade"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def long_blade(name, length=120, width=20, thickness=10, bore_d=10):
    half = length / 2
    outline = s3d.poly(
        [
            (-half, 0),
            (-half * 0.82, -width * 0.16),
            (-half * 0.5, -width * 0.38),
            (0, -width / 2),
            (half * 0.5, -width * 0.38),
            (half * 0.82, -width * 0.16),
            (half, 0),
            (half * 0.82, width * 0.16),
            (half * 0.5, width * 0.38),
            (0, width / 2),
            (-half * 0.5, width * 0.38),
            (-half * 0.82, width * 0.16),
        ]
    )
    blade = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(blade, bore_d)
    return blade
