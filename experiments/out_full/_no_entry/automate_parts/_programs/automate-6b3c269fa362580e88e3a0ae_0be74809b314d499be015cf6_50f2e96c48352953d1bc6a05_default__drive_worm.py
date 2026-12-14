import math

import sand3d as s3d


def drive_worm_alone():
    b0 = drive_worm_body()
    return s3d.assembly("drive_worm_alone", b0)


def drive_worm_body():
    return s3d.group(
        "drive_worm_body",
        s3d.transform(drive_worm("drive_worm"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def drive_worm(name, shaft_d=6.35, length=11.13, bore_d=3.02, flat_z=1.01):
    body = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), rx=90)
    d_bore(body, bore_d, flat_z, length)
    return body


def d_bore(body, diameter, flat_height, length):
    angle = math.degrees(math.asin(flat_height / (diameter / 2)))
    profile = s3d.poly([s3d.arc(center=(0, 0), r=diameter / 2, start=180 - angle, end=360 + angle)])
    s3d.pocket(body, profile, depth=length, on=s3d.bbox(body, "+Y"))
