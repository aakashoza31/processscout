import math

import sand3d as s3d


def adjustment_rod_alone():
    b0 = adjustment_rod_body()
    return s3d.assembly("adjustment_rod_alone", b0)


def adjustment_rod_body():
    return s3d.group(
        "adjustment_rod_body",
        s3d.transform(adjustment_rod("adjustment_rod"), x=0, y=0, z=63.24, rx=0, ry=0, rz=0),
    )


def adjustment_rod(
    name, width=15.11, depth=11.94, length=126.49, hole_d=1.85, pitch=6.35, count=16
):
    body = s3d.extrude(name, s3d.circle(width), length, both=True)
    limit = s3d.extrude("flats", s3d.rect(width, depth), length, both=True)
    body = s3d.intersect(body, limit)
    center = length / 2 - 2 * pitch - (count - 1) * pitch / 2
    return cross_holes(body, hole_d, depth, pitch, count, center)


def cross_holes(body, diameter, depth, pitch, count, center):
    face = s3d.Frame((0, -depth / 2, center), normal=(0, -1, 0))
    return s3d.hole(body, diameter, on=s3d.grid(1, count, 0, pitch, on=face))
