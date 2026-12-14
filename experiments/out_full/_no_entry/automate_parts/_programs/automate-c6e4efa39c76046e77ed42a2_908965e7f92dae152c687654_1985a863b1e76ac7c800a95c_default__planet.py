import math

import sand3d as s3d


def planet_alone():
    b0 = planet_body()
    return s3d.assembly("planet_alone", b0)


def planet_body():
    return s3d.group(
        "planet_body",
        s3d.transform(planet("planet"), x=0, y=0, z=11.41, rx=0, ry=0, rz=0),
    )


def planet(name, width=5, module=2.05, bore_d=8):
    gear = s3d.gear(name, 9, module, width, bore=bore_d)
    key = s3d.extrude("keyway", s3d.rect(bore_d / 4, bore_d / 2), width + 2, both=True)
    key = s3d.at(key, y=bore_d / 2, z=width / 2)
    s3d.cut(gear, key)
    gear = s3d.at(gear, rx=90, x=0.24, y=width / 2)
    return s3d.transform(gear, ry=20)
