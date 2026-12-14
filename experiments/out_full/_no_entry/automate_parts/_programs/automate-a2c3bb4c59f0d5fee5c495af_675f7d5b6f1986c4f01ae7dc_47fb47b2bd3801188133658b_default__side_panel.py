import math

import sand3d as s3d


def side_panel_alone():
    b0 = side_panel_body()
    return s3d.assembly("side_panel_alone", b0)


def side_panel_body():
    return s3d.group(
        "side_panel_body",
        s3d.transform(side_panel("side_panel"), x=0, y=0, z=53, rx=0, ry=0, rz=0),
    )


def side_panel(name, t=3.18, w=69.99, h=106, hole_d=4.05):
    body = s3d.extrude(name, s3d.rect(t, w), h - 6, both=True)
    tab_w = w / 7
    tab_h = 3
    profile = s3d.rect(t, tab_w)
    top = s3d.at(
        s3d.extrude("top_tab", profile, tab_h), on=s3d.grid(1, 3, 0, w / 3.5).move(z=(h - 6) / 2)
    )
    bottom = s3d.at(
        s3d.extrude("bottom_tab", profile, tab_h),
        on=s3d.grid(1, 3, 0, w / 3.5).move(z=-(h - 6) / 2 - tab_h),
    )
    s3d.join(body, top, bottom)
    s3d.hole(body, hole_d, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0)), depth=t)
    return body
