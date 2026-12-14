import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=47.62, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, width=30.48, length=406.4, height=95.25):
    half_h = height / 2
    top = half_h
    underside = -3.18
    tab_end = -length / 2 + 44.45
    tip_top = length / 2 - 47.625
    outline = s3d.poly(
        [
            (-length / 2, -half_h),
            (-length / 2, top),
            (tip_top, top),
            (length / 2, underside),
            (tab_end, underside),
            (tab_end, -half_h),
        ]
    )
    part = s3d.extrude(name, outline, width, both=True)
    part = s3d.at(part, rx=90, rz=90)
    return part
