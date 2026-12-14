import math

import sand3d as s3d


def slotted_rotary_disc_alone():
    b0 = slotted_rotary_disc_body()
    return s3d.assembly("slotted_rotary_disc_alone", b0)


def slotted_rotary_disc_body():
    return s3d.group(
        "slotted_rotary_disc_body",
        s3d.transform(
            slotted_rotary_disc("slotted_rotary_disc"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0
        ),
    )


def slotted_rotary_disc(
    name, d=254, thickness=50.8, bore_d=25.4, slot_w=20.32, slot_l=76.2, slot_offset=63.5
):
    disc = s3d.extrude(name, s3d.circle(d), thickness, both=True)
    s3d.hole(disc, bore_d)
    slot_tool = s3d.extrude("slot_tool", s3d.rect(slot_w, slot_l), thickness, both=True)
    upper = s3d.at(s3d.copy(slot_tool), y=slot_offset)
    lower = s3d.transform(s3d.copy(upper), mirror="y")
    s3d.cut(disc, upper, lower)
    return disc
