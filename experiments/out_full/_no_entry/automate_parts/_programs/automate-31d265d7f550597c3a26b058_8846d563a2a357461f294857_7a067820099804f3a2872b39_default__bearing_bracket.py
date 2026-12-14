import math

import sand3d as s3d


def bearing_bracket_alone():
    b0 = bearing_bracket_body()
    return s3d.assembly("bearing_bracket_alone", b0)


def bearing_bracket_body():
    return s3d.group(
        "bearing_bracket_body",
        s3d.transform(bearing_bracket("bearing_bracket"), x=0, y=0, z=16.5, rx=0, ry=0, rz=0),
    )


def bearing_bracket(
    name,
    w=73.15,
    d=73.53,
    h=33,
    wall=1.5,
    top_width=70.54,
    bend_span=60.63,
    bend_axis=28.07,
    radius=3.8,
    top_bore=37,
    bottom_bore=20,
    shift=-0.19,
):
    floor = s3d.at(
        s3d.extrude(name, s3d.rect(2 * bend_axis, 2 * bend_axis), wall, both=True),
        x=shift,
        z=-(h - wall) / 2,
    )
    s3d.hole(floor, bottom_bore)
    lid = s3d.at(
        s3d.extrude("lid", s3d.rect(top_width, top_width), wall, both=True),
        x=shift,
        z=(h - wall) / 2,
    )
    s3d.hole(lid, top_bore)
    panels = []
    for turn in (0, 90, 180, 270):
        panel = folded_side("side", bend_axis, radius, wall, h, bend_span, top_width)
        panels.append(s3d.transform(panel, x=shift, rz=turn))
    bridge = s3d.extrude(
        "top_fold",
        s3d.poly(
            [
                (-top_width / 2, h / 2),
                (-top_width / 2, h / 2 - wall),
                (-top_width / 2 + radius, h / 2 - wall),
                (-top_width / 2 + radius, h / 2),
            ]
        ),
        top_width,
        both=True,
    )
    bridge = s3d.at(bridge, rx=90, x=shift)
    return s3d.join(floor, lid, panels, bridge)


def folded_side(name, axis, radius, wall, height, span, top_width):
    lower = -height / 2 + radius
    bend_profile = s3d.poly(
        [
            (axis, lower - radius),
            s3d.arc(center=(axis, lower), r=radius, start=270, end=350),
            (axis + (radius - wall) * 0.985, lower - (radius - wall) * 0.174),
            s3d.arc(center=(axis, lower), r=radius - wall, start=350, end=270),
        ]
    )
    bend = s3d.at(s3d.extrude(name, bend_profile, span, both=True), rx=90)
    bottom_z = lower - radius * 0.174
    bottom_x = axis + radius * 0.985
    top_z = height / 2 - wall
    top_x = bottom_x + (top_z - bottom_z) * 0.176
    sheet = s3d.loft(
        "wall",
        s3d.station(bottom_z, wall / 0.985, span, x=bottom_x - wall / 2 / 0.985, n=100),
        s3d.station(top_z, wall / 0.985, top_width, x=top_x - wall / 2 / 0.985, n=100),
    )
    return s3d.join(bend, sheet)
