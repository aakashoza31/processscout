import math

import sand3d as s3d


def rocker_link_alone():
    b0 = rocker_link_body()
    return s3d.assembly("rocker_link_alone", b0)


def rocker_link_body():
    return s3d.group(
        "rocker_link_body",
        s3d.transform(rocker_link("rocker_link"), x=0, y=0, z=3000, rx=0, ry=0, rz=0),
    )


def rocker_link(name, length=46000, thickness=6000, depth=1000, bore=2000):
    link = s3d.extrude(name, s3d.rect(length, thickness, r=thickness / 2), depth, both=True)
    link = s3d.at(link, rx=90)
    face = link.face("+Y")
    s3d.hole(link, bore, on=s3d.grid(2, 1, length - thickness, on=face))
    return link
