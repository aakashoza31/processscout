import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=19, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name, w=44, d=13.6, h=38, wall=2, lip=1.2, rear_return=7, front_return=3.2, tab_width=8, rise=8
):
    floor_profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (tab_width / 2, d / 2),
            (tab_width / 2, d / 2 - wall),
            (-tab_width / 2, d / 2 - wall),
            (-tab_width / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    bracket = s3d.at(s3d.extrude(name, floor_profile, wall), z=-h / 2)
    rail = upright("upright", w, d, h, wall, lip, rear_return, front_return)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    back = s3d.at(s3d.box("back", w, lip, rise), y=-d / 2 + lip / 2, z=-h / 2)
    tabs = retaining_tabs(tab_width, wall, rise, d, h)
    return s3d.join(bracket, rail, twin, back, tabs)


def upright(name, w, d, h, wall, lip, rear_return, front_return):
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + rear_return, -d / 2),
            (-w / 2 + rear_return, -d / 2 + lip),
            (-w / 2 + wall, -d / 2 + lip),
            (-w / 2 + wall, d / 2 - wall),
            (-w / 2 + front_return, d / 2 - wall),
            (-w / 2 + front_return, d / 2),
            (-w / 2, d / 2),
        ]
    )
    return s3d.extrude(name, profile, h, both=True)


def retaining_tabs(width, wall, rise, d, h):
    tab = s3d.box("tab", width, wall, rise)
    return s3d.at(tab, on=s3d.grid(2, 1, 2 * width), y=d / 2 - wall / 2, z=-h / 2)
