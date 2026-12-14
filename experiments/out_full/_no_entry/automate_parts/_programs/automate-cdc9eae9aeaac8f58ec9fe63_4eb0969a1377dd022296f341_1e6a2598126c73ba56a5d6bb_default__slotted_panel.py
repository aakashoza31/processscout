import math

import sand3d as s3d


def slotted_panel_alone():
    b0 = slotted_panel_body()
    return s3d.assembly("slotted_panel_alone", b0)


def slotted_panel_body():
    return s3d.group(
        "slotted_panel_body",
        s3d.transform(slotted_panel("slotted_panel"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def slotted_panel(name, w=79.27, d=76, t=5.01, bore=12.7, pitch=38.24, span=47.16):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    slot_length = span + bore
    profile = s3d.slot(slot_length, bore)
    left = s3d.local(plate, x=-17.4, y=-1.245, z=t / 2, rz=90)
    right = s3d.local(plate, x=20.84, y=-1.6, z=t / 2, rz=90)
    s3d.pocket(plate, profile, on=[left, right])
    return plate
