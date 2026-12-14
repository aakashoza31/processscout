import math

import sand3d as s3d


def upper_guide_rail_alone():
    b0 = upper_guide_rail_body()
    return s3d.assembly("upper_guide_rail_alone", b0)


def upper_guide_rail_body():
    return s3d.group(
        "upper_guide_rail_body",
        s3d.transform(upper_guide_rail("upper_guide_rail"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def upper_guide_rail(name, length=485, width=20, height=20, bore_d=4.2):
    rail = s3d.extrude(name, s3d.rect(width, height), length, both=True)
    rail = s3d.transform(rail, ry=90)
    bore = s3d.extrude("bore_tool", s3d.circle(bore_d), length + 2, both=True)
    bore = s3d.transform(bore, ry=90)
    s3d.cut(rail, bore)
    return rail
