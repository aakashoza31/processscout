import math

import sand3d as s3d


def saddle_bracket_alone():
    b0 = saddle_bracket_body()
    return s3d.assembly("saddle_bracket_alone", b0)


def saddle_bracket_body():
    return s3d.group(
        "saddle_bracket_body",
        s3d.transform(saddle_bracket("saddle_bracket"), x=0, y=0, z=17.46, rx=0, ry=0, rz=0),
    )


def saddle_bracket(
    name,
    w=82.55,
    d=88.9,
    h=34.93,
    t=3.175,
    bore_d=50.8,
    saddle_z=23.81,
    small_d=6.35,
    large_d=9.525,
    hole_x=28.575,
    hole_y=25.4,
    large_x=31.75,
):
    part = bent_channel(name, w, d, h, t)
    part = saddle_bore(part, bore_d, saddle_z, d)
    part = mounting_holes(part, small_d, large_d, hole_x, hole_y, large_x, h)
    return part


def bent_channel(name, w, d, h, t):
    a = d / 2
    b = -h / 2
    top = h / 2
    outline = s3d.poly(
        [
            (-a, top),
            (-a, b + t),
            s3d.arc(center=(-a + t, b + t), r=t, start=180, end=270),
            (a - t, b),
            s3d.arc(center=(a - t, b + t), r=t, start=270, end=360),
            (a, top),
            (a - t, top),
            (a - t, b + 2 * t),
            s3d.arc(center=(a - 2 * t, b + 2 * t), r=t, start=0, end=-90),
            (-a + 2 * t, b + t),
            s3d.arc(center=(-a + 2 * t, b + 2 * t), r=t, start=270, end=180),
            (-a + t, top),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)


def saddle_bore(part, diameter, elevation, depth):
    frame = s3d.Frame((0, -depth / 2, elevation), normal=(0, -1, 0))
    return s3d.hole(part, diameter, on=frame)


def mounting_holes(part, small_d, large_d, x, y, large_x, h):
    frame = s3d.Frame((0, 0, h / 2))
    part = s3d.hole(part, small_d, on=s3d.grid(2, 2, 2 * x, 2 * y, on=frame))
    return s3d.hole(part, large_d, on=s3d.grid(2, 1, 2 * large_x, on=frame))
