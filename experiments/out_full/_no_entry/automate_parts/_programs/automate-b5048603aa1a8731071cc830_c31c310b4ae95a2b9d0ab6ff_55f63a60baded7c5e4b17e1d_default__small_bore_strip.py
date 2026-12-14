import math

import sand3d as s3d


def small_bore_strip_alone():
    b0 = small_bore_strip_body()
    return s3d.assembly("small_bore_strip_alone", b0)


def small_bore_strip_body():
    return s3d.group(
        "small_bore_strip_body",
        s3d.transform(small_bore_strip("small_bore_strip"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def small_bore_strip(name, length=1046.1, width=330.2, thickness=12.7):
    half_l = length / 2
    half_w = width / 2
    inset = 88.9
    outline = s3d.poly(
        [(-half_l, half_w), (half_l, half_w), (half_l - inset, -half_w), (-half_l + inset, -half_w)]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    for x in (-387.35, -184.15, 184.15, 387.35):
        s3d.hole(plate, 147.32, on=(x, 38.1))
    slot = s3d.extrude("slot_tool", s3d.rect(101.6, 203.2), thickness + 2, both=True)
    slot = s3d.at(slot, y=-38.1)
    s3d.cut(plate, slot)
    return plate
