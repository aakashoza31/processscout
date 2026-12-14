import math

import sand3d as s3d


def base_panel_alone():
    b0 = base_panel_body()
    return s3d.assembly("base_panel_alone", b0)


def base_panel_body():
    return s3d.group(
        "base_panel_body",
        s3d.transform(base_panel("base_panel"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def base_panel(name, width=342.9, length=444.5, thickness=12.7):
    plate = s3d.extrude(name, s3d.rect(width, length), thickness, both=True)
    groove_width = thickness / 4
    groove_depth = thickness / 2
    inner_x = width / 3
    inner_y = -length / 2 + length / 4
    outer_y = -length / 2
    channel = s3d.extrude(
        "channel",
        s3d.poly(
            [
                (-width / 2, outer_y),
                (-inner_x, inner_y),
                (inner_x, inner_y),
                (width / 2, outer_y),
                (width / 2 + groove_width, outer_y),
                (inner_x + groove_width, inner_y + groove_width),
                (-inner_x - groove_width, inner_y + groove_width),
                (-width / 2 - groove_width, outer_y),
            ]
        ),
        groove_depth,
    )
    channel = s3d.at(channel, z=thickness / 2 - groove_depth)
    s3d.cut(plate, channel)
    return plate
