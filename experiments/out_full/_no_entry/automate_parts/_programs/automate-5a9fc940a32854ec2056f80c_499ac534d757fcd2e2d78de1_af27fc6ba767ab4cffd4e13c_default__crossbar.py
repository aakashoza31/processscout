import math

import sand3d as s3d


def crossbar_alone():
    b0 = crossbar_body()
    return s3d.assembly("crossbar_alone", b0)


def crossbar_body():
    return s3d.group(
        "crossbar_body",
        s3d.transform(crossbar("crossbar"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def crossbar(name, thickness=5, length=300, height=30):
    bar = s3d.extrude(name, s3d.rect(height, length, r=height / 2), thickness, both=True)
    s3d.at(bar, ry=90)
    return bar
