import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=26.48, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=150,
    d=60,
    base=-26.475,
    peak=16.355,
    arch_d=40.55,
    axle_d=4,
    wheel_pitch=86.89,
    slot_d=10,
):
    left = -76.55
    right = left + w
    outline = s3d.poly(
        [
            (left, base),
            (left, -8.5),
            s3d.spline(
                [(left, -8.5), (-68, -5), (-48, -1), (-10, 2.8)], tangents=((1, 0.3), (1, 0.1))
            ),
            (11, peak),
            s3d.spline(
                [(11, peak), (28, 15.8), (43, 13.5), (60, 8.5), (right, 2)],
                tangents=((1, 0), (1, -0.4)),
            ),
            (right, base),
        ]
    )
    ob = s3d.extrude(name, outline, d, both=True)
    ob = s3d.transform(ob, rx=90)
    wheel_recesses(ob, arch_d, axle_d, wheel_pitch, d, base)
    s3d.hole(ob, slot_d, on=s3d.Frame((right, 0, -11.89), normal=(1, 0, 0)), depth=w / 3)
    return ob


def wheel_recesses(ob, diameter, axle, pitch, depth, base):
    centers = s3d.grid(
        2, 1, pitch, on=s3d.Frame((5.125, depth / 2, base + 3.975), normal=(0, 1, 0), up=(0, 0, 1))
    )
    s3d.hole(ob, diameter, on=centers, depth=depth / 4)
    opposite = s3d.grid(
        2,
        1,
        pitch,
        on=s3d.Frame((5.125, -depth / 2, base + 3.975), normal=(0, -1, 0), up=(0, 0, 1)),
    )
    s3d.hole(ob, diameter, on=opposite, depth=depth / 4)
    s3d.hole(ob, axle, on=centers)
