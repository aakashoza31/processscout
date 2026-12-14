import math

import sand3d as s3d


def right_wagon_wheel_alone():
    b0 = right_wagon_wheel_body()
    return s3d.assembly("right_wagon_wheel_alone", b0)


def right_wagon_wheel_body():
    return s3d.group(
        "right_wagon_wheel_body",
        s3d.transform(right_wagon_wheel("right_wagon_wheel"), x=0, y=0, z=18.21, rx=0, ry=0, rz=0),
    )


def right_wagon_wheel(
    name,
    outer_d=36.4,
    width=12.5,
    bore_d=3,
    rim_inner_d=25,
    axle_d=6.2,
    rim_width=5,
    hub_d=10,
    spoke_width=2.4,
    spoke_depth=1,
    spoke_radius=8.73,
):
    back = -width / 2
    rim = s3d.at(s3d.cylinder(name, outer_d, rim_width), z=back)
    s3d.hole(rim, rim_inner_d)
    hub = s3d.at(s3d.cylinder("hub", hub_d, rim_width / 2), z=back + rim_width / 2)
    axle = s3d.at(s3d.cylinder("axle", axle_d, width - rim_width), z=back + rim_width)
    rear = s3d.at(s3d.cylinder("rear boss", axle_d - 0.02, rim_width / 2), z=back)
    spoke = s3d.extrude("spoke", s3d.rect(rim_inner_d - hub_d, spoke_width), spoke_depth)
    diagonals = s3d.at(
        s3d.copy(spoke), on=s3d.ring(4, spoke_radius, start=45), z=back + rim_width / 2
    )
    verticals = s3d.at(spoke, on=s3d.ring(2, spoke_radius, start=90), z=back + rim_width / 2)
    s3d.join(rim, hub, axle, rear, diagonals, verticals)
    drill_axle(rim, bore_d, width - rim_width / 2)
    return s3d.transform(rim, rx=-90)


def drill_axle(wheel, diameter, depth):
    s3d.hole(wheel, diameter, depth=depth, on=wheel.face("+Z"))
