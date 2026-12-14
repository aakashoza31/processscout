import math

import sand3d as s3d


def part_e_alone():
    b0 = part_e_body()
    return s3d.assembly("part_e_alone", b0)


def part_e_body():
    return s3d.group(
        "part_e_body",
        s3d.transform(part_e("part_e"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def part_e(name, w=55, d=40, t=5, side=5, lower=10, upper=5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 2 * side, d - lower - upper), t + 2, both=True)
    opening = s3d.at(opening, y=(lower - upper) / 2)
    s3d.cut(plate, opening)
    return plate
