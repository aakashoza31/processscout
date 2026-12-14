import math

import sand3d as s3d


def mounting_panel_alone():
    b0 = mounting_panel_body()
    return s3d.assembly("mounting_panel_alone", b0)


def mounting_panel_body():
    return s3d.group(
        "mounting_panel_body",
        s3d.transform(mounting_panel("mounting_panel"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def mounting_panel(name, thickness=2.54, length=203.2, height=50.8):
    panel = s3d.extrude(name, s3d.rect(thickness, length), height, both=True)
    s3d.hole(panel, 6.35, on=s3d.Frame((0, -76.2, 0), normal=(1, 0, 0), up=(0, 0, 1)))
    return panel
