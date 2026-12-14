import math

import sand3d as s3d


def pinion_gear_alone():
    b0 = pinion_gear_body()
    return s3d.assembly("pinion_gear_alone", b0)


def pinion_gear_body():
    return s3d.group(
        "pinion_gear_body",
        s3d.transform(pinion_gear("pinion_gear"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def pinion_gear(name, d=28.63, width=6, bore=2.1):
    teeth = 14
    module = d / (teeth + 2)
    gear = s3d.gear(name, teeth, module, width, bore=bore, angle=45)
    return s3d.at(gear, z=-width / 2, rz=90)
