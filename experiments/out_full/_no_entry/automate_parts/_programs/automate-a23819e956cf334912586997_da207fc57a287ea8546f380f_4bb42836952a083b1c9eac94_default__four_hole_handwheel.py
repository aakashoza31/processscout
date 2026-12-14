import math

import sand3d as s3d


def four_hole_handwheel_alone():
    b0 = four_hole_handwheel_body()
    return s3d.assembly("four_hole_handwheel_alone", b0)


def four_hole_handwheel_body():
    return s3d.group(
        "four_hole_handwheel_body",
        s3d.transform(
            four_hole_handwheel("four_hole_handwheel"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0
        ),
    )


def four_hole_handwheel(name, d=25.4, t=3.175, bore=6.35, notch_angle=60):
    wheel = s3d.extrude(name, s3d.circle(d), t, both=True)
    rim_notches(wheel, bore, d / 2, notch_angle)
    center_opening(wheel, bore, t)
    return s3d.at(wheel, rx=90)


def rim_notches(wheel, bore, radius, angle):
    s3d.hole(wheel, bore, on=s3d.ring(4, radius, start=angle))


def center_opening(wheel, bore, t):
    s3d.pocket(wheel, s3d.rect(bore, bore), depth=t, on=wheel.face("top"))
