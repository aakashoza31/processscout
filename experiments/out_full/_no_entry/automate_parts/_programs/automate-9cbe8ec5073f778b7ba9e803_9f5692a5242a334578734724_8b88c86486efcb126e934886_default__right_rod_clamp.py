import math

import sand3d as s3d


def right_rod_clamp_alone():
    b0 = right_rod_clamp_body()
    return s3d.assembly("right_rod_clamp_alone", b0)


def right_rod_clamp_body():
    return s3d.group(
        "right_rod_clamp_body",
        s3d.transform(right_rod_clamp("right_rod_clamp"), x=0, y=0, z=20.98, rx=0, ry=0, rz=0),
    )


def right_rod_clamp(
    name,
    w=30,
    d=15.5,
    h=41,
    corner=4,
    bore=7,
    counterbore=12,
    pitch_radius=13,
    counter_depth=8,
    saddle_d=18,
    saddle_y=8.75,
):
    body = s3d.extrude(name, s3d.rect(w, h, r=corner), d, both=True, on=s3d.Frame(normal=(0, 1, 0)))
    body = saddle_cut(body, saddle_d, saddle_y, w)
    body = mounting_bores(body, bore, counterbore, counter_depth, pitch_radius, d)
    return body


def saddle_cut(body, diameter, y, width):
    return s3d.hole(body, diameter, on=s3d.Frame(origin=(width / 2, y, 0), normal=(1, 0, 0)))


def mounting_bores(body, diameter, cbore_d, cbore_depth, radius, depth):
    frames = s3d.ring(
        2, radius, start=90, on=s3d.Frame(origin=(0, -depth / 2, 0), normal=(0, -1, 0))
    )
    return s3d.hole(body, diameter, cbore=(cbore_d, cbore_depth), on=frames)
