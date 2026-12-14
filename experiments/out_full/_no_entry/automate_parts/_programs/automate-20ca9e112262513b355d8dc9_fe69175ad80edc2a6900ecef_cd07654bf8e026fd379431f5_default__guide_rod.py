import math

import sand3d as s3d


def guide_rod_alone():
    b0 = guide_rod_body()
    return s3d.assembly("guide_rod_alone", b0)


def guide_rod_body():
    return s3d.group(
        "guide_rod_body",
        s3d.transform(guide_rod("guide_rod"), x=0, y=0, z=10.82, rx=0, ry=0, rz=0),
    )


def guide_rod(name, length=160, diameter=20):
    rod = s3d.extrude(name, s3d.circle(diameter), length - 1, both=True)
    rod = s3d.at(rod, ry=90)
    s3d.hole(rod, 6, on=[(x, 0, 8.25) for x in (56, 75, -60, -1)], depth=3.5)
    return rod
