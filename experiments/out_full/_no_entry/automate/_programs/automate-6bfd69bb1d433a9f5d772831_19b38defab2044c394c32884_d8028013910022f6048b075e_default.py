import math
import sand3d as s3d


def adjustable_u_bracket():
    fixed_side = fixed_side_body()
    sliding_side = bracket_side(fixed_side, "sliding_side", x=-0.42, y=158.79, z=101.6, ry=90)
    return s3d.assembly(
        "adjustable_u_bracket", fixed_side, sliding_side, fixed_side=fixed_side, sliding_side=sliding_side
    )


def bracket_side(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_side = s3d.at(sliding_side_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_side, frame, kind="prismatic", range=(0, 18.3))
    return sliding_side


def fixed_side_body():
    right_angle_panel_1 = right_angle_panel("right_angle_panel_1")
    right_angle_panel_1 = s3d.transform(right_angle_panel_1, x=9.1, y=0.04, z=50.8)
    return s3d.group("fixed_side", right_angle_panel_1)


def sliding_side_body(name):
    piece = right_angle_panel(f"{name}_piece")
    piece = s3d.transform(piece, x=50.8, y=-158.75, z=-8.75, rx=-90, rz=90)
    return s3d.group(name, piece)


def right_angle_panel(name, width=330.2, height=101.6, broad=12.7, narrow=6.35):
    half = width / 2
    x_inner = half - narrow
    y_outer = half - broad / 2
    y_inner = y_outer - broad
    outline = s3d.poly(
        [
            (-half, y_inner),
            (x_inner, y_inner),
            (x_inner, -half),
            (half, -half),
            (half, half),
            (x_inner, half),
            (x_inner, y_outer),
            (-half, y_outer),
        ]
    )
    panel = s3d.extrude(name, outline, height, both=True)
    s3d.hole(panel, 14, on=s3d.local(panel, x=-half + 12, y=(y_inner + y_outer) / 2, z=0), depth=broad)
    return panel
