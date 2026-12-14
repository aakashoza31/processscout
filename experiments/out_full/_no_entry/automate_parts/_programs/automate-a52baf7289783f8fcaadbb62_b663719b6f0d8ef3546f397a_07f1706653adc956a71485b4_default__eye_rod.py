import math

import sand3d as s3d


def eye_rod_alone():
    b0 = eye_rod_body()
    return s3d.assembly("eye_rod_alone", b0)


def eye_rod_body():
    return s3d.group(
        "eye_rod_body",
        s3d.transform(eye_rod("eye_rod"), x=0, y=0, z=75.33, rx=0, ry=0, rz=0),
    )


def eye_rod(
    name, diameter=38.1, length=114.3, eye_d=34.64, eye_width=15.88, bore_d=19.05, height=150.67
):
    bottom = -height / 2
    shoulder = bottom + length
    eye_z = height / 2 - eye_d / 2
    rod = s3d.at(s3d.cylinder(name, diameter, length), z=bottom)
    neck = eye_neck(diameter, eye_d, eye_width, shoulder, eye_z)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), eye_width, both=True), z=eye_z, rx=90)
    part = s3d.join(rod, neck, eye)
    return eye_bore(part, bore_d, eye_z)


def eye_neck(diameter, eye_d, width, shoulder, eye_z):
    return s3d.loft(
        "neck",
        s3d.station(shoulder, diameter, diameter),
        s3d.station((shoulder + eye_z) / 2, (diameter + eye_d) / 2, (diameter + width) / 2, n=3),
        s3d.station(eye_z, eye_d, width, n=12),
    )


def eye_bore(part, diameter, height):
    return s3d.hole(part, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))
