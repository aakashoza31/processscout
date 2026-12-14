import math

import sand3d as s3d


def bottom_cap_alone():
    b0 = bottom_cap_body()
    return s3d.assembly("bottom_cap_alone", b0)


def bottom_cap_body():
    return s3d.group(
        "bottom_cap_body",
        s3d.transform(bottom_cap("bottom_cap"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def bottom_cap(name, d=18, bore_d=5, height=3):
    bevel_h = height - 1
    rim_h = height - bevel_h
    skirt = s3d.at(s3d.cone("skirt", d - 4, bevel_h, d2=d), z=-height / 2)
    rim = s3d.at(s3d.cylinder("rim", d, rim_h), z=height / 2 - rim_h)
    part = s3d.join(skirt, rim)
    s3d.hole(part, bore_d)
    return part
