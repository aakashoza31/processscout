import math

import sand3d as s3d


def long_slide_panel_alone():
    b0 = long_slide_panel_body()
    return s3d.assembly("long_slide_panel_alone", b0)


def long_slide_panel_body():
    return s3d.group(
        "long_slide_panel_body",
        s3d.transform(long_slide_panel("long_slide_panel"), x=0, y=0, z=115, rx=0, ry=0, rz=0),
    )


def long_slide_panel(name, w=180, t=20, h=230):
    step = w - 20
    half_t = t / 2
    lower = s3d.at(s3d.extrude("lower", s3d.rect(step, half_t), h, both=True), y=-half_t / 2)
    upper = s3d.at(s3d.extrude("upper", s3d.rect(w, half_t), h, both=True), y=half_t / 2)
    s3d.join(lower, upper)
    return lower
