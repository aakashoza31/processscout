import math

import sand3d as s3d


def button_panel_alone():
    b0 = button_panel_body()
    return s3d.assembly("button_panel_alone", b0)


def button_panel_body():
    return s3d.group(
        "button_panel_body",
        s3d.transform(button_panel("button_panel"), x=0, y=0, z=5.08, rx=0, ry=0, rz=0),
    )


def button_panel(name, w=33.33, l=66.83, h=10.16):
    rim = w / 16
    recess_depth = h / 20
    base = s3d.extrude(name, s3d.rect(w, l, r=w / 25), h, both=True)
    s3d.fillet(base, w / 100, edges="top bottom")
    cavity = s3d.extrude("panel recess", s3d.rect(w - 2 * rim, l - 2 * rim), recess_depth)
    cavity = s3d.at(cavity, z=h / 2 - recess_depth)
    s3d.cut(base, cavity)
    return base
