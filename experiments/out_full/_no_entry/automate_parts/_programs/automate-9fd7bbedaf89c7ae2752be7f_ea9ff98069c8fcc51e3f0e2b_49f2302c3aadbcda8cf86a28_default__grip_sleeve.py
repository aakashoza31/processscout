import math

import sand3d as s3d


def grip_sleeve_alone():
    b0 = grip_sleeve_body()
    return s3d.assembly("grip_sleeve_alone", b0)


def grip_sleeve_body():
    return s3d.group(
        "grip_sleeve_body",
        s3d.transform(grip_sleeve("grip_sleeve"), x=0, y=0, z=30.94, rx=0, ry=0, rz=0),
    )


def grip_sleeve(
    name,
    length=76.2,
    diameter=53.98,
    bore_d=50.8,
    rib_d=3.17,
    collar_d=57.15,
    collar_length=73.03,
    rib_count=20,
):
    sleeve = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    sleeve = add_grip_lands(sleeve, diameter, rib_d, collar_length, rib_count)
    collar = s3d.at(s3d.cylinder("end_ring", collar_d, rib_d), z=length / 2 - rib_d)
    collar = s3d.fillet(collar, rib_d / 2 * 0.99, edges="top")
    other = s3d.transform(s3d.copy(collar), mirror="z")
    sleeve = s3d.join(sleeve, collar, other)
    sleeve = s3d.hole(sleeve, bore_d)
    return s3d.at(sleeve, ry=90)


def add_grip_lands(ob, diameter, rib_d, length, count):
    land = s3d.extrude("land", s3d.rect(rib_d * 2, rib_d, r=rib_d / 2 * 0.99), length, both=True)
    land = s3d.at(land, y=diameter / 2)
    lands = s3d.at(land, on=s3d.ring(count, 0, start=180 / count))
    return s3d.join(ob, lands)
