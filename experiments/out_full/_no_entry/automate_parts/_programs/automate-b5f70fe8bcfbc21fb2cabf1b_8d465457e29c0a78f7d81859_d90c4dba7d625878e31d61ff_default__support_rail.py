import math

import sand3d as s3d


def support_rail_alone():
    b0 = support_rail_body()
    return s3d.assembly("support_rail_alone", b0)


def support_rail_body():
    return s3d.group(
        "support_rail_body",
        s3d.transform(support_rail("support_rail"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def support_rail(name, diameter=25.4, length=1066.8, bore_d=15.88, bore_depth=12.7, pitch=279.4):
    rail = s3d.extrude(
        "rail", s3d.circle(diameter), length, both=True, on=s3d.Frame(normal=(0, 1, 0))
    )
    face = s3d.Frame(origin=(-diameter / 2, 0, 0), normal=(-1, 0, 0))
    s3d.hole(
        rail, bore_d, depth=bore_depth, on=s3d.grid(1, 4, 0, pitch, on=face).move(y=-1.5 * pitch)
    )
    return rail
