import math

import sand3d as s3d


def router_tabletop_alone():
    b0 = router_tabletop_body()
    return s3d.assembly("router_tabletop_alone", b0)


def router_tabletop_body():
    return s3d.group(
        "router_tabletop_body",
        s3d.transform(router_tabletop("router_tabletop"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def router_tabletop(name, w=100, d=150, t=4, notch_w=60, notch_depth=5, slot_l=28, slot_w=2):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    notch = s3d.extrude("notch", s3d.rect(notch_w, notch_depth), t + 2, both=True)
    notch = s3d.at(notch, y=-d / 2 + notch_depth / 2)
    s3d.cut(plate, notch)
    slot = s3d.extrude("slot", s3d.slot(slot_l, slot_w), t + 2, both=True)
    slot = s3d.at(slot, y=-d / 2 + 29)
    s3d.cut(plate, slot)
    return plate
