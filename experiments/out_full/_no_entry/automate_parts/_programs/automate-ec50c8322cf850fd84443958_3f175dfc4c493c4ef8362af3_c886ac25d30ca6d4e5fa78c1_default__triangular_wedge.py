import math

import sand3d as s3d


def triangular_wedge_alone():
    b0 = triangular_wedge_body()
    return s3d.assembly("triangular_wedge_alone", b0)


def triangular_wedge_body():
    return s3d.group(
        "triangular_wedge_body",
        s3d.transform(triangular_wedge("triangular_wedge"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def triangular_wedge(name, w=100.75, d=73.01, h=50.8):
    profile = s3d.poly([(-w / 2, -d / 2), (w / 6, d / 2), (w / 2, -0.27 * d)])
    return s3d.extrude(name, profile, h, both=True)
