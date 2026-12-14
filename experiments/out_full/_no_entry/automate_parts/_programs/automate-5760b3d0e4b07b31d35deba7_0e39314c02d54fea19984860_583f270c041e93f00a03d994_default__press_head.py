import math

import sand3d as s3d


def press_head_alone():
    b0 = press_head_body()
    return s3d.assembly("press_head_alone", b0)


def press_head_body():
    return s3d.group(
        "press_head_body",
        s3d.transform(press_head("press_head"), x=0, y=0, z=45, rx=0, ry=0, rz=0),
    )


def press_head(
    name,
    w=50,
    d=50,
    h=90,
    bore_d=51.51,
    throat_w=20.1,
    throat_h=50,
    throat_depth=30.05,
    slot_d=10.2,
    slot_pitch=14,
    slot_z=-3,
    flare=4.09,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cross_bore(body, bore_d, w / 2, -12.89, 6.35, w)
    s3d.hole(body, 16, depth=20, on=s3d.Frame((0, -10, h / 2)))
    throat(body, throat_w, throat_h, throat_depth, d)
    front_slot(body, slot_d, slot_pitch, slot_z, d - throat_depth, d, flare)
    return body


def cross_bore(body, diameter, depth, y, z, width):
    return s3d.hole(
        body, diameter, depth=depth, on=s3d.Frame((-width / 2, y, z), normal=(-1, 0, 0))
    )


def throat(body, width, height, depth, overall_depth):
    return s3d.pocket(
        body,
        s3d.rect(width, height),
        depth=depth,
        on=s3d.Frame((0, -overall_depth / 2, 0), normal=(0, -1, 0)),
    )


def front_slot(body, diameter, pitch, z, length, depth, flare):
    frame = s3d.Frame((0, depth / 2 - length, z), normal=(0, 1, 0), up=(0, 0, 1)).turn(rz=90)
    tool = s3d.extrude(
        "flared_slot", s3d.slot(pitch + diameter, diameter), length, taper=-flare, on=frame
    )
    return s3d.cut(body, tool)
