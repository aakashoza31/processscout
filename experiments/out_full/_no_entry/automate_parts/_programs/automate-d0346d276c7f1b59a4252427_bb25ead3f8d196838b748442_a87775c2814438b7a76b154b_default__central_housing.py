import math

import sand3d as s3d


def central_housing_alone():
    b0 = central_housing_body()
    return s3d.assembly("central_housing_alone", b0)


def central_housing_body():
    return s3d.group(
        "central_housing_body",
        s3d.transform(central_housing("central_housing"), x=0, y=0, z=21.08, rx=0, ry=0, rz=0),
    )


def central_housing(
    name,
    d=62.5,
    h=42,
    bore=46,
    cavity=42,
    roof=-4,
    bore_floor=-1,
    flat=25,
    slot_w=15,
    recess_top=9,
    hole_d=4.15,
    corner_d=56.43,
    rib_w=21,
    boss_d=8,
    boss_h=2.5,
):
    outer = s3d.extrude(name, s3d.circle(d), h, taper=8.88, both=True)
    s3d.hole(outer, bore, depth=h / 2 - bore_floor, on=s3d.local(outer, 0, 0, h / 2))
    s3d.pocket(
        outer,
        s3d.rect(cavity, cavity),
        depth=roof + h / 2,
        on=s3d.local(outer, 0, 0, -h / 2, 180, 0, 0),
    )
    corner_hollows(outer, corner_d, roof + h / 2, rib_w, h)
    mounting_recess(outer, flat, slot_w, recess_top, h, d)
    radial_bosses(outer, hole_d, boss_d, boss_h, flat, h)
    return outer


def corner_hollows(ob, diameter, depth, rib, h):
    tool = s3d.at(s3d.extrude("corner_hollow", s3d.circle(diameter), depth, taper=8.88), z=-h / 2)
    quadrant = s3d.at(
        s3d.extrude("quadrant", s3d.rect(diameter, diameter), depth),
        x=(diameter + rib) / 2,
        y=(diameter + rib) / 2,
        z=-h / 2,
    )
    tool = s3d.intersect(tool, quadrant)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(4, 0)))


def mounting_recess(ob, flat, width, top, h, d):
    tool = s3d.at(s3d.extrude("recess", s3d.rect(d, width), top + h / 2), x=flat + d / 2, z=-h / 2)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(4, 0)))


def radial_bosses(ob, diameter, boss_d, boss_h, flat, h):
    for z in (h / 2 - 19, -h / 2 + 6):
        frames = s3d.ring(4, flat, on=s3d.local(ob, 0, 0, z)).turn(ry=90)
        tool = s3d.cylinder("boss", boss_d, boss_h)
        s3d.join(ob, s3d.at(tool, on=frames))
        s3d.hole(
            ob,
            diameter,
            depth=2 * boss_h,
            on=s3d.ring(4, flat + boss_h, on=s3d.local(ob, 0, 0, z)).turn(ry=90),
        )
    return ob
