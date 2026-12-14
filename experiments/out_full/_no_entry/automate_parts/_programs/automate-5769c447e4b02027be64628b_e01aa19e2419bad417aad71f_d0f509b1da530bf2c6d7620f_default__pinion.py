import math

import sand3d as s3d


def pinion_alone():
    b0 = pinion_body()
    return s3d.assembly("pinion_alone", b0)


def pinion_body():
    return s3d.group(
        "pinion_body",
        s3d.transform(pinion("pinion"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def pinion(
    name,
    body_d=31.75,
    body_l=46.1,
    spline_d=17.5,
    spline_l=55.63,
    end_d=12.7,
    end_l=23.88,
    bore_d=12.7,
):
    body_y = -40.51
    spline_y = 10.35
    end_y = 51.63
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l, both=True), rx=-90, y=body_y)
    splines = s3d.at(
        s3d.extrude("splines", s3d.circle(spline_d), spline_l, both=True), rx=-90, y=spline_y
    )
    end = s3d.at(s3d.extrude("end_shaft", s3d.circle(end_d), end_l, both=True), rx=-90, y=end_y)
    joiner = s3d.at(s3d.extrude("joiner", s3d.circle(spline_d), 1.53, both=True), rx=-90, y=38.93)
    lower = s3d.at(s3d.cone("lower_chamfer", body_d, 1.53, d2=28.7), rx=-90, y=-65.09)
    upper = s3d.at(s3d.cone("upper_chamfer", end_d, 1.52, d2=9.65), rx=-90, y=63.57)
    part = s3d.join(body, splines, end, joiner, lower, upper)
    s3d.hole(part, bore_d, on=s3d.Frame((0, -52.39, 0), normal=(1, 0, 0), up=(0, 1, 0)))
    return part
