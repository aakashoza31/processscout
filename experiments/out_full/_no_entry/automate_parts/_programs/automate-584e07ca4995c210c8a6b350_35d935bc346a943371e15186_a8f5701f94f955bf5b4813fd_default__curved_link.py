import math

import sand3d as s3d


def curved_link_alone():
    b0 = curved_link_body()
    return s3d.assembly("curved_link_alone", b0)


def curved_link_body():
    return s3d.group(
        "curved_link_body",
        s3d.transform(curved_link("curved_link"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def curved_link(name, w=34, length=300, thickness=12, bore_d=3, tab_pitch=24):
    blade_t = thickness / 4
    radius = w / 2
    straight = length - radius
    base = s3d.extrude("blade", s3d.rect(w, straight), blade_t, both=True)
    base = s3d.at(base, y=-radius / 2, z=blade_t / 2)
    cap = s3d.extrude("rounded_tip", s3d.circle(w), blade_t, both=True)
    cap = s3d.at(cap, y=length / 2 - radius, z=blade_t / 2)
    s3d.join(base, cap)
    grooves = s3d.at(s3d.box("groove_tool", 1, length * 0.55, 1), z=blade_t - 0.5)
    grooves = s3d.at(grooves, on=s3d.grid(2, 1, w * 0.29))
    s3d.cut(base, grooves)
    tabs = s3d.extrude("tab", s3d.rect(10, 30), thickness, both=True)
    tabs = s3d.at(tabs, z=thickness / 2)
    tabs = s3d.at(tabs, on=s3d.grid(2, 1, tab_pitch).move(y=-length / 2 + 14))
    s3d.join(base, tabs)
    frames = s3d.grid(2, 1, tab_pitch).move(y=-length / 2 + 14).turn(ry=90)
    s3d.hole(base, bore_d, on=frames, depth=w)
    return s3d.transform(base, z=-thickness / 2, y=0.5)
