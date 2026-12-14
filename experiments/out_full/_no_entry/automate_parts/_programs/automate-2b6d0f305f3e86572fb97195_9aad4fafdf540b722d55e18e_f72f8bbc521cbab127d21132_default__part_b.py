import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=31.5, rx=0, ry=0, rz=0),
    )


def part_b(name, w=110, d=60, h=63):
    t = h / 21
    flange = s3d.at(s3d.extrude("flange", s3d.rect(w, d), t), z=h / 2 - t)
    web = s3d.at(
        s3d.extrude("web", s3d.rect(2 * t / 3, d - 2), h - t), x=w / 2 - t / 3, y=-1, z=-h / 2
    )
    return s3d.join(flange, web)
