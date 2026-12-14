import math

import sand3d as s3d


def top_cover_alone():
    b0 = top_cover_body()
    return s3d.assembly("top_cover_alone", b0)


def top_cover_body():
    return s3d.group(
        "top_cover_body",
        s3d.transform(top_cover("top_cover"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def top_cover(name, w=140, d=110, h=25):
    outer = s3d.extrude(name, s3d.rect(w, d, r=12), h, both=True)
    inner = s3d.extrude("inside", s3d.rect(w - 6, d - 6, r=9), h - 3, both=True)
    inner = s3d.at(inner, z=3)
    s3d.cut(outer, inner)
    return outer
