import math

import sand3d as s3d


def connecting_rod_alone():
    b0 = connecting_rod_body()
    return s3d.assembly("connecting_rod_alone", b0)


def connecting_rod_body():
    return s3d.group(
        "connecting_rod_body",
        s3d.transform(connecting_rod("connecting_rod"), x=0, y=0, z=12.78, rx=0, ry=0, rz=0),
    )


def connecting_rod(name, length=25.55, width=3.91, thickness=1.6):
    big_d = width
    small_d = 2.52
    bore_d = 2.06
    big_z = -10.82
    small_z = length / 2 - small_d / 2
    web_width = 1.22
    big_eye = s3d.at(
        s3d.extrude("big_eye", s3d.circle(big_d), thickness, both=True), rx=90, z=big_z
    )
    small_eye = s3d.at(
        s3d.extrude("small_eye", s3d.circle(small_d), thickness, both=True), rx=90, z=small_z
    )
    web = s3d.at(
        s3d.extrude("web", s3d.rect(web_width, thickness), small_z - big_z, both=True),
        z=(small_z + big_z) / 2,
    )
    rod = s3d.join(big_eye, small_eye, web)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), thickness + 1, both=True), rx=90, z=big_z)
    s3d.cut(rod, bore)
    return rod
