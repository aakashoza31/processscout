import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=85.5, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    width=140,
    depth=67,
    height=171,
    plate_t=10,
    base_t=11,
    flange_d=102,
    bearing_pitch=50,
    bore_d=17,
    bolt_d=9,
    rib_t=8,
):
    bottom = -height / 2
    upper = height / 2 - flange_d / 2
    lower = upper - bearing_pitch
    rear = -depth / 2
    base_depth = depth - 18
    base = s3d.at(
        s3d.extrude(name, s3d.rect(width, base_depth, r=2), base_t),
        y=rear + base_depth / 2,
        z=bottom,
    )
    s3d.fillet(base, 2, edges="top")
    s3d.hole(base, base_t, on=s3d.grid(2, 1, 104).move(y=-8.5))
    outline = s3d.poly(
        [
            (-flange_d / 2, lower),
            (-flange_d / 2, upper),
            s3d.arc(center=(0, upper), r=flange_d / 2, start=180, end=0),
            (flange_d / 2, lower),
            s3d.arc(center=(0, lower), r=flange_d / 2, start=0, end=-180),
        ]
    )
    flange = s3d.at(s3d.extrude("flange", outline, plate_t), y=rear + plate_t, rx=90)
    flange_reliefs(flange, rear + plate_t, upper, lower)
    s3d.join(base, flange)
    rib_profile = s3d.poly(
        [(18, lower + 6), (42, bottom + base_t), (42 - rib_t, bottom + base_t), (11, lower + 3)]
    )
    rib = s3d.at(s3d.extrude("rib", rib_profile, 37), y=13.5, rx=90)
    rib = s3d.split(
        rib,
        s3d.Frame((0, 13.5, bottom + base_t), (0, -1, -14 / (lower - bottom - base_t))),
        keep="above",
    )
    s3d.fillet(rib, 2, edges="all")
    twin = s3d.transform(s3d.copy(rib), mirror="x")
    s3d.join(base, rib, twin)
    bridge = s3d.at(
        s3d.extrude(
            "rear_foot",
            s3d.poly([(-42, bottom + base_t), (42, bottom + base_t), (25, lower), (-25, lower)]),
            plate_t,
        ),
        y=rear + plate_t,
        rx=90,
    )
    s3d.join(base, bridge)
    upper_profile = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=20, start=60, end=120),
            (-27, 7.794),
            s3d.arc(center=(-22.5, 0), r=9, start=120, end=240),
            (-10, -17.32),
            s3d.arc(center=(0, 0), r=20, start=240, end=300),
            (27, -7.794),
            s3d.arc(center=(22.5, 0), r=9, start=300, end=420),
        ]
    )
    boss = s3d.at(s3d.extrude("upper_bearing", upper_profile, 57), y=depth / 2, z=upper, rx=90)
    s3d.join(base, boss)
    boss2 = s3d.at(s3d.extrude("lower_bearing", s3d.circle(37), 34), y=10.5, z=lower, rx=90)
    s3d.fillet(boss2, 2, edges="bottom")
    s3d.join(base, boss2)
    spine_h = bearing_pitch - 20
    spine = s3d.at(s3d.extrude("spine", s3d.rect(rib_t, 23), spine_h), y=-12, z=lower)
    s3d.join(base, spine)
    flange_holes(base, bolt_d, upper, lower, rear)
    s3d.hole(base, bore_d, on=s3d.Frame((0, rear, upper), (0, -1, 0)))
    s3d.hole(base, bore_d, depth=41, on=s3d.Frame((0, rear, lower), (0, -1, 0)))
    return base


def flange_holes(ob, diameter, upper, lower, rear):
    face = s3d.Frame((0, rear, (upper + lower) / 2), (0, -1, 0))
    s3d.hole(ob, diameter, on=s3d.grid(2, 2, 84, upper - lower, on=face))
    s3d.hole(ob, diameter, on=s3d.grid(1, 2, 0, 138, on=face))


def flange_reliefs(ob, front, upper, lower, recess=2):
    top_profile = s3d.poly(
        [(6, upper + 23), (16, upper + 44), (42, upper + 28), (47, upper + 12), (37, upper + 7)],
        fillet=4,
    )
    side_profile = s3d.poly(
        [
            (26, upper - 14),
            (46, upper - 8),
            (46, lower + 14),
            (36, lower + 8),
            (32, lower - 32),
            (27, lower - 32),
        ],
        fillet=recess,
    )
    for profile in (top_profile, side_profile):
        s3d.pocket(
            ob,
            s3d.mirror(profile),
            depth=recess,
            on=s3d.Frame(origin=(0, front, 0), normal=(0, 1, 0)),
        )
