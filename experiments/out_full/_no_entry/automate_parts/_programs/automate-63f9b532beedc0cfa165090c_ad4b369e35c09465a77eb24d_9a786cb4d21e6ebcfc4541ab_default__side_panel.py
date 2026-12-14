import math

import sand3d as s3d


def side_panel_alone():
    b0 = side_panel_body()
    return s3d.assembly("side_panel_alone", b0)


def side_panel_body():
    return s3d.group(
        "side_panel_body",
        s3d.transform(side_panel("side_panel"), x=0, y=0, z=200, rx=0, ry=0, rz=0),
    )


def side_panel(name, thickness=9, width=330, height=400):
    panel = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    half_w = width / 2
    half_h = height / 2
    rise = width * 0.08
    top_mid = half_h - rise / 2
    # In the rotated profile, horizontal coordinate maps to negative Z and vertical to Y.
    edge_l = -top_mid + rise / 2
    edge_r = -top_mid - rise / 2
    profile = s3d.poly(
        [(-half_h - 20, -half_w), (edge_l, -half_w), (edge_r, half_w), (-half_h - 20, half_w)]
    )
    tool = s3d.extrude("slope_tool", profile, thickness + 2, both=True)
    tool = s3d.at(tool, ry=90)
    s3d.cut(panel, tool)
    return panel
