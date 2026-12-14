import math

import sand3d as s3d


def hub_plate_alone():
    b0 = hub_plate_body()
    return s3d.assembly("hub_plate_alone", b0)


def hub_plate_body():
    return s3d.group(
        "hub_plate_body",
        s3d.transform(hub_plate("hub_plate"), x=0, y=0, z=40, rx=0, ry=0, rz=0),
    )


def hub_plate(name, diameter=80, thickness=30.56, bore_d=72, small_d=4, large_d=10):
    body = s3d.at(s3d.extrude("hub", s3d.circle(diameter), thickness, both=True), rx=90)
    front = s3d.Frame((0, -thickness / 2, 0), normal=(0, -1, 0))
    s3d.hole(body, bore_d, depth=22, on=front)
    small_face = s3d.Frame((0, thickness / 2, 0), normal=(0, 1, 0))
    s3d.hole(body, small_d, depth=6, on=s3d.ring(4, 25, on=small_face))
    shallow_face = s3d.Frame((0, thickness / 2 - 4, 0), normal=(0, 1, 0))
    s3d.hole(body, large_d, depth=2, on=s3d.ring(4, 25, angle=300, on=shallow_face))
    return body
