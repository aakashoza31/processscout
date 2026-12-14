import math

import sand3d as s3d


def left_rod_clamp_alone():
    b0 = left_rod_clamp_body()
    return s3d.assembly("left_rod_clamp_alone", b0)


def left_rod_clamp_body():
    return s3d.group(
        "left_rod_clamp_body",
        s3d.transform(left_rod_clamp("left_rod_clamp"), x=0, y=0, z=20.98, rx=0, ry=0, rz=0),
    )


def left_rod_clamp(
    name,
    width=30,
    depth=15.5,
    height=41,
    corner_radius=4,
    bore_d=7,
    counterbore_d=12,
    counterbore_depth=8,
    hole_pitch=26,
    rod_d=18,
    rod_offset=1,
):
    body = s3d.extrude(
        name,
        s3d.rect(width, height, r=corner_radius),
        depth,
        both=True,
        on=s3d.Frame(normal=(0, 1, 0)),
    )
    body = saddle(body, width, depth, rod_d, rod_offset)
    body = fixing_holes(body, depth, bore_d, counterbore_d, counterbore_depth, hole_pitch)
    return body


def saddle(body, width, depth, diameter, offset):
    return s3d.hole(
        body,
        diameter,
        depth=width,
        on=s3d.Frame((width / 2, -depth / 2 - offset, 0), normal=(1, 0, 0)),
    )


def fixing_holes(body, depth, diameter, counter_d, counter_depth, pitch):
    face = s3d.Frame((0, depth / 2, 0), normal=(0, 1, 0))
    return s3d.hole(
        body, diameter, cbore=(counter_d, counter_depth), on=s3d.grid(1, 2, 0, pitch, on=face)
    )
