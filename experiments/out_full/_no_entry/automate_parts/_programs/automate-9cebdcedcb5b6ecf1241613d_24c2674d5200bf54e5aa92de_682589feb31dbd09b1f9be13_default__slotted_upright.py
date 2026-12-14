import math

import sand3d as s3d


def slotted_upright_alone():
    b0 = slotted_upright_body()
    return s3d.assembly("slotted_upright_alone", b0)


def slotted_upright_body():
    return s3d.group(
        "slotted_upright_body",
        s3d.transform(slotted_upright("slotted_upright"), x=0, y=0, z=355.6, rx=0, ry=0, rz=0),
    )


def slotted_upright(name, width=16.69, depth=39.62, length=711.2):
    t = 2
    profile = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (-width / 2 + t, -depth / 2),
            (-width / 2 + t, depth / 2 - t),
            (width / 2, depth / 2 - t),
            (width / 2, depth / 2),
            (-width / 2, depth / 2),
        ]
    )
    part = s3d.extrude(name, profile, length, both=True)
    perforate_flange(part, width, depth, length)
    return part


def perforate_flange(part, width, depth, length):
    count = 59
    frames = s3d.grid(1, count, 0, length / (count - 1), on=s3d.local(part, 0, depth / 2, 0, rx=90))
    s3d.hole(part, 2.2, on=frames, depth=2)
