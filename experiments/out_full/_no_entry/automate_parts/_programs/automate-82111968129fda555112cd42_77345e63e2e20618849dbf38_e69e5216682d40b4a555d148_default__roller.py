import math

import sand3d as s3d


def roller_alone():
    b0 = roller_body()
    return s3d.assembly("roller_alone", b0)


def roller_body():
    return s3d.group(
        "roller_body",
        s3d.transform(roller("roller"), x=0, y=0, z=11, rx=0, ry=0, rz=0),
    )


def roller(name, length=50, diameter=22, bore_d=9, relief_length=10, relief_depth=2):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Y"))
    relief = s3d.at(
        s3d.box("relief", diameter * 0.75, relief_length, relief_depth),
        y=-12,
        z=diameter / 2 - relief_depth / 2,
    )
    s3d.cut(body, relief)
    return body
