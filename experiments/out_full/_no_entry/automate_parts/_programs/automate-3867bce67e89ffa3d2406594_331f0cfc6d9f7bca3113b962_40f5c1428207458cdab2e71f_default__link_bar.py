import math

import sand3d as s3d


def link_bar_alone():
    b0 = link_bar_body()
    return s3d.assembly("link_bar_alone", b0)


def link_bar_body():
    return s3d.group(
        "link_bar_body",
        s3d.transform(link_bar("link_bar"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def link_bar(name, w=25.4, length=609.6, h=50.8, wall=3.05):
    outer = s3d.at(s3d.extrude("outer", s3d.rect(w, h, r=wall), length, both=True), rx=90)
    inner = s3d.at(
        s3d.extrude(
            "inner", s3d.rect(w - 2 * wall, h - 2 * wall, r=wall / 2), length + 2, both=True
        ),
        rx=90,
    )
    return s3d.cut(outer, inner)
