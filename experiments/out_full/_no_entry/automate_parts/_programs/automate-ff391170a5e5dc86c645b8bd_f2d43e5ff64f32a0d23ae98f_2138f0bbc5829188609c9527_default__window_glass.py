import math

import sand3d as s3d


def window_glass_alone():
    b0 = window_glass_body()
    return s3d.assembly("window_glass_alone", b0)


def window_glass_body():
    return s3d.group(
        "window_glass_body",
        s3d.transform(window_glass("window_glass"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def window_glass(name, diameter=100, thickness=10.4):
    disk = s3d.at(s3d.cylinder("window_glass_body", diameter, thickness), y=thickness / 2, rx=90)
    s3d.chamfer(disk, 1, angle=45, edges="top bottom")
    return disk
