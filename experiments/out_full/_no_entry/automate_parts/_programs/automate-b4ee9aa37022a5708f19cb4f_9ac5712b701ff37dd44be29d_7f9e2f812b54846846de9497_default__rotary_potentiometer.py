import math

import sand3d as s3d


def rotary_potentiometer_alone():
    b0 = rotary_potentiometer_body()
    return s3d.assembly("rotary_potentiometer_alone", b0)


def rotary_potentiometer_body():
    return s3d.group(
        "rotary_potentiometer_body",
        s3d.transform(
            rotary_potentiometer("rotary_potentiometer"), x=0, y=0, z=20.61, rx=0, ry=0, rz=0
        ),
    )


def rotary_potentiometer(
    name,
    body_d=28,
    body_l=17,
    ear_pitch=35,
    shaft_d=5,
    body_y=4.75,
    body_z=5.42,
    base_w=18.6,
    base_z=-11.58,
    pin_d=0.8,
    pin_l=10,
    pin_pitch=2,
    shaft_l=10,
    back_r=2,
):
    case = s3d.extrude(name, s3d.circle(body_d), body_l + back_r)
    case = s3d.fillet(case, back_r, edges="top")
    case = s3d.at(case, rx=-90, y=body_y - body_l / 2, z=body_z)
    base = terminal_block(base_w, body_l, body_z, base_z, back_r)
    base = s3d.at(base, y=body_y)
    s3d.join(case, base)
    add_ears(case, ear_pitch, body_y - body_l / 2 + pin_d / 2, body_z, pin_d, body_d)
    shaft_z = body_z + body_d / 2 - shaft_d - 1
    collar = s3d.extrude("collar", s3d.circle(shaft_d + 2 * pin_pitch), 1.5, both=True)
    collar = s3d.at(collar, rx=90, y=-4.5, z=shaft_z)
    spindle = s3d.extrude("spindle", s3d.circle(shaft_d), shaft_l, both=True)
    spindle = s3d.at(spindle, rx=90, y=-shaft_l - pin_d / 4, z=shaft_z)
    pins = s3d.at(
        s3d.cylinder("terminal", pin_d, pin_l),
        on=s3d.grid(5, 1, pin_pitch).move(y=-1.85, z=base_z + 1 - pin_l),
    )
    s3d.join(case, collar, spindle, pins)
    return case


def terminal_block(width, length, center_z, bottom_z, radius):
    half = width / 2
    outline = s3d.poly(
        [
            (-half, center_z),
            (half, center_z),
            (half, bottom_z + 2 * radius),
            (half - radius, bottom_z + radius),
            (half - radius, bottom_z),
            (-half + radius, bottom_z),
            (-half + radius, bottom_z + radius),
            (-half, bottom_z + 2 * radius),
        ]
    )
    ob = s3d.extrude("terminal base", outline, length, both=True)
    return s3d.at(ob, rx=90)


def add_ears(ob, pitch, y, z, thickness, body_d):
    ear_d = 7
    ear = s3d.extrude("mounting ear", s3d.slot(pitch - body_d + ear_d, ear_d), thickness, both=True)
    ear = s3d.at(ear, x=(body_d / 2 + pitch / 2) / 2)
    s3d.hole(ear, 4, on=(pitch / 2, 0))
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    tabs = s3d.join(ear, twin)
    tabs = s3d.at(tabs, rx=90, y=y, z=z)
    s3d.join(ob, tabs)
    return ob
