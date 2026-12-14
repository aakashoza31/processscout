import math

import sand3d as s3d


def latch_bar_alone():
    b0 = latch_bar_body()
    return s3d.assembly("latch_bar_alone", b0)


def latch_bar_body():
    return s3d.group(
        "latch_bar_body",
        s3d.transform(latch_bar("latch_bar"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def latch_bar(name, length=30, width=7.8, thickness=4):
    bar = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(bar, 5, on=[(-10.5, 0), (0, 0)])
    s3d.hole(bar, 2, on=(-5.25, 0))
    s3d.hole(bar, 2, on=(5.25, 0))
    s3d.hole(bar, 5, on=(10.5, 0))
    return bar
