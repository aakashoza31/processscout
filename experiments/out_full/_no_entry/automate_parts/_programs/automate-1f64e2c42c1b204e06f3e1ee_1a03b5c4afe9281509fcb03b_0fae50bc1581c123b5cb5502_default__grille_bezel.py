import math

import sand3d as s3d


def grille_bezel_alone():
    b0 = grille_bezel_body()
    return s3d.assembly("grille_bezel_alone", b0)


def grille_bezel_body():
    return s3d.group(
        "grille_bezel_body",
        s3d.transform(grille_bezel("grille_bezel"), x=0, y=0, z=19.5, rx=0, ry=0, rz=0),
    )


def grille_bezel(
    name,
    w=39,
    depth=7.4,
    h=39,
    corner=4,
    wall=1.2,
    front=2,
    opening=23.4,
    opening_r=2.7,
    opening_z=1,
    boss_d=4,
    bore_d=1.75,
    boss_length=2,
):
    bezel = s3d.extrude(name, s3d.rect(w, h, r=corner), depth, both=True)
    bezel = s3d.at(bezel, rx=90)
    rear = s3d.Frame((0, -depth / 2, 0), normal=(0, -1, 0))
    s3d.pocket(
        bezel, s3d.rect(w - 2 * wall, h - 2 * wall, r=corner - wall), depth=depth - front, on=rear
    )
    face = s3d.Frame((0, depth / 2, opening_z), normal=(0, 1, 0))
    s3d.pocket(bezel, s3d.rect(opening, opening, r=opening_r), depth=front, on=face)
    add_bosses(
        bezel, w - 2 * corner, h - 2 * corner, depth / 2 - front, boss_d, bore_d, boss_length
    )
    return bezel


def add_bosses(bezel, px, pz, front_back, diameter, bore, length):
    frame = s3d.Frame((0, front_back, 0), normal=(0, -1, 0))
    mounts = s3d.grid(2, 2, px, pz, on=frame)
    boss = s3d.at(s3d.cylinder("mount", diameter, length), on=mounts)
    s3d.join(bezel, boss)
    s3d.hole(
        bezel,
        bore,
        depth=length + 1,
        on=s3d.grid(2, 2, px, pz, on=s3d.Frame((0, front_back - length, 0), normal=(0, -1, 0))),
    )
