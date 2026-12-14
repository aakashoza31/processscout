import math

import sand3d as s3d


def front_mount_saddle_alone():
    b0 = front_mount_saddle_body()
    return s3d.assembly("front_mount_saddle_alone", b0)


def front_mount_saddle_body():
    return s3d.group(
        "front_mount_saddle_body",
        s3d.transform(front_mount_saddle("front_mount_saddle"), x=0, y=0, z=6.68, rx=0, ry=0, rz=0),
    )


def front_mount_saddle(
    name,
    w=7.39,
    length=13.97,
    h=13.36,
    bore_d=5.08,
    back_x=-2.47,
    lip_x=0.62,
    shelf_z=5.73,
    curve_z=2.59,
    bore_z=-1.6,
    corner_r=1,
):
    profile = saddle_section(w, h, back_x, lip_x, shelf_z, curve_z, bore_d, corner_r)
    solid = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    return saddle_bore(solid, bore_d, bore_z)


def saddle_section(w, h, back_x, lip_x, shelf_z, curve_z, radius, corner_r):
    x, z = w / 2, h / 2
    center_x = back_x - radius
    return s3d.poly(
        [
            (-x, z),
            (lip_x, z),
            (lip_x, shelf_z),
            (-2.05, shelf_z),
            (1.92, 3.47),
            (0.77, 1.9),
            (x, -1.64),
            (x, -z + corner_r),
            s3d.arc(center=(x - corner_r, -z + corner_r), r=corner_r, start=0, end=-90),
            (back_x, -z),
            (back_x, curve_z),
            s3d.arc(center=(center_x, curve_z), r=radius, start=0, end=30),
            (-x, z),
        ]
    )


def saddle_bore(solid, diameter, z):
    return s3d.hole(solid, diameter, on=s3d.Frame(origin=(0, 0, z), normal=(1, 0, 0)))
