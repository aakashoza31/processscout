import math

import sand3d as s3d


def height_adjustment_bar_alone():
    b0 = height_adjustment_bar_body()
    return s3d.assembly("height_adjustment_bar_alone", b0)


def height_adjustment_bar_body():
    return s3d.group(
        "height_adjustment_bar_body",
        s3d.transform(
            height_adjustment_bar("height_adjustment_bar"), x=0, y=0, z=49.53, rx=0, ry=0, rz=0
        ),
    )


def height_adjustment_bar(name, width=6.35, depth=5.5, height=99.06):
    bar = s3d.extrude(name, s3d.polygon(6, width), height, both=True)
    return bar
