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


def part_a(name, length=1000, depth=25, height=50, bore_d=5):
    bar = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    s3d.hole(
        bar, bore_d, depth=height, on=[(355, 0), (-265, 0), (-420, 0), (45, 0), (-110, 0), (200, 0)]
    )
    return bar
