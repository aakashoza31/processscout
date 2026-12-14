import math

import sand3d as s3d


def fixed_grille_alone():
    b0 = fixed_grille_body()
    return s3d.assembly("fixed_grille_alone", b0)


def fixed_grille_body():
    return s3d.group(
        "fixed_grille_body",
        s3d.transform(fixed_grille("fixed_grille"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def fixed_grille(name, w=177.8, t=1.78, h=63.5):
    pitch = 13.8
    count = 11
    slot_w = pitch / 2
    slot_h = h - pitch / 2
    first = -w / 2 + 33.63
    centers = s3d.grid(count, 1, pitch).move(x=first + (count - 1) * pitch / 2)
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    openings = s3d.at(s3d.extrude("slot", s3d.rect(slot_w, slot_h), t * 2, both=True), on=centers)
    s3d.cut(plate, openings)
    return s3d.at(plate, rx=90)
