import math

import sand3d as s3d


def mounting_panel_alone():
    b0 = mounting_panel_body()
    return s3d.assembly("mounting_panel_alone", b0)


def mounting_panel_body():
    return s3d.group(
        "mounting_panel_body",
        s3d.transform(mounting_panel("mounting_panel"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def mounting_panel(name, width=200, thickness=3, height=200, bore_d=50):
    panel = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    panel = s3d.at(panel, rx=90)
    s3d.hole(panel, bore_d, on=panel.face("+Y"))
    return panel
