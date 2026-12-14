import math

import sand3d as s3d


def tray_panel_alone():
    b0 = tray_panel_body()
    return s3d.assembly("tray_panel_alone", b0)


def tray_panel_body():
    return s3d.group(
        "tray_panel_body",
        s3d.transform(tray_panel("tray_panel"), x=0, y=0, z=1.27, rx=0, ry=0, rz=0),
    )


def tray_panel(name, w=444.5, d=260.35, t=2.54):
    panel = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    drill_row_pair(panel, w, d, t)
    return panel


def drill_row_pair(panel, w, d, t):
    hole_d = t * 1.25
    x0 = w / 2 - hole_d
    y_pitch = (d - 2 * t) / 9
    pattern = s3d.grid(2, 10, hole_d * 16, y_pitch).move(x=x0 - hole_d * 8)
    s3d.hole(panel, hole_d, on=pattern)
    reflected = s3d.transform(s3d.copy(panel), mirror="x")
    s3d.join(panel, reflected)
