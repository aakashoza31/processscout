import math

import sand3d as s3d


def triangular_wedge_alone():
    b0 = triangular_wedge_body()
    return s3d.assembly("triangular_wedge_alone", b0)


def triangular_wedge_body():
    return s3d.group(
        "triangular_wedge_body",
        s3d.transform(triangular_wedge("triangular_wedge"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def triangular_wedge(name, w=90.86, d=77.84, h=70):
    profile = s3d.poly([(-w / 2, -d / 2), (w / 2, 0), (w / 2 * 0.1, d / 2)])
    solid = s3d.extrude(name, profile, h)
    return s3d.at(solid, z=-h / 2)
