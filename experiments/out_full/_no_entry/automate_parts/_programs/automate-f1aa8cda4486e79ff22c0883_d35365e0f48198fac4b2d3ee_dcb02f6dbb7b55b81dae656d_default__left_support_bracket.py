import math

import sand3d as s3d


def left_support_bracket_alone():
    b0 = left_support_bracket_body()
    return s3d.assembly("left_support_bracket_alone", b0)


def left_support_bracket_body():
    return s3d.group(
        "left_support_bracket_body",
        s3d.transform(
            left_support_bracket("left_support_bracket"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0
        ),
    )


def left_support_bracket(
    name,
    w=155,
    d=108.92,
    t=15,
    rim=5,
    tab_width=15,
    corner_r=5.5,
    upper_x=25.55,
    upper_y=40.46,
    lower_x=57.48,
    lower_y=-12.36,
):
    top = d / 2
    right = w / 2
    cx = right - corner_r
    cy = top - corner_r
    outline = s3d.poly(
        [
            (-right, top),
            (cx, top),
            s3d.arc(center=(cx, cy), r=corner_r, start=90, end=-10),
            (60.12, -top),
            (55.2, -top + rim / 5),
            (72.5, top - rim),
            (-right + tab_width, top - rim),
            (-right + tab_width, top - tab_width + rim / 2),
            (-right, top - tab_width + rim / 2),
        ]
    )
    part = s3d.extrude(name, outline, t, both=True)
    part = add_web(part, top - rim, t / 2, lower_x, lower_y)
    boss = s3d.at(
        s3d.extrude("upper_boss", s3d.rect(tab_width, tab_width), t, both=True),
        x=upper_x,
        y=upper_y + rim / 2,
    )
    part = s3d.join(part, boss)
    part = drill_support(
        part,
        rim,
        t,
        -right + tab_width / 2,
        top - tab_width / 2,
        upper_x,
        upper_y,
        lower_x,
        lower_y,
    )
    return part


def add_web(part, top, thickness, lower_x, lower_y):
    web = s3d.extrude(
        "web",
        s3d.poly(
            [
                (-17, top),
                (7.5, top),
                (61.96, -4.86),
                (65, lower_y - thickness),
                (lower_x - thickness, lower_y - thickness),
            ]
        ),
        thickness,
        both=True,
    )
    return s3d.join(part, web)


def drill_support(part, rim, thickness, left_x, left_y, upper_x, upper_y, lower_x, lower_y):
    s3d.hole(part, rim, on=(left_x, left_y), depth=rim)
    s3d.hole(part, thickness / 2, on=(upper_x, upper_y))
    s3d.hole(part, thickness / 2, on=(lower_x, lower_y))
    return part
