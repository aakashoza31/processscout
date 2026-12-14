import math

import sand3d as s3d


def guide_roller_alone():
    b0 = guide_roller_body()
    return s3d.assembly("guide_roller_alone", b0)


def guide_roller_body():
    return s3d.group(
        "guide_roller_body",
        s3d.transform(guide_roller("guide_roller"), x=0, y=0, z=33, rx=0, ry=0, rz=0),
    )


def guide_roller(name, shaft_d=23, shaft_l=63, lip_d=25, lip_h=1.5):
    shaft_r = shaft_d / 2
    lip_r = lip_d / 2
    shoulder_l = (lip_r - shaft_r) / 0.577
    body = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), z=-1.5)
    shoulder = s3d.at(s3d.cone("shoulder", shaft_d, shoulder_l, d2=lip_d), z=30)
    lip = s3d.at(s3d.cylinder("lip", lip_d, lip_h), z=31.5)
    s3d.join(body, shoulder, lip)
    return body
