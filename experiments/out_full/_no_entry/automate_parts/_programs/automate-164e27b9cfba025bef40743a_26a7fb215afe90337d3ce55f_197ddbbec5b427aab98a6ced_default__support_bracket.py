import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=24.5, rx=0, ry=0, rz=0),
    )


def support_bracket(name, w=252, d=136, h=49, t=1, rear_y=58, notch_z=12.61, hole_d=5):
    panel = s3d.at(
        s3d.extrude(name, s3d.rect(w - 2 * t, rear_y + d / 2 - 2 * t), t, both=True),
        y=(rear_y - d / 2) / 2,
    )
    front = s3d.at(s3d.extrude("front", s3d.rect(w, t), h / 2), y=-d / 2 + t / 2, z=-h / 2)
    bridge = s3d.at(s3d.extrude("front_bend", s3d.rect(w, 2 * t), t), y=-d / 2 + t, z=-t / 2)
    left = end_return("left", d=rear_y + d / 2 - t, height=h / 2, t=t, slot_length=64)
    left = s3d.at(left, x=-w / 2, y=(-d / 2 + rear_y) / 2)
    right = s3d.at(
        s3d.extrude("right", s3d.rect(t, rear_y + d / 2), h / 2),
        x=w / 2 - t / 2,
        y=(rear_y - d / 2) / 2,
        z=-h / 2,
    )
    outline = s3d.poly(
        [
            (-w / 2, 0),
            (w / 2, 0),
            (w / 2, h / 2),
            (30, h / 2),
            (8, notch_z),
            (-48, notch_z),
            (-62, h / 2),
            (-w / 2, h / 2),
        ]
    )
    rear = s3d.at(s3d.extrude("rear", outline, t), rx=90, y=rear_y + t)
    rear_bridge = s3d.at(s3d.extrude("rear_bend", s3d.rect(w, 2 * t), t), y=rear_y, z=-t / 2)
    lip = s3d.at(
        s3d.extrude("lip", s3d.rect(56, d / 2 - rear_y), t),
        x=-20,
        y=(rear_y + d / 2) / 2,
        z=notch_z,
    )
    part = s3d.join(panel, front, bridge, left, right, rear, rear_bridge, lip)
    panel_holes(part, hole_d)
    s3d.hole(part, 14, on=s3d.Frame((-92, rear_y + t, h / 4), normal=(0, 1, 0)), depth=2 * t)
    s3d.pocket(
        part,
        s3d.rect(76, 5),
        depth=3 * t,
        on=s3d.Frame((48, -d / 2, -16), normal=(0, -1, 0), up=(0, 0, 1)),
    )
    return part


def end_return(name, d, height, t, slot_length):
    ob = s3d.extrude(name, s3d.rect(d, height), t)
    s3d.pocket(ob, s3d.rect(slot_length, 5), on=ob.face("top").move(y=-4), depth=t)
    return s3d.at(ob, rx=90, rz=90, z=height / 2)


def panel_holes(ob, d):
    s3d.hole(ob, d, on=s3d.grid(1, 2, 0, 50, on=s3d.Frame((61, -7, 0))))
    s3d.hole(ob, d, on=(-67, 5))
