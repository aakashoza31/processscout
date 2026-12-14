import math

import sand3d as s3d


def back_panel_alone():
    b0 = back_panel_body()
    return s3d.assembly("back_panel_alone", b0)


def back_panel_body():
    return s3d.group(
        "back_panel_body",
        s3d.transform(back_panel("back_panel"), x=0, y=0, z=457.2, rx=0, ry=0, rz=0),
    )


def back_panel(name, w=1168.4, t=9.53, h=914.4):
    panel = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    return panel
