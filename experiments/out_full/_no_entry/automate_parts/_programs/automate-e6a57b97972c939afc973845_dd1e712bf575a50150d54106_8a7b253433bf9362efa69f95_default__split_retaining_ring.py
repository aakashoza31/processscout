import math

import sand3d as s3d


def split_retaining_ring_alone():
    b0 = split_retaining_ring_body()
    return s3d.assembly("split_retaining_ring_alone", b0)


def split_retaining_ring_body():
    return s3d.group(
        "split_retaining_ring_body",
        s3d.transform(
            split_retaining_ring("split_retaining_ring"), x=0, y=0, z=14.57, rx=0, ry=0, rz=0
        ),
    )


def split_retaining_ring(name, outer_d=30, inner_d=10, width=10):
    ring = s3d.extrude(name, s3d.circle(outer_d), width, both=True)
    ring = open_bore(ring, inner_d, outer_d, width)
    rim_drop = math.sqrt((outer_d / 2) ** 2 - (inner_d / 2) ** 2)
    return s3d.at(ring, rx=90, z=(rim_drop - outer_d / 2) / 2)


def open_bore(ob, diameter, outer_d, width):
    ob = s3d.hole(ob, diameter)
    tool = s3d.extrude("split", s3d.rect(diameter, outer_d / 2), width * 2, both=True)
    tool = s3d.at(tool, y=-outer_d / 4)
    return s3d.cut(ob, tool)
