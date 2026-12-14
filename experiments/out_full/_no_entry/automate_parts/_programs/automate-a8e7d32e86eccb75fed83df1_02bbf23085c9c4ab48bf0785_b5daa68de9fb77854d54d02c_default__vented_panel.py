import math

import sand3d as s3d


def vented_panel_alone():
    b0 = vented_panel_body()
    return s3d.assembly("vented_panel_alone", b0)


def vented_panel_body():
    return s3d.group(
        "vented_panel_body",
        s3d.transform(vented_panel("vented_panel"), x=0, y=0, z=360.9, rx=0, ry=0, rz=0),
    )


def vented_panel(name, w=618.5, t=5, h=721.8):
    panel = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    s3d.hole(panel, 65, on=s3d.grid(5, 1, w / 5).move(y=-h * 0.35))
    s3d.hole(panel, 65, on=s3d.grid(5, 1, w / 5).move(y=h * 0.35))
    notch = s3d.extrude("notch", s3d.rect(w / 3, h / 18), t * 2, both=True)
    left = s3d.at(s3d.copy(notch), x=-w / 4, y=-h / 2 + h / 36)
    right = s3d.at(s3d.copy(notch), x=w / 4, y=-h / 2 + h / 36)
    panel = s3d.cut(panel, left, right)
    return s3d.at(panel, rx=90)
