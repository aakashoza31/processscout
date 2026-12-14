import math

import sand3d as s3d


def internal_spindle_alone():
    b0 = internal_spindle_body()
    return s3d.assembly("internal_spindle_alone", b0)


def internal_spindle_body():
    return s3d.group(
        "internal_spindle_body",
        s3d.transform(internal_spindle("internal_spindle"), x=0, y=0, z=21.5, rx=0, ry=0, rz=0),
    )


def internal_spindle(
    name,
    body_d=17.5,
    body_l=30,
    mid_d=13.5,
    mid_l=8,
    tip_d=11.5,
    tip_l=5,
    lower_flat=1.5,
    shoulder_flat=6,
    notch_flat=4,
    shoulder_h=4,
    notch_h=3,
):
    total = body_l + mid_l + tip_l
    bottom = -total / 2
    shoulder = bottom + tip_l + mid_l
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l), z=shoulder)
    middle = s3d.at(s3d.extrude("middle", s3d.circle(mid_d), mid_l), z=bottom + tip_l)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l), z=bottom)
    lower = s3d.join(middle, tip)
    flat_relief(lower, body_d, lower_flat, bottom, mid_l + tip_l)
    flat_relief(body, body_d, shoulder_flat, shoulder, shoulder_h)
    width = 2 * math.sqrt((body_d / 2) ** 2 - shoulder_flat**2)
    notch = s3d.at(
        s3d.box("notch", width, body_d, notch_h), y=notch_flat + body_d / 2, z=shoulder + shoulder_h
    )
    s3d.cut(body, notch)
    return s3d.join(body, lower)


def flat_relief(ob, diameter, flat, z, height):
    tool = s3d.at(
        s3d.box("flat relief", diameter * 2, diameter, height), y=flat + diameter / 2, z=z
    )
    return s3d.cut(ob, tool)
