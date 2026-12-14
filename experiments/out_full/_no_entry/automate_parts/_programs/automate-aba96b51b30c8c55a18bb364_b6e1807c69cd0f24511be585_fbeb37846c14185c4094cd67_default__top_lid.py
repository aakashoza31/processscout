import math

import sand3d as s3d


def top_lid_alone():
    b0 = top_lid_body()
    return s3d.assembly("top_lid_alone", b0)


def top_lid_body():
    return s3d.group(
        "top_lid_body",
        s3d.transform(top_lid("top_lid"), x=0, y=0, z=1.25, rx=0, ry=0, rz=0),
    )


def top_lid(name, w=50, d=80, t=2.5):
    lid = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.chamfer(lid, 1.1, edges="all")
    return lid
