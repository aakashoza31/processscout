import math

import sand3d as s3d


def hole_panel_alone():
    b0 = hole_panel_body()
    return s3d.assembly("hole_panel_alone", b0)


def hole_panel_body():
    return s3d.group(
        "hole_panel_body",
        s3d.transform(hole_panel("hole_panel"), x=0, y=0, z=9.5, rx=0, ry=0, rz=0),
    )


def hole_panel(name, w=400.13, d=137.9, t=19, bore_d=30.67):
    panel = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(panel, bore_d, on=(-179.1, 48.23))
    return panel
