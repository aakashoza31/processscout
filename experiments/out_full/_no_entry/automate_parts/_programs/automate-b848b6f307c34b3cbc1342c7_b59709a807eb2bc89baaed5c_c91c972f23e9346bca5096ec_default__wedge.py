import math

import sand3d as s3d


def wedge_alone():
    b0 = wedge_body()
    return s3d.assembly("wedge_alone", b0)


def wedge_body():
    return s3d.group(
        "wedge_body",
        s3d.transform(wedge("wedge"), x=0, y=0, z=4.33, rx=0, ry=0, rz=0),
    )


def wedge(name, w=4, d=10, h=8.66):
    triangle = s3d.extrude(
        name, s3d.poly([(h / 2, -d / 2), (h / 2, d / 2), (-h / 2, 0)]), w, both=True
    )
    return s3d.at(triangle, ry=90)
