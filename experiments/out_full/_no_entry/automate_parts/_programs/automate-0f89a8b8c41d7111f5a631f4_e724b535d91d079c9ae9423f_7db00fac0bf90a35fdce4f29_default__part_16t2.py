import math

import sand3d as s3d


def part_16t2_alone():
    b0 = part_16t2_body()
    return s3d.assembly("part_16t2_alone", b0)


def part_16t2_body():
    return s3d.group(
        "part_16t2_body",
        s3d.transform(part_16t2("part_16t2"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def part_16t2(name, d=10, length=16, neck_d=7.45, bore_d=3, pitch=12.5):
    lower_h = length * 6 / 16
    neck_h = length * 9 / 16
    flange_h = length / 16
    lower = s3d.extrude("lower", s3d.circle(d), lower_h, both=True)
    lower = s3d.at(lower, z=-length / 2 + lower_h / 2)
    neck = s3d.extrude("neck", s3d.circle(neck_d), neck_h, both=True)
    neck = s3d.at(neck, z=-length / 2 + lower_h + neck_h / 2)
    flange = s3d.extrude("flange", s3d.circle(d), flange_h, both=True)
    flange = s3d.at(flange, z=length / 2 - flange_h / 2)
    body = s3d.join(lower, neck, flange)
    s3d.hole(body, bore_d, depth=length)
    return body
