import math

import sand3d as s3d


def comb_alone():
    b0 = comb_body()
    return s3d.assembly("comb_alone", b0)


def comb_body():
    return s3d.group(
        "comb_body",
        s3d.transform(comb("comb"), x=0, y=0, z=67.46, rx=0, ry=0, rz=0),
    )


def comb(name, pitch=12.7, tooth_d=6.35, tooth_l=11.18, depth=12.7, end_r=9.525, edge_r=0.76):
    count = 11
    cx = -3.44
    half_span = (count - 1) * pitch / 2
    end_c = half_span - pitch / 2
    profile = s3d.poly(
        [
            (cx, -end_c - end_r),
            s3d.arc(center=(cx, -end_c), r=end_r, start=270, end=360),
            (cx + end_r, end_c),
            s3d.arc(center=(cx, end_c), r=end_r, start=0, end=90),
        ]
    )
    spine = s3d.extrude(name, profile, depth / 2)
    spine = s3d.at(spine, rx=90)
    spine = gap_pattern(spine, tooth_d, pitch, count - 1, cx, depth)
    pins = s3d.extrude("tooth", s3d.circle(tooth_d), tooth_l)
    pins = s3d.fillet(pins, edge_r, edges="top")
    pins = s3d.at(pins, on=s3d.grid(1, count, 0, pitch), x=cx)
    pins = s3d.transform(pins, rx=90, y=depth / 2)
    return s3d.join(spine, pins)


def gap_pattern(ob, diameter, pitch, count, x, depth):
    frames = s3d.grid(
        1, count, 0, pitch, on=s3d.Frame((x, depth / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    )
    return s3d.hole(ob, diameter, on=frames)
