import math

import sand3d as s3d


def vent_louver_alone():
    b0 = vent_louver_body()
    return s3d.assembly("vent_louver_alone", b0)


def vent_louver_body():
    return s3d.group(
        "vent_louver_body",
        s3d.transform(vent_louver("vent_louver"), x=0, y=0, z=1.98, rx=0, ry=0, rz=0),
    )


def vent_louver(name, length=215.9, width=43.66, thickness=3.96):
    blade = s3d.extrude(name, s3d.rect(length, width), thickness)
    shaft = s3d.at(
        s3d.extrude(name + "_shaft", s3d.circle(thickness), length, both=True),
        ry=90,
        z=thickness / 2,
    )
    s3d.join(blade, shaft)
    return s3d.at(blade, z=-thickness / 2)
