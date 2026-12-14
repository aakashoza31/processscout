import math

import sand3d as s3d


def wedge_alone():
    b0 = wedge_body()
    return s3d.assembly("wedge_alone", b0)


def wedge_body():
    return s3d.group(
        "wedge_body",
        s3d.transform(wedge("wedge"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def wedge(name, w=75, d=77.94, h=45):
    profile = s3d.poly([(-d / 2, h / 2), (d / 2, h / 2), (d / 2, -h / 2)])
    part = s3d.extrude(name, profile, w, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    return part
