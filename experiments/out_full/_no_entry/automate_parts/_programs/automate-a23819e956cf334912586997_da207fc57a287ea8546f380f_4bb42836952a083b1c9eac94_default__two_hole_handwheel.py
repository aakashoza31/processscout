import math

import sand3d as s3d


def two_hole_handwheel_alone():
    b0 = two_hole_handwheel_body()
    return s3d.assembly("two_hole_handwheel_alone", b0)


def two_hole_handwheel_body():
    return s3d.group(
        "two_hole_handwheel_body",
        s3d.transform(two_hole_handwheel("two_hole_handwheel"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def two_hole_handwheel(name, d=25.4, t=3.18, hole_d=3.17, square_w=6.35, x=8.36, z=9.56):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(d), t, both=True), rx=90)
    square_tool = s3d.at(
        s3d.extrude("square_tool", s3d.rect(square_w, square_w), t + 2, both=True), rx=90
    )
    s3d.cut(wheel, square_tool)
    frames = [s3d.Frame((x, 0, z), normal=(0, 1, 0)), s3d.Frame((-x, 0, -z), normal=(0, 1, 0))]
    s3d.hole(wheel, hole_d, on=frames)
    return wheel
