import math

import sand3d as s3d


def shelf_alone():
    b0 = shelf_body()
    return s3d.assembly("shelf_alone", b0)


def shelf_body():
    return s3d.group(
        "shelf_body",
        s3d.transform(shelf("shelf"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def shelf(name, width=304.8, depth=127, thickness=19.05):
    base = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    recess = s3d.extrude(
        "edge_recess",
        s3d.rect(width * 0.75 + thickness / 3, thickness * 2 / 3, r=thickness / 3),
        thickness * 2,
        both=True,
    )
    recess = s3d.at(recess, y=-depth / 2 + thickness / 3)
    s3d.cut(base, recess)
    return base
