import math

import sand3d as s3d


def splined_rotor_alone():
    b0 = splined_rotor_body()
    return s3d.assembly("splined_rotor_alone", b0)


def splined_rotor_body():
    return s3d.group(
        "splined_rotor_body",
        s3d.transform(splined_rotor("splined_rotor"), x=0, y=0, z=14.09, rx=0, ry=0, rz=0),
    )


def splined_rotor(name, diameter=28.57, length=58.74, shaft_d=7.94, shaft_length=6.35, slot=4.76):
    rotor = s3d.at(
        s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90, y=shaft_length / 2
    )
    rotor = s3d.cut(rotor, slot_tools(length, diameter, slot, shaft_length / 2))
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), rx=90, y=-length / 2
    )
    return s3d.join(rotor, shaft)


def slot_tools(length, diameter, slot, y):
    tool = s3d.at(
        s3d.extrude("spline_slot", s3d.rect(diameter, slot), length, both=True),
        rx=90,
        x=slot + diameter / 2,
        y=y,
    )
    opposite = s3d.transform(s3d.copy(tool), mirror="x")
    vertical = s3d.transform(s3d.copy(tool), ry=90)
    lower = s3d.transform(s3d.copy(vertical), mirror="z")
    return [tool, opposite, vertical, lower]
