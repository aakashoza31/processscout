import math

import sand3d as s3d


def fixed_blade_alone():
    b0 = fixed_blade_body()
    return s3d.assembly("fixed_blade_alone", b0)


def fixed_blade_body():
    return s3d.group(
        "fixed_blade_body",
        s3d.transform(fixed_blade("fixed_blade"), x=0, y=0, z=9.79, rx=0, ry=0, rz=0),
    )


def fixed_blade(name, width=102, thickness=3, height=19.59):
    half = width / 2
    top = height / 2
    ledge = top - 4
    profile = s3d.poly(
        [
            (-half, ledge),
            (-half, top - 2),
            (-half + 2, top),
            (half, top),
            (half, ledge),
            (-half + 11, ledge),
            (-half + 9, -top + 3),
            (-half + 7, -top),
            (-half + 4, -top),
            (-half + 1, -top + 3),
        ],
        fillet=1.5,
    )
    blade = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(blade, rx=90)
