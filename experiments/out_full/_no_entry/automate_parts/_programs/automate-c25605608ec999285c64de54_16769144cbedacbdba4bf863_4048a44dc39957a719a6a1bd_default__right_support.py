import math

import sand3d as s3d


def right_support_alone():
    b0 = right_support_body()
    return s3d.assembly("right_support_alone", b0)


def right_support_body():
    return s3d.group(
        "right_support_body",
        s3d.transform(right_support("right_support"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def right_support(name, width=19.05, depth=76.2, height=101.6):
    body = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    return side_rebate(body, width, depth, height / 4)


def side_rebate(body, width, depth, upper_z):
    face = s3d.Frame(origin=(-width / 2, 0, upper_z - width / 2), normal=(-1, 0, 0))
    return s3d.pocket(body, s3d.rect(depth, width), depth=width / 2, on=face)
