import math

import sand3d as s3d


def top_bottom_panel_alone():
    b0 = top_bottom_panel_body()
    return s3d.assembly("top_bottom_panel_alone", b0)


def top_bottom_panel_body():
    return s3d.group(
        "top_bottom_panel_body",
        s3d.transform(top_bottom_panel("top_bottom_panel"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def top_bottom_panel(name, width=100, depth=70, thickness=3.18, bore_d=4.15):
    panel = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(panel, bore_d)
    return panel
