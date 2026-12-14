import math

import sand3d as s3d


def tube_support_bracket_alone():
    b0 = tube_support_bracket_body()
    return s3d.assembly("tube_support_bracket_alone", b0)


def tube_support_bracket_body():
    return s3d.group(
        "tube_support_bracket_body",
        s3d.transform(
            tube_support_bracket("tube_support_bracket"), x=0, y=0, z=34.65, rx=0, ry=0, rz=0
        ),
    )


def tube_support_bracket(
    name,
    w=53.73,
    d=38.51,
    h=69.29,
    wall=3.175,
    rear_x=-16.93,
    front_x=21.58,
    ledge_z=-6.7,
    inner_x=-10.37,
    lip_y=9.32,
    tab_width=19.05,
):
    low = -h / 2
    side = [
        (-w / 2, low),
        (front_x, low),
        (front_x, -5.08),
        (front_x - wall / 2, ledge_z),
        (inner_x, 24.0),
        (rear_x, 28.5),
        (rear_x, -22.0),
        (-w / 2, -27.3),
    ]
    part = side_web(name, side, wall, -d / 2 + wall / 2)
    s3d.join(part, s3d.transform(s3d.copy(part), mirror="y"))
    spine = [
        (-w / 2, low),
        (rear_x + wall, low),
        (rear_x + wall, ledge_z),
        (inner_x, ledge_z),
        (inner_x, 23.5),
        (rear_x, 28.5),
        (rear_x, -22.0),
        (-w / 2, -27.3),
    ]
    s3d.join(part, side_web("spine", spine, d, 0))
    tab = [
        (rear_x, 23.8),
        (-20.5, 27.3),
        (-22.4, 25.6),
        (-w / 2, h / 2 - 4.5),
        (-w / 2, h / 2 - 0.7),
        (-w / 2 + 0.7, h / 2),
        (inner_x, 23.5),
    ]
    s3d.join(part, side_web("tab", tab, tab_width, 0))
    rail = [(inner_x, ledge_z), (front_x - wall, ledge_z), (front_x - wall, -4.9), (inner_x, 24.0)]
    s3d.join(part, side_web("ledge", rail, d / 2 - lip_y, (d / 2 + lip_y) / 2))
    front = s3d.at(
        s3d.extrude("front_wall", s3d.rect(wall, d), ledge_z - low), x=front_x - wall / 2, z=low
    )
    s3d.join(part, front)
    clip = [
        (front_x - wall, ledge_z),
        (front_x, -11.39),
        (22.26, -8.85),
        (26.12, -4.99),
        (26.86, -3.2),
        (26.66, -1.7),
        (25.8, -0.93),
        (23.0, -0.93),
        (22.4, -1.6),
        (23.3, -2.5),
        (19.8, -6.1),
        (14.99, -0.93),
        (14.99, ledge_z),
    ]
    s3d.join(part, side_web("retaining_lip", clip, tab_width, 0))
    return part


def side_web(name, outline, thickness, y):
    return s3d.at(s3d.extrude(name, s3d.poly(outline), thickness, both=True), rx=90, y=y)
