import math

import sand3d as s3d


def right_rear_wheel_alone():
    b0 = right_rear_wheel_body()
    return s3d.assembly("right_rear_wheel_alone", b0)


def right_rear_wheel_body():
    return s3d.group(
        "right_rear_wheel_body",
        s3d.transform(right_rear_wheel("right_rear_wheel"), x=0, y=0, z=19.81, rx=0, ry=0, rz=0),
    )


def right_rear_wheel(
    name,
    diameter=39.6,
    width=22.4,
    rim_depth=17,
    opening=24.2,
    bore_d=3.14,
    shaft_d=6.34,
    boss_d=12.14,
    web_depth=2.7,
    spoke_width=2.8,
    spoke_depth=4,
    spoke_angle=37,
):
    rim = s3d.extrude(name, s3d.circle(diameter), rim_depth)
    s3d.hole(rim, opening)
    s3d.at(rim, z=-width / 2)
    hub = s3d.extrude("axle", s3d.circle(shaft_d), width, both=True)
    boss = s3d.at(s3d.extrude("web hub", s3d.circle(boss_d), web_depth), z=-web_depth)
    spokes = add_spokes(opening, boss_d, spoke_width, spoke_depth, web_depth, spoke_angle)
    wheel = s3d.join(rim, hub, boss, spokes)
    s3d.hole(wheel, bore_d, depth=width / 2 + web_depth, on=s3d.Frame((0, 0, width / 2)))
    return s3d.transform(wheel, rx=-90)


def add_spokes(opening, boss_d, spoke_width, depth, web_depth, angle):
    length = (opening - boss_d) / 2 + spoke_width / 2
    radius = (opening + boss_d) / 4 - spoke_width / 4
    upright = s3d.at(
        s3d.extrude("upright spoke", s3d.rect(spoke_width, length), depth), y=radius, z=-web_depth
    )
    upright_image = s3d.transform(s3d.copy(upright), mirror="y")
    diagonal = s3d.at(
        s3d.extrude("diagonal spoke", s3d.rect(length, spoke_width), depth), x=radius, z=-web_depth
    )
    s3d.transform(diagonal, rz=angle)
    diagonal_image = s3d.transform(s3d.copy(diagonal), mirror="x")
    pair = s3d.join(diagonal, diagonal_image)
    other_pair = s3d.transform(s3d.copy(pair), mirror="y")
    return s3d.join(upright, upright_image, pair, other_pair)
