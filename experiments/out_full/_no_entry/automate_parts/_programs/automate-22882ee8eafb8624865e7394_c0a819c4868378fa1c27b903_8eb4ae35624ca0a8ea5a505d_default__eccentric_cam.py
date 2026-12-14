import math

import sand3d as s3d


def eccentric_cam_alone():
    b0 = eccentric_cam_body()
    return s3d.assembly("eccentric_cam_alone", b0)


def eccentric_cam_body():
    return s3d.group(
        "eccentric_cam_body",
        s3d.transform(eccentric_cam("eccentric_cam"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def eccentric_cam(
    name, thickness=20, outer_d=61.08, inner_d=35.22, end_d=20, tip_d=5.17, bore_d=8, gap=7
):
    outer = (-16.67, 2.65)
    inner = (-13.54, 12.37)
    end = (-3.87, -13.43)
    tip = (4.66, 20.84)
    a = direction(outer, end)
    b = direction(outer, tip)
    c = direction(tip, inner) + 360
    d = direction(end, inner)
    profile = s3d.poly(
        [
            s3d.arc(center=outer, r=outer_d / 2, start=a, end=b),
            s3d.arc(center=tip, r=tip_d / 2, start=b, end=c),
            s3d.arc(center=inner, r=inner_d / 2, start=c - 180, end=d - 180),
            s3d.arc(center=end, r=end_d / 2, start=d, end=a + 360),
        ]
    )
    ob = s3d.extrude(name, profile, thickness, both=True)
    s3d.hole(ob, bore_d, on=(-2.95, -14.34))
    tool = s3d.at(
        s3d.extrude("fork_relief", s3d.rect(outer_d, outer_d), gap, both=True), y=-outer_d / 2
    )
    keep = s3d.at(
        s3d.extrude("relief_boundary", s3d.circle(29.84), gap, both=True), x=13.96, y=4.21
    )
    tool = s3d.cut(tool, keep)
    return s3d.cut(ob, tool)


def direction(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
