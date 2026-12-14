import math

import sand3d as s3d


def green_hinge_bracket_alone():
    b0 = green_hinge_bracket_body()
    return s3d.assembly("green_hinge_bracket_alone", b0)


def green_hinge_bracket_body():
    return s3d.group(
        "green_hinge_bracket_body",
        s3d.transform(
            green_hinge_bracket("green_hinge_bracket"), x=0, y=0, z=12.75, rx=0, ry=0, rz=0
        ),
    )


def green_hinge_bracket(
    name,
    diameter=20,
    height=25.5,
    stem_d=16.5,
    bore_d=8.95,
    lug_width=12.45,
    stem_h=6.7,
    ledge_z=-1.25,
    roof_z=2.75,
    cross_d=3.5,
    cross_z=8.75,
):
    bottom = -height / 2
    shoulder_h = (diameter - stem_d) / 2
    shoulder_z = bottom + stem_h
    ledge_bottom = shoulder_z + shoulder_h
    base = s3d.at(s3d.cylinder(name, stem_d, stem_h), z=bottom)
    shoulder = s3d.at(s3d.cone("shoulder", stem_d, shoulder_h, d2=diameter), z=shoulder_z)
    collar = s3d.at(s3d.cylinder("collar", diameter, ledge_z - ledge_bottom), z=ledge_bottom)
    crown = crown_feature(lug_width, diameter, ledge_z, roof_z)
    part = s3d.join(base, shoulder, collar, crown)
    s3d.hole(part, bore_d)
    cross_bore(part, cross_d, cross_z, lug_width)
    return part


def crown_feature(width, diameter, bottom, centre):
    radius = diameter / 2
    outline = s3d.poly(
        [
            (-radius, bottom),
            (radius, bottom),
            (radius, centre),
            s3d.arc(center=(0, centre), r=radius, start=0, end=180),
        ]
    )
    crown = s3d.extrude("crown", outline, width, both=True)
    crown = s3d.at(crown, rx=90, rz=90)
    envelope = s3d.at(s3d.cylinder("envelope", diameter, centre + radius - bottom), z=bottom)
    return s3d.intersect(crown, envelope)


def cross_bore(part, diameter, z, width):
    s3d.hole(part, diameter, on=s3d.Frame((width / 2, 0, z), normal=(1, 0, 0)))
