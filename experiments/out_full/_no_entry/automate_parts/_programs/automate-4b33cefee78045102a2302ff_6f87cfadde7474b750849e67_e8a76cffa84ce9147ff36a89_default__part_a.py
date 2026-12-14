import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def part_a(name, w=381, d=279.4, h=50.8):
    t = h / 2
    lip_d = d / 11
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.at(plate, z=-t / 2)
    lip = s3d.at(s3d.extrude("lip", s3d.rect(w, lip_d), t), y=-d / 2 + lip_d / 2)
    s3d.join(plate, lip)
    return plate
