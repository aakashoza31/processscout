import math

import sand3d as s3d


def three_hole_handwheel_alone():
    b0 = three_hole_handwheel_body()
    return s3d.assembly("three_hole_handwheel_alone", b0)


def three_hole_handwheel_body():
    return s3d.group(
        "three_hole_handwheel_body",
        s3d.transform(
            three_hole_handwheel("three_hole_handwheel"), x=0, y=0, z=12.65, rx=0, ry=0, rz=0
        ),
    )


def three_hole_handwheel(name, d=25.4, t=3.18, hole_d=3.17):
    wheel = s3d.extrude(name, s3d.circle(d), t, both=True)
    bore = s3d.extrude("square_bore", s3d.rect(d / 4, d / 4), t * 2, both=True)
    s3d.cut(wheel, bore)
    s3d.hole(wheel, hole_d, on=s3d.ring(3, d / 2, start=90))
    return s3d.at(wheel, rx=90, z=0.05)
