import math

import sand3d as s3d


def guide_shaft_alone():
    b0 = guide_shaft_body()
    return s3d.assembly("guide_shaft_alone", b0)


def guide_shaft_body():
    return s3d.group(
        "guide_shaft_body",
        s3d.transform(guide_shaft("guide_shaft"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def guide_shaft(name, shaft_d=25.4, shaft_l=101.6):
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), rx=90, x=-shaft_d / 4, y=1.27
    )
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(shaft_d * 1.5, 5.08), 5.08, both=True), y=-50.8, z=2.54
    )
    s3d.join(shaft, tab)
    return shaft
