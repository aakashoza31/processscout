import math

import sand3d as s3d


def small_tapered_knob_alone():
    b0 = small_tapered_knob_body()
    return s3d.assembly("small_tapered_knob_alone", b0)


def small_tapered_knob_body():
    return s3d.group(
        "small_tapered_knob_body",
        s3d.transform(small_tapered_knob("small_tapered_knob"), x=0, y=0, z=9, rx=0, ry=0, rz=0),
    )


def small_tapered_knob(
    name,
    body_h=18,
    base_d=12.4,
    axial_d=3.22,
    side_d=2.5,
    foot_d=11.3,
    recess_d=9.5,
    foot_h=1.8,
    shoulder_h=0.5,
    collar_h=3.3,
    top_d=8.95,
    top_bevel=0.25,
    bore_depth=13,
    recess_depth=3.2,
    side_z=-1.4,
    counter_d=3.1,
    counter_x=4.7,
):
    bottom = -body_h / 2
    shoulder = bottom + foot_h
    taper_start = shoulder + shoulder_h + collar_h
    knob = s3d.revolve(
        name,
        [
            (0, bottom),
            (foot_d / 2, bottom),
            (foot_d / 2, shoulder),
            (base_d / 2, shoulder + shoulder_h),
            (base_d / 2, taper_start),
            ((top_d + 2 * top_bevel) / 2, body_h / 2 - top_bevel),
            (top_d / 2, body_h / 2),
            (0, body_h / 2),
        ],
    )
    knob = axial_bores(knob, axial_d, recess_d, bore_depth, recess_depth)
    knob = radial_bore(knob, side_d, counter_d, counter_x, base_d / 2, side_z)
    return knob


def axial_bores(ob, d, recess_d, depth, recess_depth):
    ob = s3d.transform(ob, rx=180)
    ob = s3d.hole(ob, d, on=s3d.bbox(ob, "+Z"), depth=depth)
    ob = s3d.hole(ob, recess_d, on=s3d.bbox(ob, "+Z"), depth=recess_depth)
    return s3d.transform(ob, rx=180)


def radial_bore(ob, d, counter_d, counter_x, radius, z):
    entry = s3d.Frame((radius, 0, z), normal=(1, 0, 0))
    return s3d.hole(ob, d, on=entry, depth=radius, cbore=(counter_d, radius - counter_x))
