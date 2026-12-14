import math

import sand3d as s3d


def hex_nut_alone():
    b0 = hex_nut_body()
    return s3d.assembly("hex_nut_alone", b0)


def hex_nut_body():
    return s3d.group(
        "hex_nut_body",
        s3d.transform(hex_nut("hex_nut"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def hex_nut(name, across_corners=34.64, thickness=10, bore_d=20):
    blank = s3d.at(
        s3d.extrude(name, s3d.polygon(6, across_corners), thickness), rx=90, y=thickness / 2, z=15
    )
    s3d.hole(blank, bore_d, on=s3d.Frame((0, 0, 15), normal=(0, 1, 0)))
    return s3d.transform(blank, z=-15)
