import math

import sand3d as s3d


def rear_panel_alone():
    b0 = rear_panel_body()
    return s3d.assembly("rear_panel_alone", b0)


def rear_panel_body():
    return s3d.group(
        "rear_panel_body",
        s3d.transform(rear_panel("rear_panel"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def rear_panel(name, w=50.8, t=3.81, h=63.5, hole_d=6.35, hole_z=-6.35):
    panel = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(panel, hole_d, on=s3d.local(panel, z=hole_z, rx=90))
    return panel
