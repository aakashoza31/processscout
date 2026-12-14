import math

import sand3d as s3d


def piston_alone():
    b0 = piston_body()
    return s3d.assembly("piston_alone", b0)


def piston_body():
    return s3d.group(
        "piston_body",
        s3d.transform(piston("piston"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def piston(
    name,
    diameter=90,
    height=70,
    wall=5,
    crown=15,
    pin_d=25,
    boss_d=35,
    boss_inner=31.17,
    pin_z=-5,
    groove_depth=2,
    groove_width=2,
    groove_pitch=5,
    bevel=2.5,
    recess_w=24,
    recess_d=15,
):
    skirt = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    envelope = s3d.copy(skirt)
    s3d.pocket(
        skirt, s3d.circle(diameter - 2 * wall), depth=height - crown, on=skirt.face("bottom")
    )
    add_pin_bosses(skirt, envelope, diameter, boss_d, boss_inner, pin_z)
    s3d.hole(skirt, pin_d, depth=diameter, on=s3d.Frame((diameter / 2, 0, pin_z), normal=(1, 0, 0)))
    ring_grooves(
        skirt,
        diameter,
        height / 2 - wall - groove_width / 2,
        groove_width,
        groove_depth,
        groove_pitch,
    )
    s3d.chamfer(skirt, bevel, edges="top", angle=45)
    s3d.pocket(
        skirt,
        s3d.rect(recess_w, recess_d, r=groove_depth),
        depth=groove_depth,
        on=skirt.face("top"),
    )
    return skirt


def add_pin_bosses(ob, envelope, diameter, boss_d, inner, z):
    length = diameter / 2 - inner
    boss = s3d.at(
        s3d.extrude("pin boss", s3d.circle(boss_d), length, both=True),
        x=inner + length / 2,
        z=z,
        ry=90,
    )
    opposite = s3d.transform(s3d.copy(boss), mirror="x")
    bosses = s3d.join(boss, opposite)
    s3d.intersect(bosses, envelope)
    s3d.join(ob, bosses)


def ring_grooves(ob, diameter, top_center, width, depth, pitch):
    cutter = s3d.extrude("ring groove", s3d.circle(diameter + depth), width, both=True)
    s3d.hole(cutter, diameter - 2 * depth)
    frames = s3d.grid(
        1,
        2,
        0,
        pitch,
        on=s3d.Frame((0, 0, top_center - pitch / 2), normal=(0, -1, 0), up=(0, 0, 1)),
    )
    s3d.cut(ob, s3d.at(cutter, on=frames, rx=90))
