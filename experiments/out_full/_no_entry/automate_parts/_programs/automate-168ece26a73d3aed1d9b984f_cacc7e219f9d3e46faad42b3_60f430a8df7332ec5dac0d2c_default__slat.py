import math

import sand3d as s3d


def slat_alone():
    b0 = slat_body()
    return s3d.assembly("slat_alone", b0)


def slat_body():
    return s3d.group(
        "slat_body",
        s3d.transform(slat("slat"), x=0, y=0, z=16.92, rx=0, ry=0, rz=0),
    )


def slat(name, length=812.8, width=38.1, height=31.75, corner=1.5875, bore_d=12.7):
    rail_width = width * 2 / 3
    rail_height = height - bore_d
    rail = s3d.extrude(
        name, s3d.rect(rail_height, rail_width, r=corner), length - bore_d, both=True
    )
    rail = s3d.at(rail, ry=90, x=bore_d / 2, y=-width / 6, z=bore_d / 2)
    rail = add_eye(rail, length, width, height, bore_d)
    return rail


def add_eye(rail, length, width, height, bore_d):
    eye_x = -length / 2 + height / 2
    eye = s3d.extrude("eye", s3d.rect(height, height, r=bore_d), width, both=True)
    eye = s3d.at(eye, rx=90, x=eye_x)
    rail = s3d.join(rail, eye)
    rail = s3d.hole(rail, bore_d, on=s3d.Frame((eye_x, -width / 2, 0), normal=(0, -1, 0)))
    return rail
