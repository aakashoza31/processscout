import math

import sand3d as s3d


def left_hinged_panel_alone():
    b0 = left_hinged_panel_body()
    return s3d.assembly("left_hinged_panel_alone", b0)


def left_hinged_panel_body():
    return s3d.group(
        "left_hinged_panel_body",
        s3d.transform(left_hinged_panel("left_hinged_panel"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def left_hinged_panel(name, w=345, h=380, t=8, web=50, opening=260, tip=60):
    x = w / 2
    y = h / 2
    inner_x = x - web
    mouth_y = opening / 2
    tip_y = tip / 2
    outline = s3d.poly(
        [
            (-x, y),
            (x, y),
            (x, -y),
            (-x, -y),
            (-x, -mouth_y),
            (inner_x, -tip_y),
            (inner_x, tip_y),
            (-x, mouth_y),
        ]
    )
    panel = s3d.extrude(name, outline, t, both=True)
    return panel
