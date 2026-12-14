import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=6.25, rx=0, ry=0, rz=0),
    )


def connecting_link(name, width=12.5, length=212, height=12.5, thickness=1.5, hole_d=4.5):
    lower = s3d.extrude("lower", s3d.slot(length, width), thickness, both=True)
    lower = s3d.at(lower, z=-height / 2 + thickness / 2, rz=90)
    upright = s3d.extrude("upright", s3d.rect(thickness, length - 36), height, both=True)
    upright = s3d.at(upright, x=width / 2 - thickness / 2)
    s3d.join(lower, upright)
    frames = s3d.grid(1, 2, 0, length - 12).move(x=-0.75, z=-height / 2 + thickness)
    s3d.hole(lower, hole_d, on=frames)
    return lower
