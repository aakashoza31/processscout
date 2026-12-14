import math

import sand3d as s3d


def rotating_guard_alone():
    b0 = rotating_guard_body()
    return s3d.assembly("rotating_guard_alone", b0)


def rotating_guard_body():
    return s3d.group(
        "rotating_guard_body",
        s3d.transform(rotating_guard("rotating_guard"), x=0, y=0, z=70.81, rx=0, ry=0, rz=0),
    )


def rotating_guard(
    name,
    height=133.3,
    shaft_d=95.25,
    bore_d=88.9,
    collar_h=12.7,
    wall_t=1.6,
    cone_angle=5.11,
    edge_angle=20.5,
    edge_x=-6.0,
    center_x=2.41,
):
    bottom = -70.76
    foot = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), collar_h), x=center_x, z=bottom)
    s3d.hole(foot, bore_d)
    wall = guard_wall(height - collar_h, shaft_d / 2, wall_t, cone_angle, edge_angle, edge_x)
    wall = s3d.at(wall, x=center_x, z=bottom + collar_h)
    return s3d.join(foot, wall)


def guard_wall(h, radius, thickness, taper_angle, opening_angle, opening_x):
    top_r = radius + h * math.tan(math.radians(taper_angle))
    wall = s3d.revolve(
        "guard_wall",
        s3d.poly([(radius - thickness, 0), (radius, 0), (top_r, h), (top_r - thickness, h)]),
    )
    plane = s3d.Frame(
        (opening_x, 0, 0),
        normal=(-math.cos(math.radians(opening_angle)), 0, -math.sin(math.radians(opening_angle))),
    )
    return s3d.split(wall, plane, keep="above")
