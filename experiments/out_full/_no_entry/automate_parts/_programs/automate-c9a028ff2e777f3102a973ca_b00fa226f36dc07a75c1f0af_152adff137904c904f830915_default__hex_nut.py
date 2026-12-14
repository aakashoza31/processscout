import math

import sand3d as s3d


def hex_nut_alone():
    b0 = hex_nut_body()
    return s3d.assembly("hex_nut_alone", b0)


def hex_nut_body():
    return s3d.group(
        "hex_nut_body",
        s3d.transform(hex_nut("hex_nut"), x=0, y=0, z=4.81, rx=0, ry=0, rz=0),
    )


def hex_nut(name, across_corners=11, thickness=3.18, bore_d=6.35):
    outer = s3d.extrude(name, s3d.polygon(6, across_corners), thickness, both=True)
    outer = s3d.transform(outer, rx=90)
    bore_frame = s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(outer, bore_d, on=bore_frame)
    return outer
