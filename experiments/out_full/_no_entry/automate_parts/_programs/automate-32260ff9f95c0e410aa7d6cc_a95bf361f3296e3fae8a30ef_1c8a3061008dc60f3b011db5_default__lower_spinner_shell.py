import math

import sand3d as s3d


def lower_spinner_shell_alone():
    b0 = lower_spinner_shell_body()
    return s3d.assembly("lower_spinner_shell_alone", b0)


def lower_spinner_shell_body():
    return s3d.group(
        "lower_spinner_shell_body",
        s3d.transform(
            lower_spinner_shell("lower_spinner_shell"), x=0, y=0, z=10.09, rx=0, ry=0, rz=0
        ),
    )


def lower_spinner_shell(
    name,
    length=174.45,
    width=85.55,
    height=20.17,
    wall=1.5,
    collar_d=82.55,
    collar_h=11.43,
    boss_d=14.11,
    boss_x=-71.44,
):
    span = length - 2 * wall
    bowl_width = width * 0.82
    low = -height / 2 + wall
    lip = collar_h / 2 + 0.05
    wing_low = low + wall / 2
    shoulder = lip - 2 * wall
    body = bowl_volume(name, span, bowl_width, wing_low, shoulder, lip)
    centre = bowl_volume("centre", collar_d, collar_d, low, lip - collar_h, lip)
    s3d.join(body, centre)
    inside = bowl_volume(
        "inside",
        span - 2 * wall,
        bowl_width - 2 * wall,
        wing_low + wall,
        shoulder + wall,
        lip + wall,
    )
    middle = bowl_volume(
        "middle",
        collar_d - 2 * wall,
        collar_d - 2 * wall,
        low + wall,
        lip - collar_h + wall,
        lip + wall,
    )
    s3d.cut(body, inside, middle)
    boss = s3d.extrude("boss", s3d.circle(boss_d), 8.31, both=True)
    s3d.hole(boss, boss_d - 2 * wall)
    boss = s3d.at(boss, x=boss_x, z=1.61)
    return s3d.join(body, boss)


def bowl_volume(name, length, width, low, shoulder, lip):
    radius = width / 2
    rise = shoulder - low
    profile = s3d.poly(
        [
            (0, low),
            s3d.spline(
                [
                    (0, low),
                    (radius * 0.5, low + rise * 0.08),
                    (radius * 0.85, low + rise * 0.3),
                    (radius, shoulder),
                ],
                tangents=((1, 0), (0, 1)),
            ),
            (radius, lip),
            (0, lip),
        ]
    )
    return s3d.scale(s3d.revolve(name, profile), (length / width, 1, 1))
