import math

import sand3d as s3d


def inner_panel_alone():
    b0 = inner_panel_body()
    return s3d.assembly("inner_panel_alone", b0)


def inner_panel_body():
    return s3d.group(
        "inner_panel_body",
        s3d.transform(inner_panel("inner_panel"), x=0, y=0, z=1.8, rx=0, ry=0, rz=0),
    )


def inner_panel(name, w=61, h=119, t=3.6, corner=9):
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner), t, both=True)
    recess = s3d.extrude("recess", s3d.rect(w - 8, h - 10, r=5), t / 2)
    recess = s3d.at(recess, z=-t / 2)
    plate = s3d.cut(plate, recess)
    return plate
