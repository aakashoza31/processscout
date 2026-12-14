import math

import sand3d as s3d


def upper_mount_rail_alone():
    b0 = upper_mount_rail_body()
    return s3d.assembly("upper_mount_rail_alone", b0)


def upper_mount_rail_body():
    return s3d.group(
        "upper_mount_rail_body",
        s3d.transform(upper_mount_rail("upper_mount_rail"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def upper_mount_rail(name, length=240, width=60, thickness=10, hole_d=12):
    rail = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(rail, hole_d, on=[(-80, 15), (90, 15), (0, 12.16)])
    return rail
