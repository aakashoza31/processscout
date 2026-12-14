import math

import sand3d as s3d


def bearing_axle_alone():
    b0 = bearing_axle_body()
    return s3d.assembly("bearing_axle_alone", b0)


def bearing_axle_body():
    return s3d.group(
        "bearing_axle_body",
        s3d.transform(bearing_axle("bearing_axle"), x=0, y=0, z=29.25, rx=0, ry=0, rz=0),
    )


def bearing_axle(
    name,
    shaft_d=8,
    shaft_l=50,
    collar_d=12,
    collar_l=8,
    marking_size=7,
    marking_h=0.5,
    axis_x=-0.13,
    axis_y=-0.87,
):
    bottom = -(shaft_l + collar_l + marking_h) / 2
    axle = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True),
        x=axis_x,
        y=axis_y,
        z=bottom + shaft_l / 2,
    )
    collar = s3d.at(
        s3d.extrude(name + "_collar", s3d.circle(collar_d), collar_l, both=True),
        x=axis_x,
        y=axis_y,
        z=bottom + shaft_l + collar_l / 2,
    )
    marking = raised_marking(
        name + "_marking",
        marking_size,
        marking_h,
        bottom + shaft_l + collar_l,
        collar_d / 2 - marking_size / 4,
    )
    return s3d.join(axle, collar, marking)


def raised_marking(name, size, height, z, y):
    return s3d.at(s3d.extrude(name, s3d.text("850", size), height), y=y, z=z)
