import math

import sand3d as s3d


def large_cam_alone():
    b0 = large_cam_body()
    return s3d.assembly("large_cam_alone", b0)


def large_cam_body():
    return s3d.group(
        "large_cam_body",
        s3d.transform(large_cam("large_cam"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def large_cam(name, d=15, flange_l=6, shaft_d=4, shaft_l=12, bore_d=4.6, bore_pitch=9):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(d), flange_l, both=True), y=6, rx=90)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), y=-3, rx=90)
    cam = s3d.join(flange, shaft)
    face = s3d.Frame((0, 9, 0), normal=(0, 1, 0))
    s3d.hole(cam, bore_d, on=s3d.grid(2, 1, bore_pitch, on=face), depth=2)
    return cam
