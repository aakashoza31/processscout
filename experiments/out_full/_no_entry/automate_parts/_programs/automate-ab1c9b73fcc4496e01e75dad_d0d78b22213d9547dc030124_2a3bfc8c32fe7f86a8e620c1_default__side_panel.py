import math

import sand3d as s3d


def side_panel_alone():
    b0 = side_panel_body()
    return s3d.assembly("side_panel_alone", b0)


def side_panel_body():
    return s3d.group(
        "side_panel_body",
        s3d.transform(side_panel("side_panel"), x=0, y=0, z=241.3, rx=0, ry=0, rz=0),
    )


def side_panel(name, thickness=12.7, length=755.65, height=482.6):
    slope = 0.15 / 0.99
    top_mean = height / 2 - slope * length / 4
    top = [
        (-length / 2, top_mean + slope * length / 2),
        (length / 2, top_mean - slope * length / 2),
    ]
    panel = s3d.body(
        name,
        [(-length / 2, thickness), (length / 2, thickness)],
        top,
        [(-length / 2, -height / 2), (length / 2, -height / 2)],
    )
    return panel
