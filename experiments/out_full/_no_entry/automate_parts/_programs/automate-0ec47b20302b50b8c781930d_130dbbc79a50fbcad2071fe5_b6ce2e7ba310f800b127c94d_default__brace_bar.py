import math

import sand3d as s3d


def brace_bar_alone():
    b0 = brace_bar_body()
    return s3d.assembly("brace_bar_alone", b0)


def brace_bar_body():
    return s3d.group(
        "brace_bar_body",
        s3d.transform(brace_bar("brace_bar"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def brace_bar(name, width=44.45, length=381, height=19.05):
    half_w = width / 2
    half_h = height / 2
    section = s3d.poly(
        [
            (-half_w, -half_h),
            (half_w, -half_h),
            (half_w, half_h),
            (-half_w + half_h, half_h),
            (-half_w, 0),
        ]
    )
    bar = s3d.extrude(name, section, length, both=True)
    bar = s3d.at(bar, z=0, rx=90)
    return bar
