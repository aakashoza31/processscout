import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def connecting_link(name, length=75, width=25, thickness=2, bore_d=10):
    spacing = length - width
    web_depth = width / 2
    web_y = -width / 4
    web = s3d.at(s3d.extrude(name, s3d.rect(spacing, web_depth), thickness, both=True), y=web_y)
    boss = s3d.extrude("boss", s3d.circle(width), thickness, both=True)
    left = s3d.at(boss, x=-spacing / 2)
    right = s3d.transform(s3d.copy(left), mirror="x")
    s3d.join(web, left, right)
    s3d.hole(web, bore_d, on=s3d.grid(2, 1, spacing))
    return web
