import math

import sand3d as s3d


def slatted_vent_grille_alone():
    b0 = slatted_vent_grille_body()
    return s3d.assembly("slatted_vent_grille_alone", b0)


def slatted_vent_grille_body():
    return s3d.group(
        "slatted_vent_grille_body",
        s3d.transform(
            slatted_vent_grille("slatted_vent_grille"), x=0, y=0, z=107.95, rx=0, ry=0, rz=0
        ),
    )


def slatted_vent_grille(name, width=577.85, thickness=6.35, height=215.9):
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    cutter = s3d.extrude("opening", s3d.rect(width / 16, height / 24), thickness + 2, both=True)
    cutters = s3d.at(cutter, on=s3d.grid(10, 9, width * 0.092, height * 0.055))
    s3d.cut(plate, cutters)
    return s3d.at(plate, rx=90)
