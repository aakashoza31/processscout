import math

import sand3d as s3d


def panel_leaf_alone():
    b0 = panel_leaf_body()
    return s3d.assembly("panel_leaf_alone", b0)


def panel_leaf_body():
    return s3d.group(
        "panel_leaf_body",
        s3d.transform(panel_leaf("panel_leaf"), x=0, y=0, z=303.5, rx=0, ry=0, rz=0),
    )


def panel_leaf(name, width=900, thickness=5.5, height=607):
    notch_depth = width / 32
    notch_height = height / 16
    notch_z = height / 4
    bevel = thickness / 2
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (width / 2, notch_z - notch_height / 2 - bevel),
            (width / 2 - bevel, notch_z - notch_height / 2),
            (width / 2 - notch_depth, notch_z - notch_height / 2),
            (width / 2 - notch_depth, notch_z + notch_height / 2),
            (width / 2 - bevel, notch_z + notch_height / 2),
            (width / 2, notch_z + notch_height / 2 + bevel),
            (width / 2, height / 2),
            (-width / 2, height / 2),
        ]
    )
    panel = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(panel, rx=90)
