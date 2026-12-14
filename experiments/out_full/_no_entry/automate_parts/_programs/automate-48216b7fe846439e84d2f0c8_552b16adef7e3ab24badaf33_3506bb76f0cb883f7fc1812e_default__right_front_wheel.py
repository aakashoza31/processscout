import math

import sand3d as s3d


def right_front_wheel_alone():
    b0 = right_front_wheel_body()
    return s3d.assembly("right_front_wheel_alone", b0)


def right_front_wheel_body():
    return s3d.group(
        "right_front_wheel_body",
        s3d.transform(right_front_wheel("right_front_wheel"), x=0, y=0, z=18.21, rx=0, ry=0, rz=0),
    )


def right_front_wheel(
    name,
    diameter=36.4,
    width=12.5,
    rim_bore=25,
    rim_depth=5,
    hub_d=10,
    axle_d=6.2,
    rear_d=6.18,
    bore_d=3,
    spoke_width=2.4,
    spoke_depth=1,
):
    rim_offset = (width - rim_depth) / 2
    rim = s3d.at(s3d.extrude(name, s3d.circle(diameter), rim_depth, both=True), z=rim_offset)
    rim = s3d.hole(rim, rim_bore)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), rim_depth / 2, both=True), z=rim_depth / 2)
    axle_length = width - rim_depth
    axle = s3d.at(s3d.extrude("axle", s3d.circle(axle_d), axle_length, both=True), z=-rim_depth / 2)
    rear = s3d.at(
        s3d.extrude("rear", s3d.circle(rear_d), rim_depth / 2, both=True),
        z=rim_offset + rim_depth / 4,
    )
    wheel = s3d.join(rim, hub, axle, rear)
    wheel = add_spokes(
        wheel, rim_bore, hub_d, spoke_width, spoke_depth, rim_offset - spoke_depth / 2
    )
    wheel = s3d.hole(
        wheel,
        bore_d,
        depth=width - rim_depth / 2,
        on=s3d.Frame((0, 0, -width / 2), normal=(0, 0, -1)),
    )
    return s3d.at(wheel, rx=90, y=-rim_offset, z=0)


def add_spokes(wheel, rim_bore, hub_d, width, depth, z):
    length = (rim_bore - hub_d) / 2 + width / 2
    radius = (rim_bore + hub_d) / 4
    diagonal = s3d.at(s3d.extrude("diagonal", s3d.rect(length, width), depth, both=True), z=z)
    diagonals = s3d.at(diagonal, on=s3d.ring(4, radius, start=45))
    vertical = s3d.at(s3d.extrude("vertical", s3d.rect(length, width), depth, both=True), z=z)
    verticals = s3d.at(vertical, on=s3d.ring(2, radius, start=90))
    return s3d.join(wheel, diagonals, verticals)
