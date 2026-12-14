import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=49.22, rx=0, ry=0, rz=0),
    )


def part_d(name, width=275.71, depth=238.81, height=98.43, rod_d=22.23):
    radius = (width - 2 * rod_d / math.sqrt(3)) / 2
    half_depth = (depth - rod_d) / 2
    half_height = (height - rod_d) / 2
    base_path = s3d.poly(
        [
            (-radius / 2, -half_depth),
            (radius / 2, -half_depth),
            (radius, 0),
            (radius / 2, half_depth),
            (-radius / 2, half_depth),
            (-radius, 0),
        ]
    )
    base = s3d.at(s3d.wire(name, base_path, rod_d, closed=True), z=-half_height)
    upright = rectangular_frame(half_depth, half_height, rod_d)
    return s3d.join(base, upright)


def rectangular_frame(half_span, half_height, rod_d):
    return s3d.wire(
        "upright",
        [
            (0, -half_span, -half_height),
            (0, half_span, -half_height),
            (0, half_span, half_height),
            (0, -half_span, half_height),
        ],
        rod_d,
        closed=True,
    )
