import math

import sand3d as s3d


def hex_bolt_alone():
    b0 = hex_bolt_body()
    return s3d.assembly("hex_bolt_alone", b0)


def hex_bolt_body():
    return s3d.group(
        "hex_bolt_body",
        s3d.transform(hex_bolt("hex_bolt"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def hex_bolt(
    name,
    shaft_d=50.8,
    shaft_l=132.08,
    head_d=117.32,
    head_l=25.4,
    pitch=15.875,
    thread_d=66.04,
    bevel=5.08,
):
    head_y = shaft_l / 2 + head_l / 2 - 8.89
    head_bottom = head_y - head_l / 2
    tip_y = head_bottom - shaft_l - 7.62
    core = s3d.at(
        s3d.cylinder(name, shaft_d, head_bottom - tip_y - bevel / 2), rx=-90, y=tip_y + bevel / 2
    )
    threads = bolt_thread(shaft_d, thread_d, pitch, shaft_l - pitch / 2, bevel)
    threads = s3d.at(threads, rx=-90, y=tip_y + pitch / 2 - bevel / 4)
    tip = s3d.at(s3d.cone("tip", shaft_d - bevel, bevel / 2, d2=shaft_d), rx=-90, y=tip_y)
    neck = s3d.at(
        s3d.cone("neck", shaft_d, bevel, d2=shaft_d + 2 * bevel), rx=-90, y=head_bottom - bevel
    )
    head = s3d.at(s3d.extrude("head", s3d.polygon(6, head_d), head_l, both=True), rx=90, y=head_y)
    s3d.chamfer(head, bevel, edges="top bottom", angle=45)
    return s3d.join(core, threads, tip, neck, head)


def bolt_thread(root, major, pitch, length, crest):
    height = (major - root) / 2
    profile = s3d.poly(
        [
            (-height / 2, -crest / 2),
            (height / 2 + crest / 4, -crest * 0.75),
            (height / 2 + crest / 4, crest * 0.75),
            (-height / 2, crest / 2),
        ]
    )
    return s3d.sweep("thread", profile, s3d.helix((root + major) / 2, pitch, length), frenet=True)
