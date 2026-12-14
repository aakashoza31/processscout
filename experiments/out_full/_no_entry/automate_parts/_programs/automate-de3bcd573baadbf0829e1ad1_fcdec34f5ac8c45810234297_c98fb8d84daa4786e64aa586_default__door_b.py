import math

import sand3d as s3d


def door_b_alone():
    b0 = door_b_body()
    return s3d.assembly("door_b_alone", b0)


def door_b_body():
    return s3d.group(
        "door_b_body",
        s3d.transform(door_b("door_b"), x=0, y=0, z=415.93, rx=0, ry=0, rz=0),
    )


def door_b(name, w=508, d=50.8, h=831.85):
    rail = d / 2
    side_h = h - 2 * rail
    top_z = (h - rail) / 2
    side_x = (w - rail) / 2
    frame = s3d.at(s3d.extrude(name, s3d.rect(w, d), rail, both=True), z=top_z)
    bottom = s3d.at(s3d.extrude("rail", s3d.rect(w, d), rail, both=True), z=-top_z)
    left = s3d.at(s3d.extrude("stile", s3d.rect(rail, d), side_h, both=True), x=-side_x)
    right = s3d.at(s3d.extrude("stile", s3d.rect(rail, d), side_h, both=True), x=side_x)
    s3d.join(frame, bottom, left, right)
    return frame
