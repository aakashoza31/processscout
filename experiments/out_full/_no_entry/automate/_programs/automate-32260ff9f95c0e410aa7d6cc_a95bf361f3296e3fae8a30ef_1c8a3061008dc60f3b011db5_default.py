import math
import sand3d as s3d


def oval_spinner():
    upper_shell = upper_spinner_shell_body()
    sliding_lower_shell = spinner(upper_shell, "sliding_lower_shell", x=-85.68, y=-0.02, z=15.83)
    return s3d.assembly(
        "oval_spinner",
        upper_shell,
        sliding_lower_shell,
        upper_shell=upper_shell,
        sliding_lower_shell=sliding_lower_shell,
    )


def spinner(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_lower_shell = s3d.at(sliding_lower_shell_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_lower_shell, frame, kind="prismatic", range=(0, 42.3))
    return sliding_lower_shell


def upper_spinner_shell_body():
    piece = upper_spinner_shell("upper_spinner_shell")
    piece = s3d.transform(piece, x=0.04, y=-0.02, z=50.88, rx=0, ry=0, rz=0)
    return s3d.group("upper_shell", piece)


def sliding_lower_shell_body(name):
    piece = lower_spinner_shell(f"{name}_piece")
    piece = s3d.transform(piece, x=85.73, y=0, z=-5.77, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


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
    cavity = wing_envelope("wing chamber", length - 2 * wall, wing_width - 2 * wall, wing_rise - wall, bottom - wall)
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
