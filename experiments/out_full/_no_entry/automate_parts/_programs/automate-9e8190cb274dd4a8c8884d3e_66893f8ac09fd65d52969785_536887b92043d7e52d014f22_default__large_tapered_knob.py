import math

import sand3d as s3d


def large_tapered_knob_alone():
    b0 = large_tapered_knob_body()
    return s3d.assembly("large_tapered_knob_alone", b0)


def large_tapered_knob_body():
    return s3d.group(
        "large_tapered_knob_body",
        s3d.transform(large_tapered_knob("large_tapered_knob"), x=0, y=0, z=9, rx=0, ry=0, rz=0),
    )


def large_tapered_knob(
    name,
    d=17,
    h=18,
    stem_d=15.9,
    top_d=13.01,
    bore_d=3.22,
    recess_d=12,
    recess_depth=3.2,
    side_d=2.5,
    side_z=-1.4,
    edge_r=0.15,
):
    bottom = -h / 2
    shoulder = -3.4
    top_bevel = 0.465
    cone_top = h / 2 - top_bevel
    cone_d = top_d + 2 * top_bevel * math.tan(math.radians(48.5))
    stem_top = -7.07
    bevel_bottom = -6.95
    bevel_top = -6.445
    # Turned outline: bottom spigot, shoulder bevel, straight land, tapered grip, top bevel.
    profile = [
        (0, bottom),
        (stem_d / 2, bottom),
        (stem_d / 2, stem_top),
        (15.99 / 2, bevel_bottom),
        (d / 2, bevel_top),
        (d / 2, shoulder),
        (cone_d / 2, cone_top),
        (top_d / 2, h / 2),
        (0, h / 2),
    ]
    knob = s3d.revolve(name, profile)
    knob = axial_bore(knob, bore_d, recess_d, recess_depth, bottom, 4, 1)
    knob = radial_bore(knob, side_d, side_z, d / 2, 3.04, 3.1)
    return knob


def axial_bore(ob, diameter, recess_d, recess_depth, bottom, bore_top, tip_depth):
    frame = s3d.Frame((0, 0, bottom), normal=(0, 0, -1))
    ob = s3d.hole(ob, diameter, on=frame, depth=bore_top - bottom, cbore=(recess_d, recess_depth))
    tip = s3d.revolve(
        "axial_tip",
        [
            (0, bore_top),
            (diameter / 2, bore_top),
            (diameter / 2 - tip_depth, bore_top + tip_depth),
            (0, bore_top + tip_depth),
        ],
    )
    return s3d.cut(ob, tip)


def radial_bore(ob, diameter, z, outer, inner, entry_d):
    frame = s3d.Frame((outer, 0, z), normal=(1, 0, 0))
    ob = s3d.hole(ob, diameter, on=frame, depth=outer - inner, cbore=(entry_d, outer - 7.04))
    tip_length = diameter / 2 / math.tan(math.radians(118 / 2))
    tip = s3d.revolve("drill_point", [(0, inner - tip_length), (diameter / 2, inner), (0, inner)])
    tip = s3d.at(tip, ry=90, z=z)
    return s3d.cut(ob, tip)
