import math

import sand3d as s3d


def shoulder_screw_alone():
    b0 = shoulder_screw_body()
    return s3d.assembly("shoulder_screw_alone", b0)


def shoulder_screw_body():
    return s3d.group(
        "shoulder_screw_body",
        s3d.transform(shoulder_screw("shoulder_screw"), x=0, y=0, z=2.99, rx=0, ry=0, rz=0),
    )


def shoulder_screw(
    name,
    shaft_d=1.72,
    shaft_l=18.98,
    neck_d=1.93,
    neck_l=0.22,
    head_d=5.5,
    head_l=0.62,
    pitch=0.95,
    thread_d=2.4,
    recess_w=0.35,
    shaft_y=-1.12,
    neck_y=8.87,
    head_y=9.74,
    cap_y=8.44,
    recess_l=1.5,
):
    shaft = s3d.at(s3d.thread(name, thread_d, shaft_l, pitch), rx=-90, y=shaft_y - shaft_l / 2)
    core = s3d.at(s3d.extrude("root", s3d.circle(shaft_d), shaft_l, both=True), rx=-90, y=shaft_y)
    runout = s3d.at(
        s3d.cone("runout", shaft_d, neck_y - neck_l / 2 - (shaft_y + shaft_l / 2), d2=neck_d),
        rx=-90,
        y=shaft_y + shaft_l / 2,
    )
    neck = s3d.at(s3d.extrude("neck", s3d.circle(neck_d), neck_l, both=True), rx=-90, y=neck_y)
    shoulder = s3d.at(
        s3d.cone("shoulder", neck_d, head_y - head_l / 2 - (neck_y - neck_l / 2), d2=neck_d + 0.8),
        rx=-90,
        y=neck_y - neck_l / 2,
    )
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), rx=-90, y=head_y)
    cap = dome_cap(head_d, cap_y, head_y - head_l / 2)
    screw = s3d.join(shaft, core, runout, neck, shoulder, head, cap)
    return cross_recess(screw, recess_w, recess_l, head_y)


def dome_cap(d, center, base):
    cap = s3d.at(s3d.sphere("cap", d), rx=-90, y=center - d / 2)
    return s3d.split(cap, s3d.Frame((0, base, 0), normal=(0, 1, 0)), keep="above")


def cross_recess(ob, width, length, floor):
    tool = s3d.at(
        s3d.extrude("slot", s3d.rect(width / 2, length), length * 2, taper=-5), rx=-90, y=floor
    )
    twin = s3d.transform(s3d.copy(tool), ry=90)
    return s3d.cut(ob, tool, twin)
