import math

import sand3d as s3d


def sliding_crank_alone():
    b0 = sliding_crank_body()
    return s3d.assembly("sliding_crank_alone", b0)


def sliding_crank_body():
    return s3d.group(
        "sliding_crank_body",
        s3d.transform(sliding_crank("sliding_crank"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def sliding_crank(name, w=100, d=120, t=15, neck_d=14, slider=7.8, bore_d=5, edge_r=5):
    cx = w / 2 - t * 2 / 3
    cy = -d / 2 + t * 2 / 3
    end_x = -w / 2 + t / 2
    end_y = -d / 2 + t / 2
    shoulder = -d / 12
    profile = s3d.poly(
        [
            (end_x, -d / 2),
            (cx, -d / 2),
            s3d.arc(center=(cx, cy), r=t * 2 / 3, start=270, end=360),
            (w / 2, shoulder),
            (cx - t * 2 / 3, shoulder),
            (cx - t * 2 / 3, cy + t * 2 / 3),
            s3d.arc(center=(cx - t, cy + t * 2 / 3), r=t / 3, start=0, end=-90),
            (end_x, -d / 2 + t),
            s3d.arc(center=(end_x, end_y), r=t / 2, start=90, end=270),
        ]
    )
    crank = s3d.extrude(name, profile, t, both=True)
    crank = round_crank(crank, edge_r)
    neck = s3d.at(
        s3d.extrude("neck", s3d.circle(neck_d), -shoulder, both=True), x=cx, y=shoulder / 2, rx=90
    )
    slider_ob = s3d.at(
        s3d.extrude("slider", s3d.rect(slider, d / 2), slider, both=True), x=cx, y=d / 4
    )
    slider_ob = cross_bore(slider_ob, bore_d, cx, d / 2 - t - slider / 2, slider)
    return s3d.join(crank, neck, slider_ob)


def round_crank(ob, r):
    return s3d.fillet(ob, r, edges="top bottom")


def cross_bore(ob, d, x, y, width):
    return s3d.hole(ob, d, on=s3d.Frame((x + width / 2, y, 0), normal=(1, 0, 0)))
