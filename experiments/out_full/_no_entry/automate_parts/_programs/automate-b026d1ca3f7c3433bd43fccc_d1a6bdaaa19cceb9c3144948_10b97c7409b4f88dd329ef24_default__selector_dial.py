import math

import sand3d as s3d


def selector_dial_alone():
    b0 = selector_dial_body()
    return s3d.assembly("selector_dial_alone", b0)


def selector_dial_body():
    return s3d.group(
        "selector_dial_body",
        s3d.transform(selector_dial("selector_dial"), x=0, y=0, z=10.04, rx=0, ry=0, rz=0),
    )


def selector_dial(name, length=18, width=17.53, height=20.09, shaft_d=2, wheel_t=3):
    spindle = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), ry=90)
    cam = cam_lobe("cam", width, height, wheel_t)
    cam = s3d.transform(cam, x=length / 2 - shaft_d - wheel_t / 2)
    twin = s3d.transform(s3d.copy(cam), mirror="x")
    twin = s3d.transform(twin, rx=180)
    return s3d.join(spindle, cam, twin)


def cam_lobe(name, width, height, thickness):
    outline = s3d.spline(
        [
            (-height * 0.486, width * 0.209),
            (-height * 0.431, width * 0.391),
            (-height * 0.202, width * 0.485),
            (height * 0.050, width * 0.375),
            (height * 0.183, width * 0.237),
            (height * 0.243, 0),
            (height * 0.185, -width * 0.176),
            (-height * 0.009, -width * 0.248),
            (-height * 0.238, -width * 0.196),
            (-height * 0.402, -width * 0.052),
        ],
        closed=True,
    )
    return s3d.at(s3d.extrude(name, outline, thickness, both=True), ry=90)
