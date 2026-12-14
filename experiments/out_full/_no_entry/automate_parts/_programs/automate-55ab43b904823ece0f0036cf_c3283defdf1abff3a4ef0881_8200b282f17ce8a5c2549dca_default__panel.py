import math

import sand3d as s3d


def panel_alone():
    b0 = panel_body()
    return s3d.assembly("panel_alone", b0)


def panel_body():
    return s3d.group(
        "panel_body",
        s3d.transform(panel("panel"), x=0, y=0, z=80, rx=0, ry=0, rz=0),
    )


def panel(name, thickness=10, width=80, height=160):
    half_w = width / 2
    half_h = height / 2
    shoulder = height * 0.875 / 2
    outline = [
        (-half_h, -half_w),
        (half_h, -half_w),
        (half_h, 0),
        (shoulder, 0),
        (shoulder, half_w),
        (-shoulder, half_w),
        (-shoulder, 0),
        (-half_h, 0),
    ]
    plate = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    return s3d.at(plate, ry=90)
