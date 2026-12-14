import math

import sand3d as s3d


def right_angle_panel_alone():
    b0 = right_angle_panel_body()
    return s3d.assembly("right_angle_panel_alone", b0)


def right_angle_panel_body():
    return s3d.group(
        "right_angle_panel_body",
        s3d.transform(right_angle_panel("right_angle_panel"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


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
    drill = s3d.at(
        s3d.cylinder("drill", broad, broad), x=-half + 12, y=(y_inner + y_outer) / 2, z=0, rx=90
    )
    s3d.cut(panel, drill)
    return panel
