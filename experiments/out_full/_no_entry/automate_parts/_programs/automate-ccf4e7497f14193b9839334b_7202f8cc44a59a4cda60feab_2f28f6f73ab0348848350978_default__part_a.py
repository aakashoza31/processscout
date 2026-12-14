import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=137.5, rx=0, ry=0, rz=0),
    )


def part_a(name, width=600, length=2000, height=275):
    top_t = height * 25 / 275
    leg = width / 12
    top = s3d.at(
        s3d.extrude("top", s3d.rect(width, length), top_t, both=True), z=height / 2 - top_t / 2
    )
    supports = s3d.at(
        s3d.extrude("leg", s3d.rect(leg, leg), height - top_t),
        on=s3d.grid(2, 2, width - leg, length - leg),
        z=-height / 2,
    )
    return s3d.join(top, supports)
