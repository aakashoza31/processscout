import math

import sand3d as s3d


def front_panel_alone():
    b0 = front_panel_body()
    return s3d.assembly("front_panel_alone", b0)


def front_panel_body():
    return s3d.group(
        "front_panel_body",
        s3d.transform(front_panel("front_panel"), x=0, y=0, z=238.92, rx=0, ry=0, rz=0),
    )


def front_panel(name, w=15.08, d=190.5, h=477.84):
    panel = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    slot_span = d * 0.4
    slot_height = h * (12.7 / 477.84)
    slot_z = -h * (105.57 / 477.84)
    tool = s3d.extrude("slot", s3d.rect(slot_height, slot_span), w * 2, both=True)
    tool = s3d.at(tool, ry=90, z=slot_z)
    return s3d.cut(panel, tool)
