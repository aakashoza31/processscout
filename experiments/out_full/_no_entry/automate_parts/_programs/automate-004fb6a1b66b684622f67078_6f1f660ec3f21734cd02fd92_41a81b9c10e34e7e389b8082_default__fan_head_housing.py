import math

import sand3d as s3d


def fan_head_housing_alone():
    b0 = fan_head_housing_body()
    return s3d.assembly("fan_head_housing_alone", b0)


def fan_head_housing_body():
    return s3d.group(
        "fan_head_housing_body",
        s3d.transform(fan_head_housing("fan_head_housing"), x=0, y=0, z=30.95, rx=0, ry=0, rz=0),
    )


def fan_head_housing(
    name,
    width=77.23,
    depth=45.2,
    height=61.91,
    bore_length=65,
    nose_d=35.66,
    bore_d=30,
    end_t=5,
    tilt=75,
    bolt_d=2.5,
    bolt_circle=37,
    slot_length=32,
    slot_width=10,
    pad_d=30,
    slot_x=2.26,
):
    length = bore_length + end_t
    housing = s3d.cone(name, nose_d, length, d2=depth - 0.2)
    housing = s3d.fillet(housing, end_t, edges="bottom")
    housing = axial_bores(housing, bore_d, bore_length, bolt_d, bolt_circle)
    housing = s3d.at(housing, z=-length / 2)
    housing = s3d.transform(housing, ry=-tilt, x=slot_x / 2)
    housing = mounting_pad(housing, pad_d, end_t, slot_length, slot_width, height, slot_x)
    return housing


def axial_bores(ob, bore_d, bore_length, bolt_d, bolt_circle):
    ob = s3d.hole(ob, bore_d, depth=bore_length, on=ob.face("top"))
    ob = s3d.hole(ob, 6.1, on=ob.face("bottom"))
    ob = s3d.hole(ob, bolt_d, depth=7, on=s3d.ring(6, bolt_circle / 2, on=ob.face("top")))
    return ob


def mounting_pad(ob, pad_d, end_t, slot_length, slot_width, height, slot_x):
    pad = s3d.at(
        s3d.cylinder("mounting_pad", pad_d, end_t), z=-height / 2 + end_t * 2 + end_t / 4, x=slot_x
    )
    ob = s3d.join(ob, pad)
    ob = s3d.pocket(
        ob,
        s3d.rect(slot_length, slot_width),
        depth=height / 2,
        on=s3d.Frame((slot_x, 0, -height / 2), normal=(0, 0, -1)),
    )
    web = slot_width / 10
    slots = s3d.grid(1, 2, 0, (slot_width + web) / 2, on=s3d.Frame((slot_x, 0, height / 2)))
    ob = s3d.pocket(ob, s3d.rect(slot_length, (slot_width - web) / 2), depth=height / 2, on=slots)
    return ob
