import math

import sand3d as s3d


def inner_ring_alone():
    b0 = inner_ring_body()
    return s3d.assembly("inner_ring_alone", b0)


def inner_ring_body():
    return s3d.group(
        "inner_ring_body",
        s3d.transform(inner_ring("inner_ring"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def inner_ring(name, outside=189.6, bore=165.6, height=14, center_y=-3.9):
    web_d = bore + 4
    web_h = height - 2
    web = s3d.extrude(name, s3d.circle(web_d), web_h, both=True)
    s3d.hole(web, bore)
    web = s3d.at(web, z=-1)
    flange = s3d.extrude("flange", s3d.circle(outside), 2, both=True)
    s3d.hole(flange, web_d)
    flange = s3d.at(flange, z=height / 2 - 1)
    tab = s3d.extrude("tab", s3d.rect(43.4, 24), 2, both=True)
    tab = s3d.at(tab, y=96, z=height / 2 - 1)
    s3d.join(web, flange, tab)
    return s3d.at(web, y=center_y)
