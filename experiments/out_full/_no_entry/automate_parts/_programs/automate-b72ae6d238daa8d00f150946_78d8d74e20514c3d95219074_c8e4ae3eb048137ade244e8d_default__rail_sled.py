import math

import sand3d as s3d


def rail_sled_alone():
    b0 = rail_sled_body()
    return s3d.assembly("rail_sled_alone", b0)


def rail_sled_body():
    return s3d.group(
        "rail_sled_body",
        s3d.transform(rail_sled("rail_sled"), x=0, y=0, z=13.8, rx=0, ry=0, rz=0),
    )


def rail_sled(name, w=28.92, length=39, h=27.6):
    bore_d = 12
    bore_z = -3.2
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    s3d.hole(body, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(0, 1, 0), up=(0, 0, 1)))
    s3d.cut(body, rail_relief(w, length, h, bore_d, bore_z))
    return body


def rail_relief(w, length, h, bore_d, bore_z):
    half_open = bore_d * 1.9
    apex_z = bore_z - bore_d * 0.25
    profile = s3d.poly([(-half_open / 2, -h / 2), (half_open / 2, -h / 2), (0, apex_z)])
    return s3d.at(s3d.extrude("relief", profile, length, both=True), rx=90)
