import math

import sand3d as s3d


def pensilebagno_godmorgon_1anta_l14w30h96_struttura_alone():
    b0 = pensilebagno_godmorgon_1anta_l14w30h96_struttura_body()
    return s3d.assembly("pensilebagno_godmorgon_1anta_l14w30h96_struttura_alone", b0)


def pensilebagno_godmorgon_1anta_l14w30h96_struttura_body():
    return s3d.group(
        "pensilebagno_godmorgon_1anta_l14w30h96_struttura_body",
        s3d.transform(
            pensilebagno_godmorgon_1anta_l14w30h96_struttura(
                "pensilebagno_godmorgon_1anta_l14w30h96_struttura"
            ),
            x=0,
            y=0,
            z=48,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def pensilebagno_godmorgon_1anta_l14w30h96_struttura(
    name, w=30, d=13, h=96, side_t=1, back_t=2, cap_t=1.25, shelf_t=0.5, shelf_pitch=23.5
):
    back = s3d.at(s3d.extrude(name, s3d.rect(w, back_t), h, both=True), y=(d - back_t) / 2)
    side = s3d.at(s3d.extrude("side", s3d.rect(side_t, d), h, both=True), x=(w - side_t) / 2)
    other_side = s3d.transform(s3d.copy(side), mirror="x")
    cap = s3d.at(
        s3d.extrude("cap", s3d.rect(w - 2 * side_t, d - back_t), cap_t, both=True),
        y=-back_t / 2,
        z=(h - cap_t) / 2,
    )
    other_cap = s3d.transform(s3d.copy(cap), mirror="z")
    shelves = shelf_pattern(w - 2 * side_t, d - back_t, shelf_t, shelf_pitch, back_t)
    return s3d.join(back, side, other_side, cap, other_cap, shelves)


def shelf_pattern(width, depth, thickness, pitch, back_thickness):
    shelf = s3d.extrude("shelf", s3d.rect(width, thickness), depth, both=True)
    plane = s3d.Frame((0, -back_thickness / 2, 0), normal=(0, -1, 0))
    return s3d.at(shelf, on=s3d.grid(1, 3, 0, pitch, on=plane))
