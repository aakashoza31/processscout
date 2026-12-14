import math

import sand3d as s3d


def crank_link_alone():
    b0 = crank_link_body()
    return s3d.assembly("crank_link_alone", b0)


def crank_link_body():
    return s3d.group(
        "crank_link_body",
        s3d.transform(crank_link("crank_link"), x=0, y=0, z=57.36, rx=0, ry=0, rz=0),
    )


def crank_link(name, thickness=5, width=15, length=114.72, offset=10.08):
    center_distance = length - width
    angle = math.degrees(math.atan(offset / center_distance))
    link = s3d.extrude(name, s3d.slot(length, width), thickness, both=True)
    link = s3d.at(link, ry=90)
    link = s3d.transform(link, rx=-angle)
    return link
