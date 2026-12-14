import math

import sand3d as s3d


def u_channel_rail_alone():
    b0 = u_channel_rail_body()
    return s3d.assembly("u_channel_rail_alone", b0)


def u_channel_rail_body():
    return s3d.group(
        "u_channel_rail_body",
        s3d.transform(u_channel_rail("u_channel_rail"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def u_channel_rail(name, length=228.6, width=50.8, height=50.8, wall=6.35, hole_d=12.7):
    base = s3d.at(
        s3d.extrude(name + "_web", s3d.rect(length, width - 2 * wall), wall, both=True),
        z=-height / 2 + wall / 2,
    )
    flange = s3d.at(
        s3d.extrude(name + "_flange", s3d.rect(length, wall), height, both=True),
        y=width / 2 - wall / 2,
    )
    other = s3d.transform(s3d.copy(flange), mirror="y")
    rail = s3d.join(base, flange, other)
    frames = s3d.grid(3, 2, length * 2 / 6, width - wall).turn(rx=90).move(z=height * 3 / 16)
    s3d.hole(rail, hole_d, depth=wall, on=frames)
    return rail
