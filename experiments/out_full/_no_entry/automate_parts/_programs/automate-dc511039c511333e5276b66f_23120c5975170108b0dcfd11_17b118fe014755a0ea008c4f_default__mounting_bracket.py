import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=8.51, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, w=38, d=36, h=17.02, hole_d=3.2, notch_w=20, notch_depth=4):
    plate = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cuts = s3d.extrude("notches", s3d.rect(notch_w, notch_depth), h + 2, both=True)
    cuts = s3d.at(cuts, y=d / 2 - notch_depth / 2)
    other = s3d.transform(s3d.copy(cuts), mirror="y")
    plate = s3d.cut(plate, cuts, other)
    s3d.hole(plate, hole_d, on=s3d.ring(4, 21.21, start=45))
    return plate
