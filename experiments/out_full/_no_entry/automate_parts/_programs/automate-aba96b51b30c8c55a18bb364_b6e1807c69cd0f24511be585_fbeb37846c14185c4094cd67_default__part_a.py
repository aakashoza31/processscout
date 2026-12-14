import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def part_a(name, w=80, t=5, h=50):
    outer = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    outer = s3d.at(outer, rx=90)
    upper = rectangular_opening("upper_opening", w - 10, 12, t + 2)
    upper = s3d.at(upper, rx=90, z=13.39)
    lower_left = rectangular_opening("lower_left_opening", 32.5, 22.39, t + 2)
    lower_left = s3d.at(lower_left, rx=90, x=-18.75, z=-8.805)
    lower_right = s3d.copy(lower_left)
    lower_right = s3d.transform(lower_right, x=37.5)
    return s3d.cut(outer, upper, lower_left, lower_right)


def rectangular_opening(name, w, h, depth):
    return s3d.extrude(name, s3d.rect(w, h), depth, both=True)
