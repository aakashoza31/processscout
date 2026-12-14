import math

import sand3d as s3d


def pivot_support_rail_alone():
    b0 = pivot_support_rail_body()
    return s3d.assembly("pivot_support_rail_alone", b0)


def pivot_support_rail_body():
    return s3d.group(
        "pivot_support_rail_body",
        s3d.transform(pivot_support_rail("pivot_support_rail"), x=0, y=0, z=19, rx=0, ry=0, rz=0),
    )


def pivot_support_rail(name, length=1300, width=38, height=38, bore_d=10):
    rail = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    return bore(rail, length, width, bore_d)


def bore(rail, length, width, bore_d):
    return s3d.hole(
        rail, bore_d, depth=width, on=s3d.local(rail, x=-length / 2 + 38, y=width / 2, rx=90)
    )
