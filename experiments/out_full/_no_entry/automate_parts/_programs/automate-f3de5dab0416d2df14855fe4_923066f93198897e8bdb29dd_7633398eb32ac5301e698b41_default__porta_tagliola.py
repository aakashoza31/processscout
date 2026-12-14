import math

import sand3d as s3d


def porta_tagliola_alone():
    b0 = porta_tagliola_body()
    return s3d.assembly("porta_tagliola_alone", b0)


def porta_tagliola_body():
    return s3d.group(
        "porta_tagliola_body",
        s3d.transform(porta_tagliola("porta_tagliola"), x=0, y=0, z=34.5, rx=0, ry=0, rz=0),
    )


def porta_tagliola(
    name,
    w=200,
    d=153,
    h=69,
    t=3,
    bore=100,
    collar_d=106,
    upper_w=160,
    lower_w=182,
    rail_inner=154,
    flange_h=37,
    step=10,
    crown_w=60,
    radius=4,
):
    upper = s3d.at(s3d.extrude(name, s3d.rect(upper_w, d - t), t, both=True), y=-t / 2, z=t)
    lower = s3d.at(s3d.extrude("lower", s3d.rect(lower_w, d - t), t, both=True), y=-t / 2, z=-t)
    collar_length = (h - 3 * t) / 2
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(collar_d), collar_length, both=True),
        y=-t / 2,
        z=(h + 3 * t) / 4,
    )
    other = s3d.transform(s3d.copy(collar), mirror="z")
    rail_w = (lower_w - rail_inner) / 2
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(rail_w, d - t), t, both=True),
        x=(lower_w + rail_inner) / 4,
        y=-t / 2,
    )
    s3d.join(upper, lower, collar, other, rail, s3d.transform(s3d.copy(rail), mirror="x"))
    s3d.hole(upper, bore, on=(0, -t / 2))
    flange = rear_flange("flange", w, t, flange_h, step, crown_w, radius)
    s3d.at(flange, y=d / 2)
    return s3d.join(upper, flange)


def rear_flange(name, w, t, h, step, crown_w, radius):
    bottom = -h / 2
    shoulder = h / 2 - step
    top = h / 2
    profile = s3d.poly(
        [
            (-w / 2, bottom),
            (w / 2, bottom),
            (w / 2, shoulder),
            (crown_w / 2, shoulder),
            (crown_w / 2, top),
            (-crown_w / 2, top),
            (-crown_w / 2, shoulder),
            (-w / 2, shoulder),
        ],
        fillet=radius,
    )
    return s3d.at(s3d.extrude(name, profile, t), rx=90)
