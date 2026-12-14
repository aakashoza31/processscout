import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=32.13, rx=0, ry=0, rz=0),
    )


def part_b(name, width=64.32, depth=12.7, height=64.26, bore=10.16, short_end=3.79, shoulder=12.8):
    span = (width - depth) / 2
    crest = (height - depth) / 2
    path = s3d.spline(
        [
            (-span, 0, shoulder),
            (-span * 0.78, 0, crest - depth * 0.3),
            (0, 0, crest),
            (span * 0.78, 0, crest - depth * 0.3),
            (span, 0, shoulder),
        ],
        tangents=((0, 0, 1), (0, 0, -1)),
    )
    arch = s3d.sweep(name, s3d.circle(depth), path)
    arch = s3d.shell(arch, (depth - bore) / 2, open="start end")
    left = straight_tube("short_leg", depth, bore, shoulder - short_end, -span, short_end)
    right = straight_tube("long_leg", depth, bore, shoulder + height / 2, span, -height / 2)
    return s3d.join(arch, left, right)


def straight_tube(name, diameter, bore, length, x, z):
    leg = s3d.cylinder(name, diameter, length)
    leg = s3d.hole(leg, bore)
    return s3d.at(leg, x=x, z=z)
