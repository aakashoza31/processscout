import math

import sand3d as s3d


def backing_plate_alone():
    b0 = backing_plate_body()
    return s3d.assembly("backing_plate_alone", b0)


def backing_plate_body():
    return s3d.group(
        "backing_plate_body",
        s3d.transform(backing_plate("backing_plate"), x=0, y=0, z=113.7, rx=0, ry=0, rz=0),
    )


def backing_plate(name, w=145.48, t=4.32, h=227.4, bore_d=21.59):
    half_w = w / 2
    half_h = h / 2
    outline = s3d.poly(
        [
            (-half_w, half_h),
            (half_w, half_h),
            (half_w, 16),
            (34, -18),
            (24.8, -30),
            (24.8, -half_h),
            (-38, -half_h),
            (-half_w, -22),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    return plate
