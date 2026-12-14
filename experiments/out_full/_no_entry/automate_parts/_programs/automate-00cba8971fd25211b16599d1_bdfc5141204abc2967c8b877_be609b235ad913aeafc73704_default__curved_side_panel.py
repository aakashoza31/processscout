import math

import sand3d as s3d


def curved_side_panel_alone():
    b0 = curved_side_panel_body()
    return s3d.assembly("curved_side_panel_alone", b0)


def curved_side_panel_body():
    return s3d.group(
        "curved_side_panel_body",
        s3d.transform(curved_side_panel("curved_side_panel"), x=0, y=0, z=258, rx=0, ry=0, rz=0),
    )


def curved_side_panel(
    name, thickness=5, width=500, height=516, slot_outer=460, slot_inner=450, slot_angle=70
):
    foot = height - width
    outline = s3d.poly(
        [
            (0, -foot),
            (width, -foot),
            (width, 0),
            s3d.arc(center=(0, 0), r=width, start=0, end=90),
            (0, -foot),
        ]
    )
    panel = s3d.extrude(name, outline, thickness, both=True)
    panel = curved_slot(panel, slot_inner, slot_outer, slot_angle)
    return s3d.at(panel, rx=90, rz=90, y=-width / 2, z=foot - height / 2)


def curved_slot(panel, inner, outer, angle):
    path = s3d.arc(
        center=(0, 0), r=(inner + outer) / 2, start=(90 - angle) / 2, end=(90 + angle) / 2
    )
    return s3d.pocket(panel, s3d.stroke(path, outer - inner))
