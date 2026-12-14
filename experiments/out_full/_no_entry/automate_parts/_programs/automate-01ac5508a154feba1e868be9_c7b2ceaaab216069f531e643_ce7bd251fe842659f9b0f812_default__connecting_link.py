import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=66.27, rx=0, ry=0, rz=0),
    )


def connecting_link(name, width=13, span=119.997, thickness=4, hole_d=3):
    angle = 5
    c = math.cos(math.radians(angle))
    q = math.sin(math.radians(angle))
    plate = s3d.extrude(name, s3d.slot(span + width, width), thickness, both=True)
    positions = [
        (-3.18 * q - 36.36 * c, -3.18 * c + 36.36 * q),
        (-5.23 * q - 59.77 * c, -5.23 * c + 59.77 * q),
        (5.23 * q + 59.77 * c, 5.23 * c - 59.77 * q),
    ]
    s3d.hole(plate, hole_d, on=positions)
    return s3d.at(plate, rx=90, ry=-85)
