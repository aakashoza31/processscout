import math

import sand3d as s3d


def tapered_tip_alone():
    b0 = tapered_tip_body()
    return s3d.assembly("tapered_tip_alone", b0)


def tapered_tip_body():
    return s3d.group(
        "tapered_tip_body",
        s3d.transform(tapered_tip("tapered_tip"), x=0, y=0, z=13, rx=0, ry=0, rz=0),
    )


def tapered_tip(name, d_bottom=14, d_top=16, h=26):
    tip = s3d.at(s3d.cone(name, d_top, h, d2=d_bottom), z=-h / 2)
    return tip
