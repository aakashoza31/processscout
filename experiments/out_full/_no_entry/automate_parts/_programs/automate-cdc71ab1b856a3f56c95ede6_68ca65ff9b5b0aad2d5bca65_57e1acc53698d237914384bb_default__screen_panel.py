import math

import sand3d as s3d


def screen_panel_alone():
    b0 = screen_panel_body()
    return s3d.assembly("screen_panel_alone", b0)


def screen_panel_body():
    return s3d.group(
        "screen_panel_body",
        s3d.transform(screen_panel("screen_panel"), x=0, y=0, z=1200, rx=0, ry=0, rz=0),
    )


def screen_panel(name, w=1200, t=18, h=2400):
    panel = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    face = panel.face("+Y")
    s3d.hole(panel, 1.5, on=s3d.grid(6, 12, w / 7, h / 13, on=face))
    return panel
