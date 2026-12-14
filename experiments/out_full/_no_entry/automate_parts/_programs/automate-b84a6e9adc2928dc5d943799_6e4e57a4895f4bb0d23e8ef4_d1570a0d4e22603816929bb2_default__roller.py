import math

import sand3d as s3d


def roller_alone():
    b0 = roller_body()
    return s3d.assembly("roller_alone", b0)


def roller_body():
    return s3d.group(
        "roller_body",
        s3d.transform(roller("roller"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def roller(name, length=19, hub_d=12, shaft_d=4):
    end_len = (length - 11) / 2
    core = s3d.extrude(
        name, s3d.circle(shaft_d), 11, both=True, on=s3d.Frame((-0, 0, 0), normal=(1, 0, 0))
    )
    left = s3d.extrude(
        name, s3d.circle(hub_d), end_len, both=True, on=s3d.Frame((-7.5, 0, 0), normal=(1, 0, 0))
    )
    right = s3d.extrude(
        name, s3d.circle(hub_d), end_len, both=True, on=s3d.Frame((7.5, 0, 0), normal=(1, 0, 0))
    )
    return s3d.join(left, core, right)
