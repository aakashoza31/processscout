import math

import sand3d as s3d


def display_panel_alone():
    b0 = display_panel_body()
    return s3d.assembly("display_panel_alone", b0)


def display_panel_body():
    return s3d.group(
        "display_panel_body",
        s3d.transform(display_panel("display_panel"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def display_panel(name, w=85, d=45, t=5):
    panel = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    cut_panel_bore(panel)
    return panel


def cut_panel_bore(panel, bore_d=36):
    bore = s3d.at(s3d.cylinder("bore", bore_d, 30), x=0, y=15.75, z=-18.5, ry=90)
    s3d.cut(panel, bore)
