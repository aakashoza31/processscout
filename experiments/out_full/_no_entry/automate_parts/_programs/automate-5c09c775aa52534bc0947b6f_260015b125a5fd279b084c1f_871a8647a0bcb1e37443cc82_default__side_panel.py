import math

import sand3d as s3d


def side_panel_alone():
    b0 = side_panel_body()
    return s3d.assembly("side_panel_alone", b0)


def side_panel_body():
    return s3d.group(
        "side_panel_body",
        s3d.transform(side_panel("side_panel"), x=0, y=0, z=571.5, rx=0, ry=0, rz=0),
    )


def side_panel(name, w=38.1, d=336.55, h=1143):
    panel = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    return panel
