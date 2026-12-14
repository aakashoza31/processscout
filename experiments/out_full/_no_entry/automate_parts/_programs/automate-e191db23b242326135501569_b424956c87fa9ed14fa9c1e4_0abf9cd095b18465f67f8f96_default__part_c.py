import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=279.4, rx=0, ry=0, rz=0),
    )


def part_c(name, w=1701.8, d=1727.2, h=558.8, t=25.4, rim=88.9, end=114.3):
    side = stepped_side("side", w, d, h, t, rim, end)
    other = s3d.transform(s3d.copy(side), mirror="x")
    back = s3d.at(s3d.extrude(name, s3d.rect(w - 2 * (rim - t), t), h, both=True), y=d / 2 - t / 2)
    cap = s3d.at(
        s3d.extrude("back_rim", s3d.rect(w - 2 * (rim - t), end), t), y=d / 2 - end / 2, z=h / 2 - t
    )
    return s3d.join(back, side, other, cap)


def stepped_side(name, w, d, h, t, rim, end):
    x = w / 2
    y = d / 2
    profile = s3d.poly(
        [
            (x - rim, -y),
            (x - rim + t, -y),
            (x - rim + t, -y + end - t),
            (x, -y + end - t),
            (x, y - end),
            (x - rim + t, y - end),
            (x - rim + t, y),
            (x - rim, y),
            (x - rim, y - end - t),
            (x - t, y - end - t),
            (x - t, -y + end),
            (x - rim, -y + end),
        ]
    )
    wall = s3d.extrude(name, profile, h, both=True)
    cap = s3d.at(
        s3d.extrude("side_rim", s3d.rect(rim, d - 2 * end + t), t),
        x=x - rim / 2,
        y=-t / 2,
        z=h / 2 - t,
    )
    return s3d.join(wall, cap)
