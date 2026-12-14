import math

import sand3d as s3d


def left_guide_block_alone():
    b0 = left_guide_block_body()
    return s3d.assembly("left_guide_block_alone", b0)


def left_guide_block_body():
    return s3d.group(
        "left_guide_block_body",
        s3d.transform(left_guide_block("left_guide_block"), x=0, y=0, z=25.99, rx=0, ry=0, rz=0),
    )


def left_guide_block(
    name,
    w=175.05,
    d=151.88,
    h=51.98,
    t=10,
    saddle_w=130,
    rear=-71.41,
    front=-10.84,
    shoulder=-30.84,
    trough_y=-46.41,
    trough_span=30,
    trough_d=20,
    flare_d=35,
    flare_h=20,
    round_r=5,
    tab_w=60,
    tab_neck=40,
    tab_depth=17.32,
):
    bottom = -h / 2
    top = bottom + h - 2
    base = s3d.at(
        s3d.extrude(
            name,
            s3d.poly(
                [
                    (-w / 2, rear),
                    (w / 2, rear),
                    (w / 2, d / 2 - tab_depth),
                    (tab_neck / 2, d / 2 - tab_depth),
                    (tab_w / 2, d / 2),
                    (-tab_w / 2, d / 2),
                    (-tab_neck / 2, d / 2 - tab_depth),
                    (-w / 2, d / 2 - tab_depth),
                ]
            ),
            t,
        ),
        z=bottom,
    )
    support = saddle(saddle_w, rear, front, shoulder, bottom + t, top, round_r)
    s3d.join(base, support)
    return trough(base, trough_y, trough_span, trough_d, flare_d, flare_h, bottom + t, round_r, top)


def saddle(w, rear, front, shoulder, low, high, r):
    profile = s3d.poly(
        [(rear, low), (front, low), (shoulder, high - 3 * r), (shoulder, high), (rear, high)]
    )
    ob = s3d.at(s3d.extrude("saddle", profile, w, both=True), rx=90, rz=90)
    return s3d.fillet(ob, r, edges="all")


def open_trough(span, d, reach):
    r = d / 2
    return s3d.poly(
        [
            (-span / 2 - r, reach),
            (-span / 2 - r, 0),
            s3d.arc(center=(-span / 2, 0), r=r, start=180, end=270),
            (span / 2, -r),
            s3d.arc(center=(span / 2, 0), r=r, start=270, end=360),
            (span / 2 + r, reach),
        ]
    )


def trough(ob, y, span, d, flare_d, flare_h, z, r, top):
    tool = s3d.at(
        s3d.extrude("lower_trough", open_trough(span, d, -y), flare_h + r, taper=-20.56), y=y, z=z
    )
    upper = s3d.at(
        s3d.extrude("upper_trough", open_trough(span, flare_d, -y), top - z, taper=-45),
        y=y,
        z=z + r + flare_h,
    )
    return s3d.cut(ob, tool, upper)
