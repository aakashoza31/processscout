import math

import sand3d as s3d


def triangular_panel_alone():
    b0 = triangular_panel_body()
    return s3d.assembly("triangular_panel_alone", b0)


def triangular_panel_body():
    return s3d.group(
        "triangular_panel_body",
        s3d.transform(triangular_panel("triangular_panel"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def triangular_panel(name, w=1164.95, h=865.8, t=38.1, rail=50.8, apex_x=-63.5, rise=88.9):
    outline = s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2 + rise), (apex_x, h / 2)])
    panel = s3d.extrude(name, outline, t, both=True)
    return open_panel(panel, outline, rail, t)


def open_panel(panel, outline, rail, t):
    opening = s3d.extrude("opening", s3d.offset(outline, -rail), t * 2, both=True)
    return s3d.cut(panel, opening)
