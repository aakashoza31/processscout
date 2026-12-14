import math

import sand3d as s3d


def support_roller_alone():
    b0 = support_roller_body()
    return s3d.assembly("support_roller_alone", b0)


def support_roller_body():
    return s3d.group(
        "support_roller_body",
        s3d.transform(support_roller("support_roller"), x=0, y=0, z=23.56, rx=0, ry=0, rz=0),
    )


def support_roller(name, width=10, diameter=40, bore_d=18, pitch=7.5):
    rim_width = pitch / 3
    band = width - 2 * rim_width
    core_d = diameter - 2 * rim_width
    roller = s3d.at(s3d.extrude(name, s3d.circle(core_d), band, both=True), ry=90)
    rim = s3d.at(s3d.extrude("rim", s3d.circle(diameter), rim_width, both=True), ry=90)
    left = s3d.at(s3d.copy(rim), x=-pitch / 2)
    right = s3d.at(rim, x=pitch / 2)
    s3d.join(roller, left, right)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), width, both=True), ry=90)
    s3d.cut(roller, bore)
    return roller
