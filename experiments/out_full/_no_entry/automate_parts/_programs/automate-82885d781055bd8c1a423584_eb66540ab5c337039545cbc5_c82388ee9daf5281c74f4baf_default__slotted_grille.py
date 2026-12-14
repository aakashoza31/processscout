import math

import sand3d as s3d


def slotted_grille_alone():
    b0 = slotted_grille_body()
    return s3d.assembly("slotted_grille_alone", b0)


def slotted_grille_body():
    return s3d.group(
        "slotted_grille_body",
        s3d.transform(slotted_grille("slotted_grille"), x=0, y=0, z=5.14, rx=0, ry=0, rz=0),
    )


def slotted_grille(
    name, length=30, width=3, height=10.28, radius=2.5, slot_width=3, inner_pitch=6, outer_pitch=19
):
    shoulder = height / 2 - radius
    web = s3d.at(s3d.extrude(name, s3d.rect(width, 2 * shoulder), length, both=True), rx=90)
    rail = s3d.at(
        s3d.extrude("rail", s3d.circle(2 * radius), length, both=True),
        x=radius - width / 2,
        z=shoulder,
        rx=90,
    )
    twin = s3d.transform(s3d.copy(rail), mirror="z")
    web = s3d.join(web, rail, twin)
    clip = s3d.extrude("envelope", s3d.rect(width, length), height, both=True)
    web = s3d.intersect(web, clip)
    cut_slots(web, width, slot_width, 2 * shoulder, inner_pitch)
    cut_slots(web, width, slot_width, 2 * shoulder, outer_pitch)
    return web


def cut_slots(ob, thickness, slot_width, slot_height, pitch):
    face = s3d.Frame((thickness / 2, 0, 0), normal=(1, 0, 0))
    s3d.pocket(
        ob, s3d.rect(slot_width, slot_height), depth=thickness, on=s3d.grid(2, px=pitch, on=face)
    )
