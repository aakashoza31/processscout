import math

import sand3d as s3d


def offset_handwheel_alone():
    b0 = offset_handwheel_body()
    return s3d.assembly("offset_handwheel_alone", b0)


def offset_handwheel_body():
    return s3d.group(
        "offset_handwheel_body",
        s3d.transform(offset_handwheel("offset_handwheel"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def offset_handwheel(name, d=25.4, t=3.18, bore=3.17):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(d), t, both=True), x=0.05, rx=90)
    square = s3d.at(
        s3d.extrude("square_bore", s3d.rect(2 * bore, 2 * bore), t + 1, both=True), rx=90
    )
    s3d.cut(wheel, square)
    notch = s3d.at(s3d.cylinder("edge_notch", bore, t + 1), x=12.75, rx=90)
    s3d.cut(wheel, notch)
    return wheel
