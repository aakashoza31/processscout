import math

import sand3d as s3d


def plunger_housing_alone():
    b0 = plunger_housing_body()
    return s3d.assembly("plunger_housing_alone", b0)


def plunger_housing_body():
    return s3d.group(
        "plunger_housing_body",
        s3d.transform(plunger_housing("plunger_housing"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def plunger_housing(name, diameter=40, height=60):
    r_outer = diameter / 2
    r_lower = 35 / 2
    r_bore = 23 / 2
    r_relief = 24.2 / 2
    r_small = 16.1 / 2
    z_shoulder = height / 2 - 5
    z_bore_end = height / 2 + 27.2
    # Profile heights are expressed about the part centre; revolving places the low end at the base.
    section = [
        (r_small, -29.7),
        (r_lower - 2.5, -30),
        (r_lower, -28),
        (r_lower, -5),
        (r_outer, -4.7),
        (r_outer, 28),
        (r_outer - 2, 30),
        (r_bore + 0.3, 30),
        (r_bore, 29.7),
        (r_bore, 28.5),
        ((r_relief + r_bore) / 2, 28.5),
        ((r_relief + r_bore) / 2, 27.2),
        (r_bore, 27.2),
        (r_bore, -12.8),
        (r_small, -12.8),
        (r_small, -29.7),
    ]
    return s3d.revolve(name, section)
