import math

import sand3d as s3d


def drive_shaft_alone():
    b0 = drive_shaft_body()
    return s3d.assembly("drive_shaft_alone", b0)


def drive_shaft_body():
    return s3d.group(
        "drive_shaft_body",
        s3d.transform(drive_shaft("drive_shaft"), x=0, y=0, z=8.94, rx=0, ry=0, rz=0),
    )


def drive_shaft(
    name,
    length=93.6,
    body_d=17.88,
    rear_d=14.07,
    collar_d=13.89,
    mid_d=11.91,
    small_d=10.01,
    taper_tip_d=8.26,
    tip_d=5.99,
    rear_l=12.27,
    flange_l=5.64,
    collar_l=5.08,
    mid_l=20.32,
    small_l=15.24,
    tip_l=14.88,
    neck_l=6.83,
    flat_y=7.51,
    flange_lip=0.89,
):
    a = -length / 2
    b = a + rear_l
    c = b + flange_l
    d = c + collar_l
    e = d + mid_l
    f = e + neck_l
    g = f + small_l
    h = length / 2 - tip_l
    end = length / 2
    profile = s3d.poly(
        [
            (0, a),
            (rear_d / 2, a),
            (rear_d / 2, b),
            (body_d / 2, b),
            (body_d / 2, c),
            (collar_d / 2, c),
            (collar_d / 2, d),
            (mid_d / 2, d),
            (mid_d / 2, e),
            (small_d / 2, f),
            (small_d / 2, g),
            (taper_tip_d / 2, h),
            (tip_d / 2, h),
            (tip_d / 2, end),
            (0, end),
        ]
    )
    shaft = s3d.at(s3d.revolve(name, profile), ry=90)
    return flange_flats(shaft, b + flange_lip, c, flat_y, body_d)


def flange_flats(shaft, start, end, offset, diameter):
    tool = s3d.at(
        s3d.extrude("flat", s3d.rect(end - start, diameter), diameter, both=True),
        x=(start + end) / 2,
        y=offset + diameter / 2,
    )
    opposite = s3d.transform(s3d.copy(tool), mirror="y")
    return s3d.cut(shaft, tool, opposite)
