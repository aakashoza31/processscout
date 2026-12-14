import math

import sand3d as s3d


def gt2_timing_pulley_alone():
    b0 = gt2_timing_pulley_body()
    return s3d.assembly("gt2_timing_pulley_alone", b0)


def gt2_timing_pulley_body():
    return s3d.group(
        "gt2_timing_pulley_body",
        s3d.transform(gt2_timing_pulley("gt2_timing_pulley"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def gt2_timing_pulley(name, length=14, width=12, height=12):
    bore_d = 5
    hub_d = 8.46
    flange_d = 12
    end_len = 1
    hub_len = 7
    rear_len = 6
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), end_len, both=True), ry=90, x=6.5)
    hub = s3d.at(s3d.extrude(name, s3d.circle(hub_d), hub_len, both=True), ry=90, x=2.5)
    rear = s3d.at(s3d.extrude(name, s3d.circle(flange_d), rear_len, both=True), ry=90, x=-4)
    part = s3d.join(flange, hub, rear)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), length, both=True), ry=90)
    part = s3d.cut(part, bore)
    side_hole = s3d.at(
        s3d.extrude("set_screw", s3d.circle(2.5), 3.83, both=True), rx=90, x=-4, y=-4.08
    )
    top_hole = s3d.at(s3d.extrude("set_screw", s3d.circle(2.5), 3.83, both=True), x=-4, z=4.08)
    part = s3d.cut(part, side_hole, top_hole)
    return part
