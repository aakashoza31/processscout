import math

import sand3d as s3d


def cover_alone():
    b0 = cover_body()
    return s3d.assembly("cover_alone", b0)


def cover_body():
    return s3d.group(
        "cover_body",
        s3d.transform(cover("cover"), x=0, y=0, z=4.25, rx=0, ry=0, rz=0),
    )


def cover(name, w=49.5, d=35, t=8.5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.fillet(plate, t / 4.86, edges="top bottom")
    return plate
