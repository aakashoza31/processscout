import math

import sand3d as s3d


def loop_bracket_alone():
    b0 = loop_bracket_body()
    return s3d.assembly("loop_bracket_alone", b0)


def loop_bracket_body():
    return s3d.group(
        "loop_bracket_body",
        s3d.transform(loop_bracket("loop_bracket"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def loop_bracket(
    name,
    w=14,
    d=5,
    h=30,
    outer_r=4,
    opening_w=8.1,
    inner_r=3,
    opening_top=12.25,
    opening_bottom=-6.12,
    bore_d=2.9,
    bore_y=-0.05,
    bore_z=-12,
):
    outline = crowned_outline(w, -h / 2, h / 2, outer_r)
    part = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    loop_opening(part, opening_w, opening_bottom, opening_top, inner_r, d)
    cross_bore(part, w, bore_d, bore_y, bore_z)
    return part


def crowned_outline(w, bottom, top, r):
    return s3d.poly(
        [
            (-w / 2, bottom),
            (w / 2, bottom),
            (w / 2, top - r),
            s3d.arc(center=(w / 2 - r, top - r), r=r, start=0, end=90),
            (-w / 2 + r, top),
            s3d.arc(center=(-w / 2 + r, top - r), r=r, start=90, end=180),
        ]
    )


def loop_opening(part, w, bottom, top, r, depth):
    profile = crowned_outline(w, bottom, top, r)
    return s3d.pocket(part, profile, depth=depth, on=s3d.Frame((0, -depth / 2, 0), (0, -1, 0)))


def cross_bore(part, width, diameter, y, z):
    return s3d.hole(part, diameter, on=s3d.Frame((-width / 2, y, z), (-1, 0, 0)), depth=width)
