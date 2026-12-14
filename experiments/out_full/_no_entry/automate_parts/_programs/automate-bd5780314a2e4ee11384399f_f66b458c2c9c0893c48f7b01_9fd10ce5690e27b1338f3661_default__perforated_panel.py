import math

import sand3d as s3d


def perforated_panel_alone():
    b0 = perforated_panel_body()
    return s3d.assembly("perforated_panel_alone", b0)


def perforated_panel_body():
    return s3d.group(
        "perforated_panel_body",
        s3d.transform(perforated_panel("perforated_panel"), x=0, y=0, z=152.4, rx=0, ry=0, rz=0),
    )


def perforated_panel(name, width=304.8, thickness=3.175, bore_d=115.74):
    panel = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    s3d.hole(panel, bore_d)
    return s3d.at(panel, rx=90)
