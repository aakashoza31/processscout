import math

import sand3d as s3d


def side_panel_alone():
    b0 = side_panel_body()
    return s3d.assembly("side_panel_alone", b0)


def side_panel_body():
    return s3d.group(
        "side_panel_body",
        s3d.transform(side_panel("side_panel"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def side_panel(name, width=203.2, depth=127, thickness=19.05, bore_d=12.7, recess=6.35):
    panel = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(panel, bore_d, on=[(-width * 0.3125, -depth / 2), (width * 0.3125, -depth / 2)])
    notch = s3d.extrude("edge_recess", s3d.rect(width * 0.625, recess), thickness, both=True)
    notch = s3d.at(notch, y=-depth / 2 + recess / 2)
    s3d.cut(panel, notch)
    return panel
