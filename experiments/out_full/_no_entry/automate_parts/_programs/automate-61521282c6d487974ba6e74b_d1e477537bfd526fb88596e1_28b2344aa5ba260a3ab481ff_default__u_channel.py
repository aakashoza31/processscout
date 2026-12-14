import math

import sand3d as s3d


def u_channel_alone():
    b0 = u_channel_body()
    return s3d.assembly("u_channel_alone", b0)


def u_channel_body():
    return s3d.group(
        "u_channel_body",
        s3d.transform(u_channel("u_channel"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def u_channel(name, w=457.2, d=136.53, t=25.4, hole_d=6.35):
    half_w = w / 2
    half_d = d / 2
    rail = 9.525
    span = d - rail
    base_y = half_d - rail / 2
    side_y = -rail / 2
    tab_w = 19.05
    tab_y = -39.685
    body = s3d.at(s3d.extrude("base", s3d.rect(w, rail), t, both=True), y=base_y)
    side = s3d.at(
        s3d.extrude("side", s3d.rect(rail, span), t, both=True), x=half_w - rail / 2, y=side_y
    )
    other_side = s3d.transform(s3d.copy(side), mirror="x")
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(tab_w, 19.05), t, both=True),
        x=half_w - rail - tab_w / 2,
        y=tab_y,
    )
    other_tab = s3d.transform(s3d.copy(tab), mirror="x")
    s3d.join(body, side, other_side, tab, other_tab)
    s3d.hole(body, hole_d, on=(223.84, -63.49))
    return body
