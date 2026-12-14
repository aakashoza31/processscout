import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def connecting_link(name, length=261.14, width=141.41, thickness=3.175, hole_d=19.05):
    half_x = length / 2
    half_y = width / 2
    end_x = 101.6
    corner = 34
    tip_extra = 14.25
    outline = s3d.poly(
        [
            (-half_x - corner - tip_extra, 0),
            (0, half_y + 3),
            (half_x + corner + tip_extra, 0),
            (0, -half_y - 3),
        ],
        fillet=corner,
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(3, 1, end_x))
    return plate
