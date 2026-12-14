import math

import sand3d as s3d


def left_front_wheel_alone():
    b0 = left_front_wheel_body()
    return s3d.assembly("left_front_wheel_alone", b0)


def left_front_wheel_body():
    return s3d.group(
        "left_front_wheel_body",
        s3d.transform(left_front_wheel("left_front_wheel"), x=0, y=0, z=18.21, rx=0, ry=0, rz=0),
    )


def left_front_wheel(
    name,
    outer_d=36.4,
    width=12.5,
    opening_d=25,
    rim_depth=5,
    hub_d=10,
    axle_d=6.2,
    nose_d=6.18,
    bore_d=3,
    spoke_width=2.4,
    spoke_depth=1,
):
    front = width / 2
    rim_back = front - rim_depth
    hub_depth = rim_depth / 2
    spoke_y = rim_back + hub_depth - spoke_depth / 2
    rim = s3d.extrude(name, s3d.circle(outer_d), rim_depth, both=True)
    rim = s3d.hole(rim, opening_d)
    rim = s3d.at(rim, rx=90, y=front - rim_depth / 2)
    hub = s3d.at(
        s3d.extrude("hub", s3d.circle(hub_d), hub_depth, both=True),
        rx=90,
        y=rim_back + hub_depth / 2,
    )
    nose = s3d.at(
        s3d.extrude("nose", s3d.circle(nose_d), hub_depth, both=True),
        rx=90,
        y=front - hub_depth / 2,
    )
    shaft_length = width - rim_depth
    axle = s3d.at(
        s3d.extrude("axle", s3d.circle(axle_d), shaft_length, both=True),
        rx=90,
        y=-front + shaft_length / 2,
    )
    wheel = s3d.join(rim, hub, nose, axle)
    wheel = add_spokes(wheel, opening_d, hub_d, spoke_width, spoke_depth, spoke_y)
    return s3d.hole(
        wheel, bore_d, depth=width - hub_depth, on=s3d.Frame((0, -front, 0), normal=(0, -1, 0))
    )


def add_spokes(wheel, opening_d, hub_d, width, depth, y):
    length = (opening_d - hub_d) / 2 + width / 2
    radius = (opening_d + hub_d) / 4
    spoke = s3d.extrude("spoke", s3d.rect(length, width), depth, both=True)
    plane = s3d.Frame((0, y, 0), normal=(0, 1, 0))
    diagonal = s3d.at(s3d.copy(spoke), on=s3d.ring(4, radius, start=45, on=plane))
    vertical = s3d.at(spoke, on=s3d.ring(2, radius, start=90, on=plane))
    return s3d.join(wheel, diagonal, vertical)
