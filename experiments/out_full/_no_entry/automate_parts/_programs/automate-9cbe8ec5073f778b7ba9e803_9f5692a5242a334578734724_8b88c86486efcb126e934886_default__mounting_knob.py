import math

import sand3d as s3d


def mounting_knob_alone():
    b0 = mounting_knob_body()
    return s3d.assembly("mounting_knob_alone", b0)


def mounting_knob_body():
    return s3d.group(
        "mounting_knob_body",
        s3d.transform(mounting_knob("mounting_knob"), x=0, y=0, z=32.96, rx=0, ry=0, rz=0),
    )


def mounting_knob(
    name,
    body_d=60,
    body_l=23.33,
    flange_d=64.76,
    flange_l=5.24,
    stem_d=12.95,
    stem_l=7.14,
    tip_d=8.57,
    shift=-0.48,
    back=-28.33,
    recess_d=55.24,
    recess_depth=4.76,
    hex_d=14.28,
    hex_l=6.67,
    neck_d=12,
    neck_l=1.9,
    collar_l=5.6,
    taper_l=3.45,
    pin_l=1.43,
    end_d=4.76,
    end_l=1.9,
):
    flange = s3d.at(s3d.cylinder(name, flange_d, flange_l), z=back)
    rear_recess(flange, recess_d, recess_depth)
    body_start = back + flange_l
    body = s3d.at(s3d.cylinder("body", body_d, body_l), z=body_start)
    stem_start = body_start + body_l
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_l), z=stem_start)
    hex_start = stem_start + stem_l
    flats = s3d.at(s3d.extrude("flats", s3d.polygon(6, hex_d), hex_l), z=hex_start)
    neck_start = hex_start + hex_l
    neck = s3d.at(s3d.cylinder("neck", neck_d, neck_l), z=neck_start)
    collar_start = neck_start + neck_l
    collar = s3d.at(s3d.cylinder("collar", stem_d, collar_l), z=collar_start)
    nose_start = collar_start + collar_l
    nose = s3d.at(s3d.cone("nose", stem_d, taper_l, d2=tip_d), z=nose_start)
    pin_start = nose_start + taper_l
    pin = s3d.at(s3d.cylinder("pin", tip_d, pin_l), z=pin_start)
    end = s3d.at(s3d.cylinder("end", end_d, end_l), z=pin_start + pin_l)
    knob = s3d.join(flange, body, stem, flats, neck, collar, nose, pin, end)
    return s3d.at(knob, rx=-90, y=back, z=shift)


def rear_recess(ob, diameter, depth):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.bbox(ob, "-Z"))
