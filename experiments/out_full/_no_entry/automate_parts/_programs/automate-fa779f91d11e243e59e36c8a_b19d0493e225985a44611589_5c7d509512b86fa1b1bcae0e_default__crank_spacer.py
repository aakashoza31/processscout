import math

import sand3d as s3d


def crank_spacer_alone():
    b0 = crank_spacer_body()
    return s3d.assembly("crank_spacer_alone", b0)


def crank_spacer_body():
    return s3d.group(
        "crank_spacer_body",
        s3d.transform(crank_spacer("crank_spacer"), x=0, y=0, z=11.5, rx=0, ry=0, rz=0),
    )


def crank_spacer(name, outer_d=23, inner_d=20, length=6, pin_d=1, pin_z=10.75):
    ring = s3d.at(s3d.tube("ring", outer_d, inner_d, length), y=length / 2, rx=90)
    s3d.hole(ring, pin_d, on=s3d.Frame((0, 0, pin_z), normal=(0, 1, 0)))
    return ring
