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
    shaft_d=6.2,
    back_d=6.18,
    bore_d=3,
    spoke_width=2.4,
    web=1,
):
    rim = s3d.tube(name, diameter, rim_bore, rim_depth)
    rim = s3d.at(rim, z=-width / 2)
    hub_depth = rim_depth / 2
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_depth), z=-width / 2 + hub_depth)
    shaft = s3d.at(s3d.cylinder("axle", shaft_d, width - rim_depth), z=-width / 2 + rim_depth)
    back = s3d.at(s3d.cylinder("back", back_d, hub_depth), z=-width / 2)
    wheel = s3d.join(rim, hub, shaft, back)
    wheel = add_spokes(wheel, rim_bore, hub_d, spoke_width, web, -width / 2 + hub_depth)
    wheel = s3d.hole(wheel, bore_d, depth=width - hub_depth, on=s3d.Frame((0, 0, width / 2)))
    return s3d.transform(wheel, rx=-90)


def add_spokes(wheel, rim_bore, hub_d, spoke_width, web, height):
    length = (rim_bore - hub_d) / 2 + web
    radius = (rim_bore + hub_d) / 4
    diagonal = s3d.box("diagonal", length, spoke_width, web)
    diagonal = s3d.at(diagonal, on=s3d.ring(4, radius, start=45), z=height)
    vertical = s3d.box("vertical", length, spoke_width, web)
    vertical = s3d.at(vertical, on=s3d.ring(2, radius, start=90), z=height)
    return s3d.join(wheel, diagonal, vertical)
