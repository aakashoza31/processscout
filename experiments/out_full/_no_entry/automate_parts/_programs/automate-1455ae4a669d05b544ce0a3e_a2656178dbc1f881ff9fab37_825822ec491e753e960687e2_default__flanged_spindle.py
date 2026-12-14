import math

import sand3d as s3d


def flanged_spindle_alone():
    b0 = flanged_spindle_body()
    return s3d.assembly("flanged_spindle_alone", b0)


def flanged_spindle_body():
    return s3d.group(
        "flanged_spindle_body",
        s3d.transform(flanged_spindle("flanged_spindle"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def flanged_spindle(
    name,
    *,
    length=286,
    shaft_d=35,
    shaft_l=267,
    collar_d=37,
    collar_l=3,
    flange_d=120,
    flange_l=16,
    bore_d=20,
    recess_d=107,
    recess_depth=5,
    bolt_d=10.2,
    bolt_offset=33.94,
):
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), z=(shaft_l - length) / 2
    )
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True),
        z=length / 2 - flange_l - collar_l / 2,
    )
    flange = s3d.at(
        s3d.extrude("flange", s3d.circle(flange_d), flange_l, both=True), z=(length - flange_l) / 2
    )
    spindle = s3d.join(shaft, collar, flange)
    axial_bores(spindle, bore_d, recess_d, recess_depth)
    mounting_holes(spindle, bolt_d, bolt_offset, flange_l, recess_depth)
    return s3d.transform(spindle, ry=90)


def axial_bores(ob, bore_d, recess_d, recess_depth):
    top = s3d.bbox(ob, "+Z")
    s3d.hole(ob, bore_d, on=top)
    s3d.hole(ob, recess_d, depth=recess_depth, on=top)


def mounting_holes(ob, diameter, offset, flange_l, recess_depth):
    floor = s3d.bbox(ob, "+Z").offset(-recess_depth)
    s3d.hole(
        ob,
        diameter,
        depth=flange_l - recess_depth,
        on=s3d.grid(2, 2, offset * 2, offset * 2, on=floor),
    )
