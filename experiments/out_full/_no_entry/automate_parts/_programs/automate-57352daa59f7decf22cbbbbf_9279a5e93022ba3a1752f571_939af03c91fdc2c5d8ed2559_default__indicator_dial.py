import math

import sand3d as s3d


def indicator_dial_alone():
    b0 = indicator_dial_body()
    return s3d.assembly("indicator_dial_alone", b0)


def indicator_dial_body():
    return s3d.group(
        "indicator_dial_body",
        s3d.transform(indicator_dial("indicator_dial"), x=0, y=0, z=7.45, rx=0, ry=0, rz=0),
    )


def indicator_dial(
    name,
    flange_d=20,
    flange_t=1,
    hub_d=9.4,
    hub_h=5.9,
    stem_d=5,
    stem_h=8,
    slot_w=1,
    slot_l=3,
    slot_r=7.52,
    notch_d=4,
    notch_y=6.8,
    flat_y=1.95,
    recess_d=5.4,
    axis_y=0.1,
):
    height = flange_t + hub_h + stem_h
    bottom = -height / 2
    flange = s3d.at(s3d.cylinder(name, flange_d, flange_t), y=axis_y, z=bottom)
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_h), y=axis_y, z=bottom + flange_t)
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_h), y=axis_y, z=bottom + flange_t + hub_h)
    stem = flatten_stem(stem, stem_d, stem_h, flat_y, height / 2)
    body = s3d.join(flange, hub, stem)
    body = dial_slots(body, slot_w, slot_l, slot_r, axis_y, bottom, flange_t)
    body = open_notch(body, notch_d, notch_y, flange_d, bottom, flange_t)
    recess = s3d.at(s3d.cone("centre_recess", recess_d, recess_d / 2), y=axis_y, z=bottom)
    return s3d.cut(body, recess)


def flatten_stem(ob, diameter, height, flat_y, top):
    cutter = s3d.at(
        s3d.box("flat", diameter * 2, diameter, height), y=flat_y + diameter / 2, z=top - height
    )
    return s3d.cut(ob, cutter)


def dial_slots(ob, width, length, radius, axis_y, bottom, thickness):
    tool = s3d.at(
        s3d.extrude("radial_slot", s3d.rect(length, width), thickness * 2, both=True),
        x=radius,
        z=bottom + thickness / 2,
    )
    # Ring frames carry each slot radially.
    tool = s3d.at(
        s3d.extrude("slot", s3d.rect(width, length), thickness * 2, both=True),
        z=bottom + thickness / 2,
    )
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(12, radius, on=s3d.Frame((0, axis_y, 0)))))


def open_notch(ob, diameter, centre_y, flange_d, bottom, thickness):
    ob = s3d.hole(ob, diameter, on=s3d.Frame((0, centre_y, bottom + thickness)), depth=thickness)
    mouth = s3d.at(
        s3d.box("notch_mouth", diameter, flange_d / 2, thickness * 2),
        y=centre_y + flange_d / 4,
        z=bottom - thickness / 2,
    )
    return s3d.cut(ob, mouth)
