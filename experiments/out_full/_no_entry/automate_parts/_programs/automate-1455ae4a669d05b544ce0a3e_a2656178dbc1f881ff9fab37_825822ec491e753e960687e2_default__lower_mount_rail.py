import math

import sand3d as s3d


def lower_mount_rail_alone():
    b0 = lower_mount_rail_body()
    return s3d.assembly("lower_mount_rail_alone", b0)


def lower_mount_rail_body():
    return s3d.group(
        "lower_mount_rail_body",
        s3d.transform(lower_mount_rail("lower_mount_rail"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def lower_mount_rail(name):
    rail = s3d.extrude(name, s3d.rect(240, 60), 10, both=True)
    s3d.hole(rail, 12, on=[(-80, -15), (0, -15), (90, -15)])
    return rail
