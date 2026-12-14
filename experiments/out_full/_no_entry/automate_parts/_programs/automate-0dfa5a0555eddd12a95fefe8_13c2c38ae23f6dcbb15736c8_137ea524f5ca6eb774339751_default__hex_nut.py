import math

import sand3d as s3d


def hex_nut_alone():
    b0 = hex_nut_body()
    return s3d.assembly("hex_nut_alone", b0)


def hex_nut_body():
    return s3d.group(
        "hex_nut_body",
        s3d.transform(hex_nut("hex_nut"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def hex_nut(name, across=12.17, height=5, bore=8):
    blank = s3d.extrude(name, s3d.polygon(6, across / 0.9659), height)
    blank = s3d.at(blank, z=-height / 2, rz=15)
    s3d.hole(blank, bore)
    return blank
