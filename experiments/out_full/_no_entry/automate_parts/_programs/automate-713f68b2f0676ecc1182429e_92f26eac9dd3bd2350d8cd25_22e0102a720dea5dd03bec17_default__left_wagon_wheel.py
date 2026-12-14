import math

import sand3d as s3d


def left_wagon_wheel_alone():
    b0 = left_wagon_wheel_body()
    return s3d.assembly("left_wagon_wheel_alone", b0)


def left_wagon_wheel_body():
    return s3d.group(
        "left_wagon_wheel_body",
        s3d.transform(left_wagon_wheel("left_wagon_wheel"), x=0, y=0, z=18.21, rx=0, ry=0, rz=0),
    )


def left_wagon_wheel(
    name,
    diameter=36.4,
    width=12.5,
    rim_bore=25,
    rim_depth=5,
    hub_d=10,
    axle_d=6.2,
    cap_d=6.18,
    bore_d=3,
    spoke_width=2.4,
    spoke_depth=1,
):
    front = width / 2
    rim_start = front - rim_depth
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), rim_depth), z=rim_start)
    s3d.hole(wheel, rim_bore)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), rim_depth / 2), z=rim_start)
    axle = s3d.at(s3d.extrude("axle", s3d.circle(axle_d), width - rim_depth), z=-front)
    cap = s3d.at(s3d.extrude("cap", s3d.circle(cap_d), rim_depth / 2), z=front - rim_depth / 2)
    spokes = wheel_spokes(rim_bore, hub_d, spoke_width, spoke_depth, front - rim_depth / 2)
    s3d.join(wheel, hub, axle, cap, spokes)
    blind_axle_bore(wheel, bore_d, front, width - rim_depth / 2)
    return s3d.transform(wheel, rx=-90)


def wheel_spokes(rim_bore, hub_d, width, depth, face_z):
    length = (rim_bore - hub_d) / 2 + width / 2
    radius = (rim_bore + hub_d) / 4
    tool = s3d.extrude("spoke", s3d.rect(length, width), depth)
    vertical = s3d.at(s3d.copy(tool), on=s3d.ring(2, radius, start=90), z=face_z - depth)
    diagonal = s3d.at(tool, on=s3d.ring(4, radius, start=45), z=face_z - depth)
    return vertical + diagonal


def blind_axle_bore(wheel, diameter, front, depth):
    return s3d.hole(wheel, diameter, on=s3d.Frame((0, 0, -front), normal=(0, 0, -1)), depth=depth)
