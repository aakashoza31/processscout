import math

import sand3d as s3d


def lead_screw_alone():
    b0 = lead_screw_body()
    return s3d.assembly("lead_screw_alone", b0)


def lead_screw_body():
    return s3d.group(
        "lead_screw_body",
        s3d.transform(lead_screw("lead_screw"), x=0, y=0, z=8.07, rx=0, ry=0, rz=0),
    )


def lead_screw(name, length=149.68, head_width=16.3, head_length=22, shaft_d=11.5, pitch=5):
    head_height = 16.14
    core_d = shaft_d * 0.91
    head = s3d.at(
        s3d.extrude("head", s3d.rect(head_width, head_length, r=1.2), head_height, both=True), y=-80
    )
    threaded = s3d.transform(
        s3d.at(s3d.thread("threaded_shaft", shaft_d, length, pitch), rx=-90), y=-68.68
    )
    core = s3d.transform(s3d.at(s3d.cylinder("thread_core", core_d, length), rx=-90), y=-68.68)
    end_shaft = s3d.transform(s3d.at(s3d.cylinder("end_shaft", 10, 5), rx=-90), y=81)
    tip = s3d.transform(s3d.at(s3d.cone("tip", 5.77, 5, d2=0), rx=-90), y=86)
    s3d.join(head, threaded, core, end_shaft, tip)
    return head
