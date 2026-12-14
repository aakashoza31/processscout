import math

import sand3d as s3d


def pivot_spacer_alone():
    b0 = pivot_spacer_body()
    return s3d.assembly("pivot_spacer_alone", b0)


def pivot_spacer_body():
    return s3d.group(
        "pivot_spacer_body",
        s3d.transform(pivot_spacer("pivot_spacer"), x=0, y=0, z=4.05, rx=0, ry=0, rz=0),
    )


def pivot_spacer(name, length=20, width=16.02, height=8.11, slope=12, bevel=1, end_lean=0.35):
    rise = math.tan(math.radians(slope))
    section = s3d.poly(
        [
            (-(height / 2 - width * rise), -width / 2),
            (-height / 2, width / 2),
            (-(-height / 2 + (width - bevel - end_lean) * rise), width / 2 - end_lean),
            (height / 2, -width / 2 + bevel),
            (height / 2 - bevel * math.tan(math.radians(45 - slope)), -width / 2),
        ]
    )
    part = s3d.extrude(name, section, length, both=True)
    return s3d.at(part, ry=90)
