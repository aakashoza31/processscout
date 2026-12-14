import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=381, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name,
    width=1219.2,
    height=762,
    thickness=25.4,
    boss_length=152.4,
    boss_root=149.23,
    boss_tip=76.2,
    boss_x=304.8,
):
    plate = s3d.at(s3d.extrude("plate", s3d.rect(width, height), thickness), rx=90, y=88.9)
    boss = s3d.at(s3d.cone("boss", boss_root, boss_length, d2=boss_tip), rx=90, x=boss_x, y=63.5)
    s3d.join(plate, boss)
    return plate
