import math

import sand3d as s3d


def sliding_panel_alone():
    b0 = sliding_panel_body()
    return s3d.assembly("sliding_panel_alone", b0)


def sliding_panel_body():
    return s3d.group(
        "sliding_panel_body",
        s3d.transform(sliding_panel("sliding_panel"), x=0, y=0, z=279.4, rx=0, ry=0, rz=0),
    )


def sliding_panel(name, w=1143, d=203.2, h=558.8, shaft_d=99.92, shaft_l=101.6):
    plate = s3d.at(s3d.extrude("plate", s3d.rect(w, d / 2), h, both=True), y=d / 4)
    boss = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=-d / 4)
    return s3d.join(plate, boss)
