import math

import sand3d as s3d


def drill_head_alone():
    b0 = drill_head_body()
    return s3d.assembly("drill_head_alone", b0)


def drill_head_body():
    return s3d.group(
        "drill_head_body",
        s3d.transform(drill_head("drill_head"), x=0, y=0, z=190.5, rx=0, ry=0, rz=0),
    )


def drill_head(name, w=393.7, d=330.2, h=381):
    rear_depth = 152.4
    front_depth = 127.0
    tab_depth = 50.8
    rear = s3d.at(s3d.extrude("rear", s3d.rect(w, rear_depth), h, both=True), y=-88.9)
    front = s3d.at(s3d.extrude("front", s3d.rect(w, front_depth), 152.4, both=True), y=50.8, z=38.1)
    tab = s3d.at(s3d.extrude("tab", s3d.rect(50.8, tab_depth), 50.8, both=True), y=139.7, z=-12.7)
    return s3d.join(rear, front, tab)
