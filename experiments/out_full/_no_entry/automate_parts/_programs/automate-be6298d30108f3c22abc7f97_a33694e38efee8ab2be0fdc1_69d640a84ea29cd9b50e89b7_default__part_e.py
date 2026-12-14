import math

import sand3d as s3d


def part_e_alone():
    b0 = part_e_body()
    return s3d.assembly("part_e_alone", b0)


def part_e_body():
    return s3d.group(
        "part_e_body",
        s3d.transform(part_e("part_e"), x=0, y=0, z=270, rx=0, ry=0, rz=0),
    )


def part_e(name, w=680, d=25, h=540, rail=40):
    frame = s3d.extrude(name, s3d.rect(w, h), d, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 2 * rail, h - 2 * rail), d, both=True)
    frame = s3d.cut(frame, opening)
    return s3d.at(frame, rx=90)
