import math

import sand3d as s3d


def upper_spinner_shell_alone():
    b0 = upper_spinner_shell_body()
    return s3d.assembly("upper_spinner_shell_alone", b0)


def upper_spinner_shell_body():
    return s3d.group(
        "upper_spinner_shell_body",
        s3d.transform(
            upper_spinner_shell("upper_spinner_shell"), x=0, y=0, z=11.53, rx=0, ry=0, rz=0
        ),
    )


def upper_spinner_shell(
    name,
    length=171.5,
    width=82.55,
    height=16.92,
    wall=1.5,
    bottom=-7.21,
    cap_straight=14.35,
    wing_width=69,
    wing_rise=10,
    hole_d=11.11,
    hole_x=-71.44,
    eye_height=8.31,
):
    wing = wing_envelope(name, length, wing_width, wing_rise, bottom)
    s3d.shell(wing, wall, open="start")
    s3d.hole(wing, width - 2 * wall)
    cap = cap_envelope("cap", width, cap_straight, height, bottom, wall)
    s3d.shell(cap, wall, open="start")
    cavity = wing_envelope(
        "wing chamber", length - 2 * wall, wing_width - 2 * wall, wing_rise - wall, bottom - wall
    )
    s3d.cut(cap, cavity)
    s3d.join(wing, cap)
    boss = s3d.at(s3d.cylinder("eye", hole_d + 2 * wall, eye_height), x=hole_x, z=bottom)
    s3d.join(wing, boss)
    s3d.hole(wing, hole_d, on=(hole_x, 0))
    return wing


def wing_envelope(name, length, width, rise, bottom):
    return s3d.loft(
        name,
        s3d.station(bottom, length, width),
        s3d.station(bottom + rise * 0.4, length * 0.98, width * 0.98),
        s3d.station(bottom + rise * 0.8, length * 0.90, width * 0.88),
        s3d.station(bottom + rise, length * 0.70, width * 0.70),
    )


def cap_envelope(name, diameter, straight, height, bottom, wall):
    return s3d.loft(
        name,
        s3d.station(bottom, diameter, diameter),
        s3d.station(bottom + straight / 2, diameter, diameter),
        s3d.station(bottom + straight, diameter, diameter),
        s3d.station(bottom + height - wall / 2, diameter * 0.80, diameter * 0.80),
        s3d.station(bottom + height, diameter * 0.5, diameter * 0.5),
    )
