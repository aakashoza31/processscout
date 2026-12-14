import math

import sand3d as s3d


def roller_bushing_alone():
    b0 = roller_bushing_body()
    return s3d.assembly("roller_bushing_alone", b0)


def roller_bushing_body():
    return s3d.group(
        "roller_bushing_body",
        s3d.transform(roller_bushing("roller_bushing"), x=0, y=0, z=7.61, rx=0, ry=0, rz=0),
    )


def roller_bushing(name, length=12, outside_d=18, bore_d=8, relief_d=22, relief_offset=17.5):
    body = s3d.at(s3d.extrude(name, s3d.circle(outside_d), length, both=True), rx=90)
    s3d.hole(body, bore_d, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0)))
    s3d.hole(body, relief_d, on=s3d.Frame((0, 0, -relief_offset), normal=(0, 1, 0)))
    s3d.hole(body, relief_d, on=s3d.Frame((0, 0, relief_offset), normal=(0, 1, 0)))
    return body
