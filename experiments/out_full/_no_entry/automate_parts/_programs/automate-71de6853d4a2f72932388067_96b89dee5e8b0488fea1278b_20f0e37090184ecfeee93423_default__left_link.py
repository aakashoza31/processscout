import math

import sand3d as s3d


def left_link_alone():
    b0 = left_link_body()
    return s3d.assembly("left_link_alone", b0)


def left_link_body():
    return s3d.group(
        "left_link_body",
        s3d.transform(left_link("left_link"), x=0, y=0, z=71.62, rx=0, ry=0, rz=0),
    )


def left_link(
    name,
    w=129.86,
    t=5,
    h=143.25,
    head_w=40,
    head_h=40,
    lip=15,
    stem_w=15,
    tip_rise=6.25,
    tip_run=10.6,
):
    x = w / 2
    z = h / 2
    shoulder = z - head_h
    inner = -x + lip
    foot = x - tip_run
    slope = (h - lip - tip_rise) / (w - lip)
    lower_start = foot - (shoulder + z) / slope
    outline = s3d.poly(
        [
            (-x, shoulder),
            (lower_start, shoulder),
            (foot, -z),
            (x, -z + tip_rise),
            (inner, z - lip),
            (-x + head_w, z - lip),
            (-x + head_w, z),
            (-x, z),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    return link_bores(plate, 2, 2.73, 32.22, -40.13, -12.55, 8.37)


def link_bores(plate, small_d, large_d, small_x, small_z, large_x, large_z):
    s3d.hole(plate, small_d, on=s3d.Frame((small_x, 0, small_z), normal=(0, 1, 0)))
    s3d.hole(plate, large_d, on=s3d.Frame((large_x, 0, large_z), normal=(0, 1, 0)))
    return plate
