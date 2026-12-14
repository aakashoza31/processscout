import math

import sand3d as s3d


def outer_rail_alone():
    b0 = outer_rail_body()
    return s3d.assembly("outer_rail_alone", b0)


def outer_rail_body():
    return s3d.group(
        "outer_rail_body",
        s3d.transform(outer_rail("outer_rail"), x=0, y=0, z=177.8, rx=0, ry=0, rz=0),
    )


def outer_rail(name, width=45.97, depth=12.83, length=355.6):
    wall = 5.08
    web = wall
    inner_width = width - 2 * wall
    channel = s3d.extrude(name, s3d.rect(width, depth), length, both=True)
    opening_depth = depth - web
    opening = s3d.extrude(
        "channel_opening", s3d.rect(inner_width, opening_depth), length, both=True
    )
    opening = s3d.at(opening, y=-depth / 2 + opening_depth / 2)
    s3d.cut(channel, opening)
    return channel
