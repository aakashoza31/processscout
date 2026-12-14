import math

import sand3d as s3d


def cuvette_alone():
    b0 = cuvette_body()
    return s3d.assembly("cuvette_alone", b0)


def cuvette_body():
    return s3d.group(
        "cuvette_body",
        s3d.transform(cuvette("cuvette"), x=0, y=0, z=26.16, rx=0, ry=0, rz=0),
    )


def cuvette(name, w=13.05, d=13.05, h=52.32):
    wall = (w - 10) / 2
    floor = h - 50.8
    outer = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    inner = s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall), h - floor, both=True)
    inner = s3d.at(inner, z=floor / 2)
    return s3d.cut(outer, inner)
