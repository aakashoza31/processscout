import math

import sand3d as s3d


def left_side_alone():
    b0 = left_side_body()
    return s3d.assembly("left_side_alone", b0)


def left_side_body():
    return s3d.group(
        "left_side_body",
        s3d.transform(left_side("left_side"), x=0, y=0, z=500, rx=0, ry=0, rz=0),
    )


def left_side(name, width=550, depth=36, height=1000):
    main = s3d.extrude(name, s3d.rect(width - 10, depth), height, both=True)
    return s3d.at(main, x=5)
