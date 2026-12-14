import math

import sand3d as s3d


def cover_alone():
    b0 = cover_body()
    return s3d.assembly("cover_alone", b0)


def cover_body():
    return s3d.group(
        "cover_body",
        s3d.transform(cover("cover"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def cover(name, length=567.69, width=212.09, height=76.2):
    t = 1.99
    roof = s3d.at(s3d.extrude("roof", s3d.rect(length, width), t, both=True), z=height / 2 - t / 2)
    skirt_h = height - t
    xwall = s3d.at(s3d.extrude("long_skirt", s3d.rect(length, t), skirt_h, both=True), z=-t / 2)
    ywall = s3d.at(
        s3d.extrude("end_skirt", s3d.rect(t, width - 2 * t), skirt_h, both=True), z=-t / 2
    )
    xwall = s3d.at(xwall, y=width / 2 - t / 2)
    other_x = s3d.transform(s3d.copy(xwall), mirror="y")
    ywall = s3d.at(ywall, x=length / 2 - t / 2)
    other_y = s3d.transform(s3d.copy(ywall), mirror="x")
    return s3d.join(roof, xwall, other_x, ywall, other_y)
