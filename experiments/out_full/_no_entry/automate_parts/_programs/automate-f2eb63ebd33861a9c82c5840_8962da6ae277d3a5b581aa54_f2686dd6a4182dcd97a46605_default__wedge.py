import math

import sand3d as s3d


def wedge_alone():
    b0 = wedge_body()
    return s3d.assembly("wedge_alone", b0)


def wedge_body():
    return s3d.group(
        "wedge_body",
        s3d.transform(wedge("wedge"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def wedge(name):
    profile = s3d.poly([(-14.665, -12.7), (14.665, -12.7), (0, 12.7)])
    return s3d.extrude(name, profile, 76.2, both=True)
