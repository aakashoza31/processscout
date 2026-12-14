import math

import sand3d as s3d


def handle_grip_alone():
    b0 = handle_grip_body()
    return s3d.assembly("handle_grip_alone", b0)


def handle_grip_body():
    return s3d.group(
        "handle_grip_body",
        s3d.transform(handle_grip("handle_grip"), x=0, y=0, z=25.52, rx=0, ry=0, rz=0),
    )


def handle_grip(name, length=162.4, width=22.03, height=51.05, tang=10, square=9.5):
    root = -length / 2 + tang
    low = -height / 2 + square
    high = height / 2 - width / 2
    body = grip_curve(name, root, length - tang, width, low, high, square)
    terminal = s3d.extrude("tang", s3d.rect(tang, square), square, both=True)
    terminal = s3d.at(terminal, x=-length / 2 + tang / 2, z=low)
    return s3d.join(body, terminal)


def grip_curve(name, root, span, diameter, low, high, square):
    shank = 2 * square - 1
    body = s3d.loft(
        name,
        s3d.station(0, shank, shank, x=-low),
        s3d.station(30, shank, shank, x=-low - 0.5),
        s3d.station(48, shank, shank, x=-low),
        s3d.station(60, 20, shank, x=9),
        s3d.station(72, diameter - 1, shank, x=-2),
        s3d.station(90, diameter - 1, diameter - 2, x=-10),
        s3d.station(115, diameter, diameter - 0.5, x=-high + 1),
        s3d.station(130, diameter, diameter, x=-high),
        s3d.station(span - 9, diameter, diameter, x=-high),
        s3d.station(span - 5, diameter - 1, diameter - 1, x=-high),
        s3d.station(span - 2, diameter / 2 + 2, diameter / 2 + 2, x=-high),
        s3d.station(span, 1, 1, x=-high),
    )
    return s3d.at(body, ry=90, x=root)
