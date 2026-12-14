import math

import sand3d as s3d


def bench_platform_alone():
    b0 = bench_platform_body()
    return s3d.assembly("bench_platform_alone", b0)


def bench_platform_body():
    return s3d.group(
        "bench_platform_body",
        s3d.transform(bench_platform("bench_platform"), x=0, y=0, z=68.58, rx=0, ry=0, rz=0),
    )


def bench_platform(name, length=762, depth=198.12, height=137.16, timber=15.24):
    low_width = 81.28
    high_width = 76.2
    middle_width = 57.15
    middle_y = 3.805
    low_y = -depth / 2 + low_width / 2
    high_y = depth / 2 - high_width / 2
    low_top = height / 2 - 3 * timber
    low = plank(name, length, low_width, timber, low_y, low_top)
    high = plank("high", length, high_width, timber, high_y, height / 2)
    middle = plank("middle", length, middle_width, timber, middle_y, -timber / 2)
    support = trestle(timber, height, low_top, -58.42, 55.88)
    supports = s3d.at(support, on=s3d.grid(3, 1, length / 2 - 4.5 * timber))
    return s3d.join(low, high, middle, supports)


def plank(name, length, width, thickness, y, top):
    return s3d.at(
        s3d.extrude(name, s3d.rect(length, width), thickness, both=True), y=y, z=top - thickness / 2
    )


def trestle(t, height, low_top, low_y, high_y):
    bottom = -height / 2
    low_height = low_top - t - bottom
    high_height = height - t
    low_leg = s3d.at(s3d.extrude("low_leg", s3d.rect(t, t), low_height), y=low_y, z=bottom)
    high_leg = s3d.at(s3d.extrude("high_leg", s3d.rect(t, t), high_height), y=high_y, z=bottom)
    cross = s3d.at(
        s3d.extrude("cross", s3d.rect(t, high_y - low_y), t), y=(high_y + low_y) / 2, z=-2.5 * t
    )
    return s3d.join(low_leg, high_leg, cross)
