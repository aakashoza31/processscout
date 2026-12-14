import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=1010, rx=0, ry=0, rz=0),
    )


def part_b(name, width=900, depth=80, height=2020):
    back = s3d.at(
        s3d.extrude("back", s3d.rect(width, depth / 4), height - 20, both=True), y=-depth / 4, z=-10
    )
    core = s3d.at(
        s3d.extrude("core", s3d.rect(width - 40, depth * 3 / 4), height, both=True), y=depth / 4
    )
    s3d.join(core, back)
    return core
