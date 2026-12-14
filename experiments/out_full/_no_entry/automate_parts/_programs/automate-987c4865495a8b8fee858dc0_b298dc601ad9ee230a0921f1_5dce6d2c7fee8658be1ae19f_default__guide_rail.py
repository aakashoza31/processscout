import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=11.5, rx=0, ry=0, rz=0),
    )


def guide_rail(name, width=32, length=400, height=23, shaft_d=10):
    half = width / 2
    flange_top = -height / 2 + 4
    notch = 4
    neck = 6.2
    shoulder = -2.5
    shaft_z = height / 2 - shaft_d / 2
    outline = [
        (-half, -height / 2),
        (-notch, -height / 2),
        (-notch, flange_top),
        (notch, flange_top),
        (notch, -height / 2),
        (half, -height / 2),
        (half, flange_top),
        (neck, flange_top),
        (neck, shoulder),
        (shaft_d / 4, shaft_z - shaft_d / 2),
        (-shaft_d / 4, shaft_z - shaft_d / 2),
        (-neck, shoulder),
        (-neck, flange_top),
        (-half, flange_top),
    ]
    rail = s3d.at(s3d.extrude(name, s3d.poly(outline), length), rx=90, y=length / 2)
    shaft = s3d.at(
        s3d.cylinder(name + "_shaft", shaft_d, length), x=0, z=shaft_z, rx=90, y=length / 2
    )
    s3d.join(rail, shaft)
    s3d.hole(rail, 4, on=s3d.grid(2, 4, width - 12, length / 3).move(y=-length / 2))
    return rail
