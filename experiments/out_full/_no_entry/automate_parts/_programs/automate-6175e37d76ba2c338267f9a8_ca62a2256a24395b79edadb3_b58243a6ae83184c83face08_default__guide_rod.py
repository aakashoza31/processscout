import math

import sand3d as s3d


def guide_rod_alone():
    b0 = guide_rod_body()
    return s3d.assembly("guide_rod_alone", b0)


def guide_rod_body():
    return s3d.group(
        "guide_rod_body",
        s3d.transform(guide_rod("guide_rod"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def guide_rod(name, length=75, main_d=6, tip_d=5, tip_length=6):
    main_length = length - tip_length
    main = s3d.at(
        s3d.extrude(name, s3d.circle(main_d), main_length, both=True), rx=90, y=tip_length / 2
    )
    tip = s3d.at(
        s3d.extrude(name, s3d.circle(tip_d), tip_length, both=True),
        rx=90,
        y=-length / 2 + tip_length / 2,
    )
    return s3d.join(main, tip)
