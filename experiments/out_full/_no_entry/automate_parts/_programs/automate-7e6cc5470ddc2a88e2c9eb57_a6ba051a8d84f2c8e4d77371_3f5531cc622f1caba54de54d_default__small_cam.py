import math

import sand3d as s3d


def small_cam_alone():
    b0 = small_cam_body()
    return s3d.assembly("small_cam_alone", b0)


def small_cam_body():
    return s3d.group(
        "small_cam_body",
        s3d.transform(small_cam("small_cam"), x=0, y=0, z=6.65, rx=0, ry=0, rz=0),
    )


def small_cam(name, d=13.3, flange_l=6, stem_d=4, stem_l=12, bore_d=4.6, small_d=1):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(d), flange_l, both=True), rx=90, y=6)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), rx=90, y=-3)
    part = s3d.join(flange, stem)
    depth = flange_l * 0.375
    bores = s3d.at(
        s3d.extrude("bore", s3d.circle(bore_d), depth, both=True), rx=90, y=9 - depth / 2
    )
    bores = s3d.at(bores, on=s3d.grid(2, 1, 8, 0))
    s3d.cut(part, bores)
    little = s3d.at(
        s3d.extrude("small_bore", s3d.circle(small_d), depth, both=True),
        rx=90,
        y=9 - depth / 2,
        z=3.63,
    )
    s3d.cut(part, little)
    return part
