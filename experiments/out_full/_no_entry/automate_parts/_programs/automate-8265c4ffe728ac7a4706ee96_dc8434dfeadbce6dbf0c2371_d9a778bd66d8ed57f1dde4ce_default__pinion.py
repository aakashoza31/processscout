import math

import sand3d as s3d


def pinion_alone():
    b0 = pinion_body()
    return s3d.assembly("pinion_alone", b0)


def pinion_body():
    return s3d.group(
        "pinion_body",
        s3d.transform(pinion("pinion"), x=0, y=0, z=8.44, rx=0, ry=0, rz=0),
    )


def pinion(name, width=4.5, outside=17, bore_d=6.5, teeth=15):
    module = outside / (teeth + 2)
    gear = s3d.gear(name, teeth, module, width, bore=bore_d)
    gear = s3d.at(gear, rx=90, y=width / 2)
    return s3d.transform(gear, ry=-90)
