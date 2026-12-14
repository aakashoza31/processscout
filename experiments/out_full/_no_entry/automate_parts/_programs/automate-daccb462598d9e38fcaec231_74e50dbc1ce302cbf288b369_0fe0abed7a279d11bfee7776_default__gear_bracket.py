import math

import sand3d as s3d


def gear_bracket_alone():
    b0 = gear_bracket_body()
    return s3d.assembly("gear_bracket_alone", b0)


def gear_bracket_body():
    return s3d.group(
        "gear_bracket_body",
        s3d.transform(gear_bracket("gear_bracket"), x=0, y=0, z=20.14, rx=0, ry=0, rz=0),
    )


def gear_bracket(
    name,
    w=26.9,
    d=7,
    h=40,
    wall=1.75,
    channel_w=19.9,
    cradle_d=23.89,
    axle_d=4.7,
    tongue_w=12,
    relief_d=3.2,
    axle_z=9.5,
    relief_x=6.65,
    relief_z=-6.08,
    relief_angle=10,
):
    ob = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    ob = open_channel(ob, w, d, h, wall, channel_w)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_w, d - wall), h / 2), y=wall / 2, z=-h / 2
    )
    s3d.pocket(
        tongue, s3d.circle(cradle_d), depth=d - wall, on=s3d.Frame((0, d / 2, axle_z), (0, 1, 0))
    )
    ob = s3d.join(ob, tongue)
    s3d.hole(ob, axle_d, on=s3d.Frame((0, -d / 2, axle_z), (0, 1, 0)))
    ob = reliefs(ob, relief_d, h, relief_x, relief_z, relief_angle)
    return ob


def open_channel(ob, width, depth, height, wall, mouth_w):
    channel = s3d.extrude("channel", s3d.rect(width - 2 * wall, depth - 2 * wall, r=1.5), height)
    channel = s3d.at(channel, z=-height / 4)
    mouth = s3d.at(
        s3d.extrude("mouth", s3d.rect(mouth_w, depth / 2), height), y=depth / 4, z=-height / 4
    )
    return s3d.cut(ob, channel, mouth)


def reliefs(ob, diameter, height, x, z, angle):
    slope = math.tan(math.radians(angle))
    bottom_x = x + (-height / 2 - z) * slope
    right = s3d.Frame((bottom_x, 0.25, -height / 2), (slope, 0, 1))
    left = s3d.Frame((-bottom_x, 0.25, -height / 2), (-slope, 0, 1))
    s3d.hole(ob, diameter, on=right)
    s3d.hole(ob, diameter, on=left)
    return ob
