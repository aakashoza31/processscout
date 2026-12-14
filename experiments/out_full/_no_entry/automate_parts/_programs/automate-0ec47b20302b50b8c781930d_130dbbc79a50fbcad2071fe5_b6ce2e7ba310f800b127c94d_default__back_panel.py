import math

import sand3d as s3d


def back_panel_alone():
    b0 = back_panel_body()
    return s3d.assembly("back_panel_alone", b0)


def back_panel_body():
    return s3d.group(
        "back_panel_body",
        s3d.transform(back_panel("back_panel"), x=0, y=0, z=618.3, rx=0, ry=0, rz=0),
    )


def back_panel(name, w=381, t=5.33, h=1236.6):
    shoulder = h * 0.8
    narrow = w * 0.8
    edge = narrow - w / 2
    profile = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, shoulder - h / 2),
            (edge, shoulder - h / 2),
            (edge, h / 2),
            (-w / 2, h / 2),
        ]
    )
    panel = s3d.at(s3d.extrude(name, profile, t, both=True), rx=90)
    hole_d = 5
    face = panel.face("+Y")
    s3d.hole(panel, hole_d, on=face.move(x=-edge / 2, y=h * 0.45), depth=t * 2)
    return panel
