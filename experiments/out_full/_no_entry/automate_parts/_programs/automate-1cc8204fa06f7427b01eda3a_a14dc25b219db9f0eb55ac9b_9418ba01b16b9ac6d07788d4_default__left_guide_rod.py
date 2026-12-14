import math

import sand3d as s3d


def left_guide_rod_alone():
    b0 = left_guide_rod_body()
    return s3d.assembly("left_guide_rod_alone", b0)


def left_guide_rod_body():
    return s3d.group(
        "left_guide_rod_body",
        s3d.transform(left_guide_rod("left_guide_rod"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def left_guide_rod(name, diameter=16, length=120, bore_d=10, bore_depth=9):
    rod = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), bore_depth, both=True), rx=90)
    s3d.cut(rod, s3d.at(s3d.copy(bore), y=-3.5, z=-2), s3d.at(s3d.copy(bore), y=-3.5, z=48))
    return rod
