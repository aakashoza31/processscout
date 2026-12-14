import math

import sand3d as s3d


def building_brick_alone():
    b0 = building_brick_body()
    return s3d.assembly("building_brick_alone", b0)


def building_brick_body():
    return s3d.group(
        "building_brick_body",
        s3d.transform(building_brick("building_brick"), x=0, y=0, z=11.5, rx=0, ry=0, rz=0),
    )


def building_brick(
    name, w=80, d=40, h=23, stud_d=15, stud_h=3, corner_r=2, recess_depth=3.5, rim_r=1
):
    pitch = d / 2
    body_h = h - stud_h
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner_r), body_h, both=True), z=-stud_h / 2)
    add_studs(body, stud_d, stud_h, h / 2 - stud_h, pitch, rim_r)
    recesses(body, stud_d, recess_depth, h, pitch)
    return body


def add_studs(body, diameter, height, base_z, pitch, radius):
    stud = s3d.cylinder("stud", diameter, height)
    s3d.fillet(stud, radius, edges="top")
    studs = s3d.at(stud, on=s3d.grid(4, 2, pitch, pitch), z=base_z)
    s3d.join(body, studs)


def recesses(body, diameter, depth, height, pitch):
    underside = s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1))
    s3d.hole(body, diameter, depth=depth, on=s3d.grid(4, 2, pitch, pitch, on=underside))
