import math

import sand3d as s3d


def upper_retainer_plate_alone():
    b0 = upper_retainer_plate_body()
    return s3d.assembly("upper_retainer_plate_alone", b0)


def upper_retainer_plate_body():
    return s3d.group(
        "upper_retainer_plate_body",
        s3d.transform(
            upper_retainer_plate("upper_retainer_plate"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0
        ),
    )


def upper_retainer_plate(
    name, w=152.4, d=171.45, t=6.35, outer_d=133.35, bore_d=92.08, tab_d=38.1, small_d=19.3
):
    cx = -9.52
    tab_r = tab_d / 2
    plate = s3d.at(s3d.extrude(name, s3d.circle(outer_d), t, both=True), x=cx)
    lugs = [
        s3d.at(s3d.extrude("lug", s3d.circle(tab_d), t, both=True), x=57.15),
        s3d.at(s3d.extrude("lug", s3d.circle(tab_d), t, both=True), x=cx, y=66.67),
        s3d.at(s3d.extrude("lug", s3d.circle(tab_d), t, both=True), x=cx, y=-66.67),
    ]
    s3d.join(plate, lugs)
    s3d.hole(plate, bore_d, on=[(cx, 0)])
    s3d.hole(plate, small_d, depth=t / 2, on=[(cx, 66.67, t / 2), (cx, -66.67, t / 2)])
    hex_tool = s3d.at(s3d.extrude("hex", s3d.polygon(6, 30), t, both=True), x=57.15)
    s3d.cut(plate, hex_tool)
    return plate
