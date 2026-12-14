import math

import sand3d as s3d


def front_link_alone():
    b0 = front_link_body()
    return s3d.assembly("front_link_alone", b0)


def front_link_body():
    return s3d.group(
        "front_link_body",
        s3d.transform(front_link("front_link"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def front_link(name, w=60.88, d=8.74, h=20, bore_d=6.13, hinge_d=8.74, pitch=15):
    web_d = d - 2 * 3.14
    web_len = w - 2 * 6.2
    web = s3d.extrude("web", s3d.rect(web_len, web_d), h, both=True)
    web = s3d.at(web, x=(-26.07 + 27.37) / 2)
    knuckles = []
    for z in (-h / 2, pitch / 3):
        ring = s3d.extrude("knuckle", s3d.circle(hinge_d), 5)
        ring = s3d.at(ring, x=-26.07, z=z)
        s3d.hole(ring, bore_d, on=(-26.07, 0), depth=5)
        knuckles.append(ring)
    shaft = s3d.extrude("shaft", s3d.circle(bore_d), h, both=True)
    shaft = s3d.at(shaft, x=27.37)
    s3d.join(web, knuckles, shaft)
    return web
