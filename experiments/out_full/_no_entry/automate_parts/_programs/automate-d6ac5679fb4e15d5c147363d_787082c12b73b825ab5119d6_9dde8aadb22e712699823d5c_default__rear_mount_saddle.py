import math

import sand3d as s3d


def rear_mount_saddle_alone():
    b0 = rear_mount_saddle_body()
    return s3d.assembly("rear_mount_saddle_alone", b0)


def rear_mount_saddle_body():
    return s3d.group(
        "rear_mount_saddle_body",
        s3d.transform(rear_mount_saddle("rear_mount_saddle"), x=0, y=0, z=6.71, rx=0, ry=0, rz=0),
    )


def rear_mount_saddle(
    name,
    width=7.41,
    length=13.97,
    height=13.41,
    bore_d=5.08,
    saddle_d=10.16,
    saddle_x=-7.54,
    saddle_z=2.56,
    heel_r=1,
    top_land=2.65,
    lip_z=5.69,
    lip_tip=0.54,
    lip_root=-1.95,
    tooth_x=1.92,
    tooth_z=3.3,
    valley_x=0.77,
    valley_z=1.7,
    bore_z=-1.63,
):
    left = -width / 2
    right = width / 2
    bottom = -height / 2
    top = height / 2
    radius = saddle_d / 2
    outline = s3d.poly(
        [
            (left, top),
            (left + top_land, top),
            (lip_tip, lip_z),
            (lip_root, lip_z),
            (tooth_x, tooth_z),
            (valley_x, valley_z),
            (right, bore_z),
            (right, bottom + heel_r),
            s3d.arc(center=(right - heel_r, bottom + heel_r), r=heel_r, start=0, end=-90),
            (saddle_x + radius, bottom),
            (saddle_x + radius, saddle_z),
            s3d.arc(center=(saddle_x, saddle_z), r=radius, start=0, end=20),
            (left, top),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, length, both=True), rx=90)
    return cross_bore(body, bore_d, bore_z, right)


def cross_bore(body, diameter, height, right):
    return s3d.hole(body, diameter, on=s3d.Frame((right, 0, height), normal=(1, 0, 0)))
