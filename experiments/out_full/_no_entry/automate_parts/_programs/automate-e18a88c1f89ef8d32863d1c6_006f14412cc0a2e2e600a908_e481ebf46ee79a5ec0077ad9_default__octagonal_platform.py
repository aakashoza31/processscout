import math

import sand3d as s3d


def octagonal_platform_alone():
    b0 = octagonal_platform_body()
    return s3d.assembly("octagonal_platform_alone", b0)


def octagonal_platform_body():
    return s3d.group(
        "octagonal_platform_body",
        s3d.transform(
            octagonal_platform("octagonal_platform"), x=0, y=0, z=469.9, rx=0, ry=0, rz=0
        ),
    )


def octagonal_platform(name, size=3657.6, leg_d=304.8, leg_length=850.9, deck_t=88.9):
    half_angle = 45 / 2
    corner_radius = size / (2 * math.cos(math.radians(half_angle)))
    deck = s3d.extrude(name, s3d.polygon(8, 2 * corner_radius), deck_t)
    deck = s3d.at(deck, rz=half_angle, z=(leg_length - deck_t) / 2)
    foot_radius = (size - leg_d) / (2 * math.cos(math.radians(half_angle)))
    return add_legs(deck, leg_d, leg_length, deck_t, foot_radius, half_angle)


def add_legs(deck, diameter, length, thickness, radius, angle):
    bottom = -(length + thickness) / 2
    leg = s3d.cylinder("leg", diameter, length)
    legs = s3d.at(leg, on=s3d.ring(8, radius, start=angle), z=bottom)
    centre = s3d.at(s3d.cylinder("centre_leg", diameter, length), z=bottom)
    return s3d.join(deck, legs, centre)
