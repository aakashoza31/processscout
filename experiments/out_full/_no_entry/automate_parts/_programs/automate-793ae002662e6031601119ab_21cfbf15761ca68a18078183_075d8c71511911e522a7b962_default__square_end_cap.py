import math

import sand3d as s3d


def square_end_cap_alone():
    b0 = square_end_cap_body()
    return s3d.assembly("square_end_cap_alone", b0)


def square_end_cap_body():
    return s3d.group(
        "square_end_cap_body",
        s3d.transform(square_end_cap("square_end_cap"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def square_end_cap(name, width=26, depth=26, height=2, slot_width=1):
    lower_h = height / 2
    upper_h = height - lower_h
    lower = s3d.at(
        s3d.extrude("lower", s3d.rect(width, depth, r=width * 0.19), lower_h, both=True),
        z=-height / 2 + lower_h / 2,
    )
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(width - 4, depth - 4, r=width * 0.17), upper_h, both=True),
        z=height / 2 - upper_h / 2,
    )
    s3d.join(lower, upper)
    slit_length = width / 2 - 1
    slit = s3d.at(
        s3d.extrude("slit", s3d.rect(slit_length, slot_width), upper_h + 0.02, both=True),
        x=-width / 2 + slit_length / 2,
        z=height / 2 - upper_h / 2,
    )
    s3d.cut(lower, slit)
    return lower
