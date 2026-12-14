import math

import sand3d as s3d


def front_panel_alone():
    b0 = front_panel_body()
    return s3d.assembly("front_panel_alone", b0)


def front_panel_body():
    return s3d.group(
        "front_panel_body",
        s3d.transform(front_panel("front_panel"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def front_panel(name, width=76.2, thickness=19.05, height=76.2, bore_d=25.4):
    panel = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    panel = s3d.at(panel, rx=90)
    s3d.hole(panel, bore_d, on=s3d.bbox(panel, "+Y"))
    return panel
