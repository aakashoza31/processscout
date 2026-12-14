import math

import sand3d as s3d


def slider_plate_alone():
    b0 = slider_plate_body()
    return s3d.assembly("slider_plate_alone", b0)


def slider_plate_body():
    return s3d.group(
        "slider_plate_body",
        s3d.transform(slider_plate("slider_plate"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def slider_plate(
    name,
    w=24,
    d=6.5,
    h=16,
    corner_r=3,
    boss_d=8,
    bore_d=4.9,
    side_d=2.9,
    relief_d=20.2,
    relief_h=8.8,
    screw_d=2.1,
    relief_depth=2,
):
    thickness = d - relief_depth
    front = d / 2 - relief_depth
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(w, h, r=corner_r), thickness, both=True),
        rx=90,
        y=-relief_depth / 2,
    )
    plate = rear_relief(plate, relief_d, relief_h, relief_depth, d)
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(boss_d), relief_depth, both=True),
        rx=90,
        y=d / 2 - relief_depth / 2,
    )
    plate = s3d.join(plate, boss)
    plate = s3d.hole(plate, bore_d, on=s3d.Frame((0, d / 2, 0), normal=(0, 1, 0)), depth=thickness)
    plate = side_bores(plate, side_d, w / 2, front, thickness - relief_depth)
    return plate


def rear_relief(plate, diameter, height, depth, total_depth):
    tool = s3d.extrude("relief", s3d.circle(diameter), depth, both=True)
    clip = s3d.extrude("clip", s3d.rect(diameter, height), depth, both=True)
    tool = s3d.intersect(tool, clip)
    tool = s3d.at(tool, rx=90, y=-total_depth / 2 + depth / 2)
    plate = s3d.cut(plate, tool)
    pitch = (diameter**2 - height**2) ** 0.5
    return s3d.hole(
        plate,
        2.1,
        depth=depth,
        on=s3d.grid(2, 2, pitch, height, on=s3d.Frame((0, -total_depth / 2, 0), normal=(0, -1, 0))),
    )


def side_bores(plate, diameter, pitch, front, depth):
    return s3d.hole(
        plate,
        diameter,
        depth=depth,
        on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, front, 0), normal=(0, 1, 0))),
    )
