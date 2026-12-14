import math

import sand3d as s3d


def right_side_panel_alone():
    b0 = right_side_panel_body()
    return s3d.assembly("right_side_panel_alone", b0)


def right_side_panel_body():
    return s3d.group(
        "right_side_panel_body",
        s3d.transform(right_side_panel("right_side_panel"), x=0, y=0, z=419.1, rx=0, ry=0, rz=0),
    )


def right_side_panel(name, width=12.7, length=1117.6, height=838.2):
    panel = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    return panel
