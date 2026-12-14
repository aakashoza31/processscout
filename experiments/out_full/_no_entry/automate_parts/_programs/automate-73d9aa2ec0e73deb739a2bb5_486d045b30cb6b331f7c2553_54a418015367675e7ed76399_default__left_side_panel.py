import math

import sand3d as s3d


def left_side_panel_alone():
    b0 = left_side_panel_body()
    return s3d.assembly("left_side_panel_alone", b0)


def left_side_panel_body():
    return s3d.group(
        "left_side_panel_body",
        s3d.transform(left_side_panel("left_side_panel"), x=0, y=0, z=1525, rx=0, ry=0, rz=0),
    )


def left_side_panel(name, width=24, depth=580, height=3050):
    panel = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    return panel
