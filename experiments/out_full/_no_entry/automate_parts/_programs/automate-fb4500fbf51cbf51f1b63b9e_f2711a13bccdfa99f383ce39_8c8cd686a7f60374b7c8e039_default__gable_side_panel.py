import math

import sand3d as s3d


def gable_side_panel_alone():
    b0 = gable_side_panel_body()
    return s3d.assembly("gable_side_panel_alone", b0)


def gable_side_panel_body():
    return s3d.group(
        "gable_side_panel_body",
        s3d.transform(gable_side_panel("gable_side_panel"), x=0, y=0, z=457.2, rx=0, ry=0, rz=0),
    )


def gable_side_panel(name, w=711.2, t=9.525, h=914.4):
    rise = w * 0.39 / 0.92
    top_left = h / 2 - rise
    bore = 2 * math.sqrt(47.5 / math.pi)
    outline = s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, top_left)])
    panel = s3d.extrude(name, outline, t, both=True)
    s3d.transform(panel, rx=90)
    s3d.hole(panel, bore, on=panel.face("+Y"))
    return panel
