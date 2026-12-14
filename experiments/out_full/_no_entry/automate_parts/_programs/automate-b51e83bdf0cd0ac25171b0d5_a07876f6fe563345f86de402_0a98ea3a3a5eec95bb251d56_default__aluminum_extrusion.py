import math

import sand3d as s3d


def aluminum_extrusion_alone():
    b0 = aluminum_extrusion_body()
    return s3d.assembly("aluminum_extrusion_alone", b0)


def aluminum_extrusion_body():
    return s3d.group(
        "aluminum_extrusion_body",
        s3d.transform(aluminum_extrusion("aluminum_extrusion"), x=0, y=0, z=250, rx=0, ry=0, rz=0),
    )


def aluminum_extrusion(name, w=40, d=20, length=500):
    body = s3d.extrude(name, s3d.rect(w, d), length, both=True)
    cavity = s3d.at(s3d.extrude("core_void", s3d.polygon(8, 14), length + 2, both=True), rz=22.5)
    bores = s3d.at(s3d.cylinder("bore", 4.2, length + 2), z=-(length + 2) / 2)
    bores = s3d.at(bores, on=s3d.grid(2, 1, 20))
    s3d.cut(body, cavity, bores)
    return body
