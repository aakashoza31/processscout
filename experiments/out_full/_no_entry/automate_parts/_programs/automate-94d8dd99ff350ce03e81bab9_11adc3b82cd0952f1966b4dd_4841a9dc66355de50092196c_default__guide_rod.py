import math

import sand3d as s3d


def guide_rod_alone():
    b0 = guide_rod_body()
    return s3d.assembly("guide_rod_alone", b0)


def guide_rod_body():
    return s3d.group(
        "guide_rod_body",
        s3d.transform(guide_rod("guide_rod"), x=0, y=0, z=49.53, rx=0, ry=0, rz=0),
    )


def guide_rod(name, width=6.35, depth=5.56, length=99.06):
    rod = s3d.extrude(name, s3d.polygon(6, width), length, both=True)
    return rod
