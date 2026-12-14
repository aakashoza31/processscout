import math

import sand3d as s3d


def part_h_alone():
    b0 = part_h_body()
    return s3d.assembly("part_h_alone", b0)


def part_h_body():
    return s3d.group(
        "part_h_body",
        s3d.transform(part_h("part_h"), x=0, y=0, z=45, rx=0, ry=0, rz=0),
    )


def part_h(name, w=41, d=10, h=90):
    blank = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    lower = s3d.extrude("lower_tool", s3d.circle(62.86), d, both=True)
    lower = s3d.at(lower, x=-35.1, z=-17.17, rx=90)
    middle = s3d.extrude("middle_tool", s3d.circle(8.2), d, both=True)
    middle = s3d.at(middle, x=-4.5, z=-10, rx=90)
    upper = s3d.extrude("upper_tool", s3d.circle(90.11), d, both=True)
    upper = s3d.at(upper, x=-42.42, z=20.66, rx=90)
    return s3d.cut(blank, lower, middle, upper)
