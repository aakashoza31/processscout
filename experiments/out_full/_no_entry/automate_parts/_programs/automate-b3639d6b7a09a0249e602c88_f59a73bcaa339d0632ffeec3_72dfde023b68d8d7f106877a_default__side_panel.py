import math

import sand3d as s3d


def side_panel_alone():
    b0 = side_panel_body()
    return s3d.assembly("side_panel_alone", b0)


def side_panel_body():
    return s3d.group(
        "side_panel_body",
        s3d.transform(side_panel("side_panel"), x=0, y=0, z=24, rx=0, ry=0, rz=0),
    )


def side_panel(name, w=13, t=1.5, h=48):
    top_drop = w * 0.46
    outline = s3d.poly(
        [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2 - top_drop)]
    )
    panel = s3d.extrude(name, outline, t, both=True)
    return s3d.at(panel, rx=90)
