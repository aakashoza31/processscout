import math

import sand3d as s3d


def plunger_shaft_alone():
    b0 = plunger_shaft_body()
    return s3d.assembly("plunger_shaft_alone", b0)


def plunger_shaft_body():
    return s3d.group(
        "plunger_shaft_body",
        s3d.transform(plunger_shaft("plunger_shaft"), x=0, y=0, z=10.75, rx=0, ry=0, rz=0),
    )


def plunger_shaft(
    name,
    flange_d=10,
    flange_h=3.3,
    shaft_d=4.9,
    shaft_h=18.1,
    lug_d=7,
    lug_h=2.2,
    lug_angle=50,
    pin_d=1,
    pin_pitch=6.4,
    pin_span=5.9,
):
    bottom = -(flange_h + shaft_h) / 2
    shoulder = bottom + flange_h
    flange = s3d.at(s3d.cylinder(name, flange_d, flange_h), z=bottom)
    stem = s3d.at(s3d.cylinder("stem", shaft_d, shaft_h), z=shoulder)
    s3d.join(flange, stem)
    add_lugs(flange, shaft_d, lug_d, lug_h, lug_angle, shoulder)
    add_pins(flange, pin_d, pin_pitch, pin_span)
    return flange


def add_lugs(part, shaft_d, diameter, height, angle, z):
    profile = s3d.poly(
        [(0, 0), (diameter / 2, 0), s3d.arc(r=diameter / 2, start=0, end=angle), (0, 0)]
    )
    lug = s3d.at(s3d.extrude("lug", profile, height), z=z, rz=90)
    other = s3d.transform(s3d.copy(lug), rz=180)
    s3d.join(part, lug, other)


def add_pins(part, diameter, pitch, span):
    pin = s3d.extrude("pin", s3d.circle(diameter), span, both=True)
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, 0, pitch / 2), normal=(0, 1, 0), up=(1, 0, 0)))
    s3d.join(part, s3d.at(pin, on=frames))
