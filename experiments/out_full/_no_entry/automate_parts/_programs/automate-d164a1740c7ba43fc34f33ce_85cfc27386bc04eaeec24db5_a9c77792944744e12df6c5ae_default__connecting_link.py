import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=3000, rx=0, ry=0, rz=0),
    )


def connecting_link(name, length=56000, thickness=1000, height=6000, hole_d=2000):
    end_offset = 25000
    body = s3d.extrude(name, s3d.slot(length, height), thickness, both=True)
    s3d.hole(body, hole_d, on=s3d.grid(2, 1, 2 * end_offset))
    return s3d.at(body, rx=90)
