import math

import sand3d as s3d


def notched_crossbar_alone():
    b0 = notched_crossbar_body()
    return s3d.assembly("notched_crossbar_alone", b0)


def notched_crossbar_body():
    return s3d.group(
        "notched_crossbar_body",
        s3d.transform(notched_crossbar("notched_crossbar"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def notched_crossbar(name, length=546.1, depth=12.7, height=19.05):
    bar = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    bore = s3d.extrude("bore", s3d.circle(depth), depth, both=True)
    bore = s3d.at(bore, rx=90)
    first = s3d.at(s3d.copy(bore), x=length / 2 - 38.1, z=6.48)
    second = s3d.at(s3d.copy(bore), x=length / 2 - 88.9, z=6.48)
    s3d.cut(bar, first, second)
    return bar
