import math

import sand3d as s3d


def upper_housing_alone():
    b0 = upper_housing_body()
    return s3d.assembly("upper_housing_alone", b0)


def upper_housing_body():
    return s3d.group(
        "upper_housing_body",
        s3d.transform(upper_housing("upper_housing"), x=0, y=0, z=12.12, rx=0, ry=0, rz=0),
    )


def upper_housing(name, w=162, d=129.9, h=21, t=3, corner=10, slope=9):
    base = s3d.extrude(name, housing_outline(w, d, corner), h, both=True)
    base = s3d.fillet(base, t, edges="top")
    base = bevel_roof(base, w, d, h, slope, 0)
    cavity = s3d.at(
        s3d.extrude("inside", s3d.offset(housing_outline(w, d, corner), -t), h, both=True), z=-t
    )
    cavity = bevel_roof(cavity, w, d, h, slope, t)
    base = s3d.cut(base, cavity)
    base = roof_openings(base, h, t)
    return base


def housing_outline(w, d, r):
    return s3d.poly(
        [
            (-w / 2, -d / 2 + 6),
            (-w / 2 + 36, -d / 2),
            (w / 2 - 36, -d / 2),
            (w / 2, -d / 2 + 6),
            (w / 2, d / 2 - 12),
            (28, d / 2),
            (-28, d / 2),
            (-w / 2, d / 2 - 12),
        ],
        fillet=r,
    )


def bevel_roof(ob, w, d, h, drop, inset):
    rise = drop / 18
    frame = s3d.Frame((0, d / 2 - 18, h / 2 - inset), normal=(0, rise, 1))
    tool = s3d.extrude("bevel", s3d.rect(w * 2, d * 2), h * 2, on=frame)
    s3d.cut(ob, tool)
    side_frame = s3d.Frame(
        (28, d / 2 - 18, h / 2 - inset), normal=(rise * 12 / (w / 2 - 28), rise, 1)
    )
    tool = s3d.extrude("side_bevel", s3d.rect(w * 2, d * 2), h * 2, on=side_frame)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(ob, tool, twin)


def roof_openings(ob, h, t):
    s3d.hole(ob, 50, on=s3d.grid(2, 1, 90).move(y=9.66))
    s3d.hole(ob, 32.2, on=(54.83, -38.46))
    s3d.pocket(ob, s3d.rect(56, 34), on=s3d.Frame((0, -42, h / 2)), depth=t + 1)
    s3d.pocket(ob, s3d.rect(8, 18), on=s3d.Frame((0, 22, h / 2)), depth=t + 1)
    arm = 4
    # Cruciform switch clearance: equal arms, twice as long as their half width.
    cross = s3d.poly(
        [
            (-arm, -2 * arm),
            (arm, -2 * arm),
            (arm, -arm),
            (2 * arm, -arm),
            (2 * arm, arm),
            (arm, arm),
            (arm, 2 * arm),
            (-arm, 2 * arm),
            (-arm, arm),
            (-2 * arm, arm),
            (-2 * arm, -arm),
            (-arm, -arm),
        ]
    )
    s3d.pocket(ob, cross, on=s3d.grid(2, 1, 21, on=s3d.Frame((0, -3, h / 2))), depth=t + 1)
    s3d.hole(ob, 8, on=s3d.grid(1, 2, 0, 14).move(x=-52, y=-40))
    return ob
