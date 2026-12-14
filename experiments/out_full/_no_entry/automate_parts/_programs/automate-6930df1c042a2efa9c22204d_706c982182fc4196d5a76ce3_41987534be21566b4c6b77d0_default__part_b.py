import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def part_b(name, width=1270, depth=1270, thickness=50.8, rail_width=25.4):
    side = thickness
    outer = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    opening = s3d.extrude(
        "opening", s3d.rect(width - 2 * side, depth - 2 * side), thickness + 2, both=True
    )
    frame = s3d.cut(outer, opening)
    cross = s3d.extrude("crossrail", s3d.rect(width - 2 * side, rail_width), thickness, both=True)
    cross_a = s3d.at(s3d.copy(cross), y=-203.2)
    cross_b = s3d.at(cross, y=203.2)
    s3d.join(frame, cross_a, cross_b)
    return frame
