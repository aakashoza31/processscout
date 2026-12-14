import math

import sand3d as s3d


def end_support_alone():
    b0 = end_support_body()
    return s3d.assembly("end_support_alone", b0)


def end_support_body():
    return s3d.group(
        "end_support_body",
        s3d.transform(end_support("end_support"), x=0, y=0, z=127, rx=0, ry=0, rz=0),
    )


def end_support(name, width=184.15, thickness=19.05, height=254, bore_d=25.4, bore_z=88.9):
    half_w = width / 2
    half_h = height / 2
    top_half = thickness * 5 / 6
    run = (width - 2 * top_half) / 2
    shoulder = half_h - run
    outline = [
        (-half_w, -half_h),
        (half_w, -half_h),
        (half_w, shoulder),
        (top_half, half_h),
        (-top_half, half_h),
        (-half_w, shoulder),
    ]
    plate = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(0, 1, 0)))
    return plate
