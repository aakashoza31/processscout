import math

import sand3d as s3d


def lower_handle_alone():
    b0 = lower_handle_body()
    return s3d.assembly("lower_handle_alone", b0)


def lower_handle_body():
    return s3d.group(
        "lower_handle_body",
        s3d.transform(lower_handle("lower_handle"), x=0, y=0, z=15.53, rx=0, ry=0, rz=0),
    )


def lower_handle(name, length=115.67, thickness=5, height=31.05, rim=5, bore=4):
    left = -length / 2 + rim
    top = height / 2 - 1
    end = 44.3
    profile = s3d.poly(
        [
            (left, top),
            (end, top),
            s3d.arc(center=(end, -0.01), r=top + 0.01, start=90, end=-90),
            s3d.spline(
                [(end, -top - 0.02), (36, -9), (26, -8), (13.26, -11.31)],
                tangents=((-1, 1), (-1, 0)),
            ),
            s3d.spline(
                [(13.26, -11.31), (-20, -5.5), (-51.64, -5.1)], tangents=((-1, 0.2), (-1, 0))
            ),
            s3d.arc(center=(-51.64, -0.1), r=rim, start=270, end=180),
            (-length / 2, top - rim),
            s3d.arc(center=(left, top - rim), r=rim, start=180, end=90),
        ]
    )
    ob = s3d.extrude(name, profile, thickness * 2)
    ob = round_rim(ob, rim, thickness)
    ob = s3d.at(ob, rx=90, y=thickness + 0.73)
    return drill_pivot(ob, bore, end, thickness)


def round_rim(ob, radius, thickness):
    ob = s3d.fillet(ob, radius, edges="top")
    return s3d.split(ob, s3d.Frame((0, 0, thickness)), keep="above")


def drill_pivot(ob, diameter, x, depth):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, -4.27, -0.01), normal=(0, -1, 0)), depth=depth)
