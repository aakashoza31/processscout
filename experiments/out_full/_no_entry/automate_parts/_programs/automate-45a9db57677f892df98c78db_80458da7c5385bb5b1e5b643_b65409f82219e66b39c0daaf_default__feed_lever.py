import math

import sand3d as s3d


def feed_lever_alone():
    b0 = feed_lever_body()
    return s3d.assembly("feed_lever_alone", b0)


def feed_lever_body():
    return s3d.group(
        "feed_lever_body",
        s3d.transform(feed_lever("feed_lever"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def feed_lever(name, width=19.05, length=342.9, height=50.8, bore_d=12.7):
    half_l = length / 2
    half_h = height / 2
    neck_y = -96.96
    waist = 6.35
    outline = s3d.poly(
        [
            (-half_l, -half_h),
            (neck_y - 15, -half_h),
            (neck_y, -waist),
            (neck_y + 15, -half_h),
            (half_l, -half_h),
            (half_l, half_h),
            (neck_y + 15, half_h),
            (neck_y, waist),
            (neck_y - 15, half_h),
            (-half_l, half_h),
        ]
    )
    plate = s3d.extrude(name, outline, width, both=True)
    plate = s3d.at(plate, rx=90, rz=90)
    s3d.hole(
        plate,
        bore_d,
        on=[s3d.Frame((0, 31.75, 0), normal=(1, 0, 0)), s3d.Frame((0, 127, 0), normal=(1, 0, 0))],
    )
    return plate
