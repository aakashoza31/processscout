import math

import sand3d as s3d


def bushing_alone():
    b0 = bushing_body()
    return s3d.assembly("bushing_alone", b0)


def bushing_body():
    return s3d.group(
        "bushing_body",
        s3d.transform(bushing("bushing"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def bushing(name, outer_d=19.05, bore_d=12.7, length=25.4, chamfer_d=14.22, outer_chamfer_d=17.53):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True, on=s3d.Frame(normal=(0, 1, 0)))
    s3d.hole(body, bore_d, on=s3d.Frame(normal=(0, 1, 0)))
    s3d.hole(body, bore_d, depth=0.76, csk=(chamfer_d, 90), on=s3d.bbox(body, "+Y"))
    s3d.hole(body, bore_d, depth=0.76, csk=(chamfer_d, 90), on=s3d.bbox(body, "-Y"))
    s3d.chamfer(body, 0.76, edges="top bottom")
    return body
