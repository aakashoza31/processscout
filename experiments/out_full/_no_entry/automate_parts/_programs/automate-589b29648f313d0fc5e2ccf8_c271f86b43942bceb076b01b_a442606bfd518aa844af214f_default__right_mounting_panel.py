import math

import sand3d as s3d


def right_mounting_panel_alone():
    b0 = right_mounting_panel_body()
    return s3d.assembly("right_mounting_panel_alone", b0)


def right_mounting_panel_body():
    return s3d.group(
        "right_mounting_panel_body",
        s3d.transform(
            right_mounting_panel("right_mounting_panel"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0
        ),
    )


def right_mounting_panel(name, w=119.05, h=193, t=5):
    inset = w * 0.23
    end = 8
    profile = s3d.poly(
        [
            (-w / 2 + inset, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2),
            (-w / 2 + inset, h / 2),
            (-w / 2 + inset, h / 2 - end),
            (-w / 2, h / 2 - end),
            (-w / 2, -h / 2 + end),
            (-w / 2 + inset, -h / 2 + end),
        ]
    )
    panel = s3d.extrude(name, profile, t, both=True)
    d = 4
    holes = [
        (-44.5, 28),
        (35.5, 28),
        (49.5, 19),
        (-44.5, -37),
        (35.5, -37),
        (49.5, -27),
        (49.5, 70),
        (49.5, -78),
    ]
    for x, y in holes:
        s3d.hole(panel, d, on=(x, y))
    return panel
