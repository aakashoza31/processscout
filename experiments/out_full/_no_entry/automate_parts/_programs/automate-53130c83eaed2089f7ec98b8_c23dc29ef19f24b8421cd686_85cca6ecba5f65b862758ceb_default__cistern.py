import math

import sand3d as s3d


def cistern_alone():
    b0 = cistern_body()
    return s3d.assembly("cistern_alone", b0)


def cistern_body():
    return s3d.group(
        "cistern_body",
        s3d.transform(cistern("cistern"), x=0, y=0, z=227.06, rx=0, ry=0, rz=0),
    )


def cistern(name, width=100, depth=348.68, height=450):
    body = s3d.extrude(name, s3d.rect(height, depth, r=25), width, both=True)
    body = s3d.fillet(body, 18, edges="all")
    return s3d.at(body, ry=90, z=2.06)
