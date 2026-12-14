import math

import sand3d as s3d


def left_side_panel_alone():
    b0 = left_side_panel_body()
    return s3d.assembly("left_side_panel_alone", b0)


def left_side_panel_body():
    return s3d.group(
        "left_side_panel_body",
        s3d.transform(left_side_panel("left_side_panel"), x=0, y=0, z=419.1, rx=0, ry=0, rz=0),
    )


def left_side_panel(name, thickness=12.7, width=1117.6, height=838.2):
    panel = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    return panel
