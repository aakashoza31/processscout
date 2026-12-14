import math

import sand3d as s3d


def female_clamp_alone():
    b0 = female_clamp_body()
    return s3d.assembly("female_clamp_alone", b0)


def female_clamp_body():
    return s3d.group(
        "female_clamp_body",
        s3d.transform(female_clamp("female_clamp"), x=0, y=0, z=18.4, rx=0, ry=0, rz=0),
    )


def female_clamp(
    name,
    width=29.59,
    depth=56.99,
    height=36.8,
    outer_d=40,
    bore_d=32,
    strap_h=30,
    lug_d=11,
    pin_d=6,
    screw_d=4,
):
    cx, cy = -9.29, 1.49
    cz = (height - strap_h) / 2 - 3
    part = s3d.at(
        s3d.extrude(
            name,
            s3d.poly(
                [
                    (0, -outer_d / 2),
                    s3d.arc((0, 0), outer_d / 2, -90, 90),
                    (0, bore_d / 2),
                    s3d.arc((0, 0), bore_d / 2, 90, -90),
                ]
            ),
            strap_h,
            both=True,
        ),
        x=cx,
        y=cy,
        z=cz,
    )
    leg_width = (outer_d - bore_d) / 2
    leg_bottom = -depth / 2
    leg_top = cy - bore_d / 2
    leg = clamp_leg(
        leg_width, leg_top - leg_bottom, strap_h, -23.26 - (leg_top + leg_bottom) / 2, screw_d
    )
    leg = s3d.at(leg, rx=90, rz=90, x=cx + leg_width / 2, y=(leg_top + leg_bottom) / 2, z=cz)
    lug_y = depth / 2 - lug_d / 2
    lug = s3d.extrude("hinge", s3d.circle(lug_d), strap_h, both=True)
    s3d.hole(lug, pin_d, on=lug.face("top"))
    lug = s3d.at(lug, x=cx, y=lug_y, z=cz)
    boss_length = pin_d
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(strap_h), boss_length, both=True),
        ry=90,
        x=width / 2 - 3.09 - boss_length / 2,
        y=1.65,
        z=cz,
    )
    part = s3d.join(part, leg, lug, boss)
    part = hinge_gap(part, cx, lug_y, cz, lug_d, strap_h / 3, 0.31)
    part = grip_ribs(part, cx, cy, cz, bore_d / 2, strap_h)
    return part


def clamp_leg(thickness, length, height, hole_offset, hole_d):
    leg = s3d.extrude("leg", s3d.rect(length, height), thickness, both=True)
    return s3d.hole(leg, hole_d, on=leg.face("top").move(x=hole_offset))


def hinge_gap(part, cx, cy, cz, diameter, gap, land):
    tool = s3d.at(
        s3d.extrude("hinge_gap", s3d.rect(diameter * 2, diameter * 2), gap, both=True),
        x=cx + land - diameter,
        y=cy,
        z=cz,
    )
    return s3d.cut(part, tool)


def grip_ribs(part, cx, cy, cz, radius, height):
    frames = s3d.ring(4, radius, start=-75, angle=100, on=s3d.Frame((cx, cy, cz)))
    rib = s3d.extrude("grip", s3d.rect(1, 1), height, both=True)
    return s3d.join(part, s3d.at(rib, on=frames))
