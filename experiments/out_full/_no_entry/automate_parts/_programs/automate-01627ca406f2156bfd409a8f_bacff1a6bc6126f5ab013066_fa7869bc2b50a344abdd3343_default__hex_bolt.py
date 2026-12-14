import math

import sand3d as s3d


def hex_bolt_alone():
    b0 = hex_bolt_body()
    return s3d.assembly("hex_bolt_alone", b0)


def hex_bolt_body():
    return s3d.group(
        "hex_bolt_body",
        s3d.transform(hex_bolt("hex_bolt"), x=0, y=0, z=4.45, rx=0, ry=0, rz=0),
    )


def hex_bolt(
    name,
    head_w=10.27,
    head_l=3.17,
    shaft_d=6.07,
    shaft_l=12.06,
    pitch=0.8,
    tip_d=4.8,
    recess_d=9.8,
    recess_t=1.27,
    recess_x=0.12,
    recess_y=11.73,
    front=8,
):
    shoulder = front - head_l
    head = s3d.extrude(name, s3d.polygon(6, head_w), head_l, both=True)
    head = s3d.at(head, rx=90, y=front - head_l / 2)
    shaft = male_thread(shaft_d, shaft_l, pitch)
    shaft = s3d.at(shaft, rx=90, y=shoulder)
    tip = s3d.at(
        s3d.cone("tip", shaft_d, (shaft_d - tip_d) / 2, d2=tip_d), rx=90, y=shoulder - shaft_l
    )
    head = s3d.join(head, shaft, tip)
    return mill_recess(head, recess_d, recess_t, recess_x, recess_y)


def male_thread(diameter, length, pitch):
    ridge = s3d.thread("shaft", diameter, length, pitch)
    core = s3d.cylinder("root", diameter - pitch / 2, length)
    return s3d.join(ridge, core)


def mill_recess(ob, diameter, thickness, x, y):
    return s3d.hole(ob, diameter, depth=thickness, on=s3d.Frame((x, y, thickness / 2)))
