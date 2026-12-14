import math

import sand3d as s3d


def crossbar_alone():
    b0 = crossbar_body()
    return s3d.assembly("crossbar_alone", b0)


def crossbar_body():
    return s3d.group(
        "crossbar_body",
        s3d.transform(crossbar("crossbar"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def crossbar(name, length=900, width=20, height=50):
    return s3d.extrude(name, s3d.rect(length, width), height, both=True)
