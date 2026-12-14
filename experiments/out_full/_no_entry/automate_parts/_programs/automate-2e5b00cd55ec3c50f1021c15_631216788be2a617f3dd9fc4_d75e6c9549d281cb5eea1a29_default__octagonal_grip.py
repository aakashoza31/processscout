import math

import sand3d as s3d


def octagonal_grip_alone():
    b0 = octagonal_grip_body()
    return s3d.assembly("octagonal_grip_alone", b0)


def octagonal_grip_body():
    return s3d.group(
        "octagonal_grip_body",
        s3d.transform(octagonal_grip("octagonal_grip"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def octagonal_grip(name, width=30, depth=30, height=40):
    radius = width / 2
    prism = s3d.extrude(name, s3d.polygon(8, 2 * radius), height, both=True)
    return prism
