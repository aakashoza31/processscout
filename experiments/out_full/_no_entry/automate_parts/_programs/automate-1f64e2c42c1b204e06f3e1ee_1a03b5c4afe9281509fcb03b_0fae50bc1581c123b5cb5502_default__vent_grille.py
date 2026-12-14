import math

import sand3d as s3d


def vent_grille_alone():
    b0 = vent_grille_body()
    return s3d.assembly("vent_grille_alone", b0)


def vent_grille_body():
    return s3d.group(
        "vent_grille_body",
        s3d.transform(vent_grille("vent_grille"), x=0, y=0, z=19.5, rx=0, ry=0, rz=0),
    )


def vent_grille(
    name,
    w=39,
    h=39,
    t=4,
    corner_r=4,
    hole_d=2.6,
    boss_d=4,
    mounting_pitch=31,
    slot_length=26,
    slot_width=2,
    slot_pitch=4,
    slot_count=7,
    opening_width=14,
    opening_bottom=14.2,
    opening_top=17.5,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=corner_r), t / 2), z=-t / 2)
    plate = add_bosses(plate, boss_d, t / 2, mounting_pitch)
    plate = cut_vents(plate, slot_count, slot_pitch, slot_length, slot_width)
    plate = cut_opening(
        plate, opening_width, opening_top - opening_bottom, (opening_top + opening_bottom) / 2
    )
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, mounting_pitch, mounting_pitch))
    return s3d.at(plate, rx=90, y=t / 2, z=0)


def add_bosses(plate, diameter, depth, pitch):
    bosses = s3d.at(s3d.cylinder("mounting_boss", diameter, depth), on=s3d.grid(2, 2, pitch, pitch))
    return s3d.join(plate, bosses)


def cut_vents(plate, count, pitch, length, width):
    frames = s3d.grid(count, 1, pitch)
    tool = s3d.at(s3d.extrude("vent", s3d.slot(length, width), width * 2, both=True), rz=90)
    return s3d.cut(plate, s3d.at(tool, on=frames))


def cut_opening(plate, width, height, centre):
    return s3d.pocket(plate, s3d.rect(width, height), on=s3d.Frame((0, centre, 0)))
