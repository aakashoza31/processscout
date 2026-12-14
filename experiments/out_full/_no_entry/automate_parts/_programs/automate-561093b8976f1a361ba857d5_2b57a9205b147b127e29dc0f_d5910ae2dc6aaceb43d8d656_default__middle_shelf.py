import math

import sand3d as s3d


def middle_shelf_alone():
    b0 = middle_shelf_body()
    return s3d.assembly("middle_shelf_alone", b0)


def middle_shelf_body():
    return s3d.group(
        "middle_shelf_body",
        s3d.transform(middle_shelf("middle_shelf"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def middle_shelf(name, length=1870, depth=340, thickness=100):
    shelf = s3d.extrude(name, s3d.rect(length, depth), thickness, both=True)
    return shelf
