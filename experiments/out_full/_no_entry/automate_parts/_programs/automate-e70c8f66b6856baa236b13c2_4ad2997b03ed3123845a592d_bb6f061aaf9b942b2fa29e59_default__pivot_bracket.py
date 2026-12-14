import math

import sand3d as s3d


def pivot_bracket_alone():
    b0 = pivot_bracket_body()
    return s3d.assembly("pivot_bracket_alone", b0)


def pivot_bracket_body():
    return s3d.group(
        "pivot_bracket_body",
        s3d.transform(pivot_bracket("pivot_bracket"), x=0, y=0, z=31, rx=0, ry=0, rz=0),
    )


def pivot_bracket(name, width=127, depth=20, height=62, pivot_d=20, mount_d=10):
    base_h = 14
    radius = 28.7
    pivot_z = 2.3
    bottom = -height / 2
    shoulder = -17
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, shoulder),
            (radius, shoulder),
            (radius, pivot_z),
            s3d.arc((0, pivot_z), radius, 0, 180),
            (-radius, shoulder),
            (-width / 2, shoulder),
        ]
    )
    part = s3d.extrude(name, profile, depth, both=True)
    part = s3d.at(part, rx=90)
    s3d.hole(part, pivot_d, on=s3d.Frame((0, 0, pivot_z), normal=(0, 1, 0)))
    s3d.hole(part, mount_d, on=s3d.grid(2, 1, 95).move(z=bottom))
    return part
