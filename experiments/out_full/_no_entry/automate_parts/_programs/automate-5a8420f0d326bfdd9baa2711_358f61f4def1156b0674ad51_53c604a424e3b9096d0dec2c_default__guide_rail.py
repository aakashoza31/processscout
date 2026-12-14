import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def guide_rail(name, w=12.7, length=165.1, h=19.05, bore_d=6.35):
    rail = s3d.extrude(name, s3d.rect(w, length), h)
    rail = s3d.at(rail, z=-h / 2)
    rail = s3d.hole(rail, bore_d, on=[(0, -76.2, 0), (0, 76.2, 0)])
    return rail
