import math

import sand3d as s3d


def lock_housing_alone():
    b0 = lock_housing_body()
    return s3d.assembly("lock_housing_alone", b0)


def lock_housing_body():
    return s3d.group(
        "lock_housing_body",
        s3d.transform(lock_housing("lock_housing"), x=0, y=0, z=10.2, rx=0, ry=0, rz=0),
    )


def lock_housing(
    name,
    w=42.66,
    d=32.25,
    h=20.4,
    wall=2,
    screw_d=2,
    boss_d=6,
    spindle_d=5,
    spindle_x=-8.33,
    spindle_y=2.73,
    relief_d=22,
    slot_top=-7.27,
    right_y=-2.15,
    left_y=-5.27,
):
    floor_z = -h / 2 + wall
    inner_h = h - wall
    body = s3d.extrude(name, s3d.rect(w, d, r=wall), h, both=True)
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall), inner_h), z=floor_z)
    s3d.cut(body, cavity)
    x = w / 2 - boss_d / 2
    y = d / 2 - boss_d / 2
    frames = s3d.grid(2, 1, 2 * x, on=s3d.Frame((0, y, floor_z)))
    pillars = s3d.at(s3d.cylinder("pillars", boss_d, inner_h), on=frames)
    s3d.join(body, pillars)
    add_pillar(body, x, right_y, floor_z, boss_d, inner_h)
    web = s3d.poly(
        [
            (-w / 2 + wall, spindle_y),
            s3d.arc(center=(spindle_x, spindle_y), r=relief_d / 2, start=180, end=230),
            (-14.81, -7.27),
            (-w / 2 + wall, -7.27),
        ]
    )
    s3d.join(body, s3d.at(s3d.extrude("curved_web", web, inner_h), z=floor_z))
    s3d.hole(body, screw_d, on=s3d.grid(2, 1, 2 * x, on=s3d.Frame((0, y, h / 2))), depth=inner_h)
    s3d.hole(body, screw_d, on=s3d.Frame((x, right_y, h / 2)), depth=inner_h)
    s3d.hole(body, screw_d, on=s3d.Frame((-x, left_y, h / 2)), depth=inner_h)
    opening = s3d.at(
        s3d.extrude(
            "side_opening", s3d.rect(wall * 2, slot_top - (-d / 2 + wall)), h - wall - spindle_d
        ),
        x=w / 2 - wall / 2,
        y=(slot_top - d / 2 + wall) / 2,
        z=-h / 2 + spindle_d,
    )
    s3d.cut(body, opening)
    rail = s3d.at(
        s3d.extrude("floor_rail", s3d.rect(w - 2 * wall, wall), boss_d / 2),
        y=-d / 2 + wall + wall / 2,
        z=floor_z,
    )
    s3d.join(body, rail)
    spindle = s3d.at(s3d.cylinder("spindle_base", 6.7, 4.9), x=spindle_x, y=spindle_y, z=floor_z)
    stem = s3d.at(s3d.cylinder("spindle", spindle_d, 6.3), x=spindle_x, y=spindle_y, z=-3.3)
    tip = s3d.at(s3d.cone("tip", spindle_d, 2.2, d2=0.6), x=spindle_x, y=spindle_y, z=3)
    s3d.join(body, spindle, stem, tip)
    s3d.hole(body, 3.2, on=s3d.Frame((6.37, spindle_y, floor_z)), depth=wall)
    return body


def add_pillar(body, x, y, z, d, h):
    pillar = s3d.at(s3d.cylinder("pillar", d, h), x=x, y=y, z=z)
    return s3d.join(body, pillar)
