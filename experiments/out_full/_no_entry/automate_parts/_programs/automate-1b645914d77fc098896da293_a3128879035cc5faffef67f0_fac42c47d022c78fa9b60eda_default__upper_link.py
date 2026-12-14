import math

import sand3d as s3d


def upper_link_alone():
    b0 = upper_link_body()
    return s3d.assembly("upper_link_alone", b0)


def upper_link_body():
    return s3d.group(
        "upper_link_body",
        s3d.transform(upper_link("upper_link"), x=0, y=0, z=55.51, rx=0, ry=0, rz=0),
    )


def upper_link(name, length=1092.2, rod_d=50.8, lug_d=50.8, bore_d=25.4):
    rod = s3d.at(s3d.extrude(name, s3d.circle(rod_d), length, both=True), y=-3.6, z=-30.11, rx=90)
    mid_lug = s3d.at(
        s3d.extrude("middle_lug", s3d.circle(lug_d), 25.4, both=True), y=263.1, z=20.69, ry=90
    )
    mid_tool = s3d.at(
        s3d.extrude("middle_bore_tool", s3d.circle(bore_d), 40, both=True), y=263.1, z=20.69, ry=90
    )
    s3d.cut(mid_lug, mid_tool)
    end_lug = s3d.at(
        s3d.extrude("end_lug", s3d.circle(lug_d), 25.4, both=True), y=-542.5, z=28.03, ry=90
    )
    end_tool = s3d.at(
        s3d.extrude("end_bore_tool", s3d.circle(bore_d), 40, both=True), y=-547.02, z=28.03, ry=90
    )
    s3d.cut(end_lug, end_tool)
    part = s3d.join(rod, mid_lug, end_lug, s3d.at(s3d.sphere("tip", rod_d), y=542.5, z=-rod_d / 2))
    s3d.hole(part, bore_d, on=s3d.Frame((-0, -519.22, -35.19), normal=(1, 0, 0)))
    return part
