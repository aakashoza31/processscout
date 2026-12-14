import math

import sand3d as s3d


def eccentric_cam_alone():
    b0 = eccentric_cam_body()
    return s3d.assembly("eccentric_cam_alone", b0)


def eccentric_cam_body():
    return s3d.group(
        "eccentric_cam_body",
        s3d.transform(eccentric_cam("eccentric_cam"), x=0, y=0, z=75, rx=0, ry=0, rz=0),
    )


def eccentric_cam(name, w=80, d=75, h=150):
    thickness = d / 3
    head_r = w / 2
    tip_r = w / 8
    head_z = h / 2 - head_r
    tip_z = -h / 2 + tip_r
    outline = cam_outline(head_r, tip_r, head_z, tip_z)
    plate = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return add_shafts(plate, w / 2, thickness, head_z)


def cam_outline(head_r, tip_r, head_z, tip_z):
    angle = math.degrees(math.asin((head_r - tip_r) / (head_z - tip_z)))
    return s3d.poly(
        [
            s3d.arc(center=(0, head_z), r=head_r, start=-angle, end=180 + angle),
            s3d.arc(center=(0, tip_z), r=tip_r, start=180 + angle, end=360 - angle),
        ]
    )


def add_shafts(plate, diameter, length, height):
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(diameter), length, both=True), rx=90, y=length, z=height
    )
    rear = s3d.transform(s3d.copy(shaft), mirror="y")
    return s3d.join(plate, shaft, rear)
