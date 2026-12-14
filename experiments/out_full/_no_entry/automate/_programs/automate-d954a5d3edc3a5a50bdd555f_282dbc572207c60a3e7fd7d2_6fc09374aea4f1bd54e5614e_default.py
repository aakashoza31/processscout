import sand3d as s3d
import math


def folding_panel():
    fixed_leaf = fixed_leaf_body()
    hinged_leaf = leaf(fixed_leaf, "hinged_leaf", x=0.05, y=-2.76, z=303.5)
    return s3d.assembly("folding_panel", fixed_leaf, hinged_leaf)


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_leaf = s3d.at(hinged_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_leaf, frame, kind="continuous")
    return hinged_leaf


def fixed_leaf_body():
    panel_leaf_1 = s3d.transform(panel_leaf("panel_leaf_1"), x=450.05, y=-0.01, z=303.5, rx=0, ry=0, rz=0)
    return s3d.group("fixed_leaf", panel_leaf_1)


def hinged_leaf_body(name):
    piece = s3d.transform(panel_leaf(f"{name}_piece"), x=-450, y=2.75, z=0, rx=0, ry=0, rz=180)
    return s3d.group(name, piece)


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
