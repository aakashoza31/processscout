import math

import sand3d as s3d


def right_hinged_panel_alone():
    b0 = right_hinged_panel_body()
    return s3d.assembly("right_hinged_panel_alone", b0)


def right_hinged_panel_body():
    return s3d.group(
        "right_hinged_panel_body",
        s3d.transform(right_hinged_panel("right_hinged_panel"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def right_hinged_panel(name, w=345, d=380, t=8):
    hinge = w * 50 / 345
    neck_x = -w / 2 + hinge
    tip_half = d * 25 / 380
    shoulder = tip_half + (w - hinge) * 0.337
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (neck_x, -d / 2),
            (neck_x, -shoulder),
            (w / 2, -tip_half),
            (w / 2, tip_half),
            (neck_x, shoulder),
            (neck_x, d / 2),
            (-w / 2, d / 2),
        ]
    )
    return s3d.extrude(name, profile, t, both=True)
