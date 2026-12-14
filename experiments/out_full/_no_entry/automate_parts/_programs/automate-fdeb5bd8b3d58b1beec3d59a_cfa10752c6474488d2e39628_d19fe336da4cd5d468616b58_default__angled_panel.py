import math

import sand3d as s3d


def angled_panel_alone():
    b0 = angled_panel_body()
    return s3d.assembly("angled_panel_alone", b0)


def angled_panel_body():
    return s3d.group(
        "angled_panel_body",
        s3d.transform(angled_panel("angled_panel"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def angled_panel(name, w=209.31, d=215.61, t=25.4):
    half_width = w / 2
    half_depth = d / 2
    inset = d * 0.26 / 0.97
    top_width = half_width - inset
    profile = s3d.poly(
        [
            (-half_width, -half_depth),
            (half_width, -half_depth),
            (top_width, half_depth),
            (-top_width, half_depth),
        ]
    )
    return s3d.extrude(name, profile, t, both=True)
