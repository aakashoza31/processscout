import math

import sand3d as s3d


def front_shell_alone():
    b0 = front_shell_body()
    return s3d.assembly("front_shell_alone", b0)


def front_shell_body():
    return s3d.group(
        "front_shell_body",
        s3d.transform(front_shell("front_shell"), x=0, y=0, z=13.01, rx=0, ry=0, rz=0),
    )


def front_shell(
    name,
    length=13.89,
    diameter=26.01,
    rear_bore=11,
    rear_depth=5.92,
    web=1.47,
    pilot=4,
    mouth=21,
    lip=2,
    flats=14.72,
    blend=0.3,
):
    radius = diameter / 2
    rear_radius = rear_bore / 2 + blend
    sag = radius - rear_radius
    curve_radius = (length * length + sag * sag) / (2 * sag)
    center_radius = radius - curve_radius
    start_angle = -math.degrees(math.asin(length / curve_radius))
    profile = s3d.poly(
        [
            (0, -length / 2),
            (rear_radius, -length / 2),
            s3d.arc(center=(center_radius, length / 2), r=curve_radius, start=start_angle, end=0),
            (0, length / 2),
        ]
    )
    shell = s3d.at(s3d.revolve(name, profile), ry=90)
    rear_end = -length / 2 + rear_depth + blend
    front_end = rear_end + web
    bore_feature(shell, rear_bore, -length / 2, rear_depth + blend, -1)
    bore_feature(shell, pilot, length / 2, length, 1)
    bore_feature(shell, mouth, length / 2, lip, 1)
    socket_feature(shell, flats, front_end, length / 2 - lip)
    return shell


def bore_feature(ob, diameter, x, depth, direction):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, 0), normal=(direction, 0, 0)), depth=depth)


def socket_feature(ob, flats, bottom, top):
    profile = s3d.polygon(6, flats / math.cos(math.radians(30)))
    frame = s3d.Frame((top, 0, 0), normal=(1, 0, 0)).turn(rz=90)
    return s3d.pocket(ob, profile, depth=top - bottom, on=frame)
