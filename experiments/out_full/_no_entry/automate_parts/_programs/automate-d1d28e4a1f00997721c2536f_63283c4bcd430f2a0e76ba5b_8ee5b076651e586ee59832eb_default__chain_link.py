import math

import sand3d as s3d


def chain_link_alone():
    b0 = chain_link_body()
    return s3d.assembly("chain_link_alone", b0)


def chain_link_body():
    return s3d.group(
        "chain_link_body",
        s3d.transform(chain_link("chain_link"), x=0, y=0, z=36.42, rx=0, ry=0, rz=0),
    )


def chain_link(
    name,
    width=38.1,
    depth=74.98,
    height=72.84,
    outer_d=73.15,
    slot_outer=55.04,
    slot_inner=48.69,
    boss_d=25.4,
    drill=6.35,
    tip_drill=4.76,
    cy=-2.96,
    cz=0.16,
):
    t = width / 3
    plate = s3d.at(hooked_plate(name, t, outer_d, slot_outer, slot_inner), rx=90, rz=90, y=cy, z=cz)
    left = s3d.at(s3d.extrude("square lug", s3d.rect(t, t), t, both=True), x=-t, y=cy, z=cz)
    right = s3d.at(
        s3d.extrude("round lug", s3d.circle(boss_d), t, both=True), ry=90, x=t, y=cy, z=cz
    )
    clip = s3d.at(
        s3d.extrude("ear limits", s3d.rect(t, boss_d * 0.75), boss_d, both=True), x=t, y=cy, z=cz
    )
    right = s3d.intersect(right, clip)
    slot = s3d.at(s3d.extrude("fork opening", s3d.rect(t, t), boss_d, both=True), x=t, y=cy, z=cz)
    right = s3d.cut(right, slot)
    plate = s3d.join(plate, left, right)
    plate = cross_drill(plate, t, cy, cz, drill)
    frames = s3d.ring(3, outer_d / 2, on=s3d.Frame((0, cy, cz), normal=(1, 0, 0)), start=-10).turn(
        ry=90
    )
    return s3d.hole(plate, tip_drill, on=frames, depth=(outer_d - slot_inner) / 2)


def hooked_plate(name, t, outer_d, slot_outer, slot_inner):
    ro = outer_d / 2
    ri = slot_inner / 2
    rs = slot_outer / 2
    outline = s3d.poly(
        [
            (0, 0),
            polar(ro, 40),
            s3d.arc((0, 0), ro, 40, -20),
            polar(rs, -20),
            s3d.arc((0, 0), rs, -20, 20),
            s3d.arc(polar((ri + rs) / 2, 20), (rs - ri) / 2, 20, 200),
            s3d.arc((0, 0), ri, 20, -20),
            polar(ro, -80),
        ]
    )
    sectors = s3d.at(s3d.extrude(name, outline, t, both=True), on=s3d.ring(3, 0))
    return s3d.join(sectors[0], sectors[1:])


def polar(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def cross_drill(ob, t, cy, cz, d):
    ob = s3d.hole(ob, d, on=s3d.Frame((-t - d / 10, cy, cz), normal=(0, 1, 0)))
    ob = s3d.hole(ob, d, on=s3d.Frame((-t - d / 10, cy, cz), normal=(0, 0, 1)))
    return s3d.hole(ob, d, on=s3d.Frame((t, cy, cz), normal=(0, 1, 0)))
