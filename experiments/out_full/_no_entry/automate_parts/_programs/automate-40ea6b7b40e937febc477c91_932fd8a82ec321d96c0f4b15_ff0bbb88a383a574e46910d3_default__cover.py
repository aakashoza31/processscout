import math

import sand3d as s3d


def cover_alone():
    b0 = cover_body()
    return s3d.assembly("cover_alone", b0)


def cover_body():
    return s3d.group(
        "cover_body",
        s3d.transform(cover("cover"), x=0, y=0, z=0.5, rx=0, ry=0, rz=0),
    )


def cover(name, w=63, d=53, t=1):
    plate = s3d.extrude(name, s3d.rect(w, d, r=2), t, both=True)
    s3d.hole(plate, 3, on=[(28, 23), (28, -23), (-28, 0)], csk=(5, 90))
    s3d.hole(plate, 1.4, on=[(-21, 9), (-21, -9)])
    s3d.hole(plate, 3.5, on=(18, -17))
    slot = s3d.at(s3d.extrude("slot", s3d.rect(8, 14), t + 1, both=True), x=-22, y=9)
    key_stem = s3d.at(s3d.extrude("key_stem", s3d.rect(2, 7), t + 1, both=True), x=0, y=17)
    key_bowl = s3d.at(s3d.cylinder("key_bowl", 3.5, t + 1), x=0, y=11, z=-(t + 1) / 2)
    s3d.cut(plate, slot, key_stem, key_bowl)
    return plate
