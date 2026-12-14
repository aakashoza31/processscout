import math

import sand3d as s3d


def round_plunger_alone():
    b0 = round_plunger_body()
    return s3d.assembly("round_plunger_alone", b0)


def round_plunger_body():
    return s3d.group(
        "round_plunger_body",
        s3d.transform(round_plunger("round_plunger"), x=0, y=0, z=2.2, rx=0, ry=0, rz=0),
    )


def round_plunger(name, d=8.8, shaft_d=7.8, flange_h=1, height=4.4, rim=0.3):
    flange = s3d.at(
        s3d.extrude("flange", s3d.circle(d), flange_h, both=True), z=-height / 2 + flange_h / 2
    )
    stem_h = height - flange_h
    stem = s3d.at(
        s3d.extrude("stem", s3d.circle(shaft_d), stem_h, both=True),
        z=-height / 2 + flange_h + stem_h / 2,
    )
    plunger = s3d.join(flange, stem)
    s3d.fillet(plunger, rim, edges="top")
    return plunger
