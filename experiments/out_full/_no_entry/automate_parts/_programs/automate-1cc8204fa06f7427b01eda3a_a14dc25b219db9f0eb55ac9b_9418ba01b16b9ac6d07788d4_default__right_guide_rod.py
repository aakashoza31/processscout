import math

import sand3d as s3d


def right_guide_rod_alone():
    b0 = right_guide_rod_body()
    return s3d.assembly("right_guide_rod_alone", b0)


def right_guide_rod_body():
    return s3d.group(
        "right_guide_rod_body",
        s3d.transform(right_guide_rod("right_guide_rod"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def right_guide_rod(name, diameter=16, length=120, bore_diameter=10, bore_depth=9):
    rod = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    drill_bores(rod, bore_diameter, bore_depth, length)
    return rod


def drill_bores(rod, diameter, depth, length):
    first = s3d.at(s3d.cylinder("bore_tool", diameter, depth), y=3.5, z=-2, rx=90)
    second = s3d.at(s3d.cylinder("bore_tool", diameter, depth), y=3.5, z=length / 2 - 12, rx=90)
    s3d.cut(rod, first, second)
