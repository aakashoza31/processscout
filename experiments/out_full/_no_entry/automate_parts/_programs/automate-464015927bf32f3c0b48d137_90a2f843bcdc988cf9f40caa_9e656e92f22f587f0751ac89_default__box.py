import math

import sand3d as s3d


def box_alone():
    b0 = box_body()
    return s3d.assembly("box_alone", b0)


def box_body():
    return s3d.group(
        "box_body",
        s3d.transform(box("box"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def box(name, w=45, d=25.4, h=45, bore_d=19.05, edge_r=5):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = s3d.fillet(body, edge_r, edges="all")
    s3d.hole(body, bore_d, on=s3d.local(body, -0.36, 0, -1.27, rx=90))
    return body
