import math

import sand3d as s3d


def bored_support_alone():
    b0 = bored_support_body()
    return s3d.assembly("bored_support_alone", b0)


def bored_support_body():
    return s3d.group(
        "bored_support_body",
        s3d.transform(bored_support("bored_support"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def bored_support(name, width=25, length=250, height=25):
    support = s3d.extrude(
        name,
        s3d.rect(width, height),
        length,
        both=True,
        on=s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1)),
    )
    s3d.hole(support, 5, on=s3d.Frame((0, -100, 0), normal=(1, 0, 0), up=(0, 0, 1)))
    s3d.hole(support, 5, on=s3d.Frame((0, 100, 0), normal=(1, 0, 0), up=(0, 0, 1)))
    s3d.hole(support, 10, depth=10, on=s3d.Frame((0, -120, 0), normal=(0, 1, 0), up=(0, 0, 1)))
    return support
