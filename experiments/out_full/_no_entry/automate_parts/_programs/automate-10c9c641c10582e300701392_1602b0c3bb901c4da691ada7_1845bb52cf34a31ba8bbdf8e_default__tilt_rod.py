import math

import sand3d as s3d


def tilt_rod_alone():
    b0 = tilt_rod_body()
    return s3d.assembly("tilt_rod_alone", b0)


def tilt_rod_body():
    return s3d.group(
        "tilt_rod_body",
        s3d.transform(tilt_rod("tilt_rod"), x=0, y=0, z=4.18, rx=0, ry=0, rz=0),
    )


def tilt_rod(name, length=303.7, diameter=8):
    rod = s3d.thread(name, diameter, length, 1.5)
    return s3d.at(rod, rx=90, y=length / 2 + 0.5421)
