import math

import sand3d as s3d


def guillotine_blade_alone():
    b0 = guillotine_blade_body()
    return s3d.assembly("guillotine_blade_alone", b0)


def guillotine_blade_body():
    return s3d.group(
        "guillotine_blade_body",
        s3d.transform(guillotine_blade("guillotine_blade"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def guillotine_blade(name, width=152, depth=150, height=20):
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, depth), 2, both=True), z=9)
    flange = s3d.at(s3d.extrude("return flange", s3d.rect(width, 3), 18, both=True), y=-73.5, z=-1)
    return s3d.join(plate, flange)
