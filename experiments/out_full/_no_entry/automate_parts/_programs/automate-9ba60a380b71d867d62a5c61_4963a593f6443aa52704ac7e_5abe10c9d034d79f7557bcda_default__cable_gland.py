import math

import sand3d as s3d


def cable_gland_alone():
    b0 = cable_gland_body()
    return s3d.assembly("cable_gland_alone", b0)


def cable_gland_body():
    return s3d.group(
        "cable_gland_body",
        s3d.transform(cable_gland("cable_gland"), x=0, y=0, z=23.5, rx=0, ry=0, rz=0),
    )


def cable_gland(
    name,
    d=55,
    h=47,
    bore_d=32,
    cap=7,
    cx=3.5,
    lug_d=9,
    lug_x=-26.5,
    screw_d=5.3,
    screw_pitch=20,
    cross_d=5.2,
    cross_pitch=43.38,
    cross_z=-5.5,
    nut_d=9.4,
    nut_depth=4.3,
    nut_y=-6.5,
    mouth=-1.5,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), h, both=True), x=cx)
    lower_h = h - cap
    bottom = -h / 2
    s3d.hole(body, bore_d, depth=lower_h, on=s3d.Frame((cx, 0, bottom), normal=(0, 0, -1)))
    opening = s3d.at(
        s3d.box("opening", d, d / 2 - mouth, lower_h), x=cx, y=(d / 2 + mouth) / 2, z=bottom
    )
    s3d.cut(body, opening)
    lug = s3d.at(s3d.cylinder("lug", lug_d, cap), x=lug_x, z=h / 2 - cap)
    s3d.join(body, lug)
    cap_holes(body, cx, h / 2, cap, screw_d, screw_pitch, lug_x)
    cross_holes(body, cx, cross_pitch, cross_d, cross_z)
    nut_traps(body, cx, cross_pitch, cross_z, nut_d, nut_depth, nut_y, d)
    return body


def cap_holes(body, cx, top, cap, screw_d, pitch, lug_x):
    s3d.hole(body, screw_d, depth=cap, on=s3d.grid(1, 2, 0, pitch).move(x=cx, z=top))
    s3d.hole(
        body,
        12,
        depth=4,
        on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((cx, 0, top - cap), normal=(0, 0, -1))),
    )
    s3d.hole(body, 4, depth=cap, on=s3d.Frame((lug_x, 0, top)))


def cross_holes(body, cx, pitch, diameter, z):
    s3d.hole(
        body, diameter, on=s3d.grid(2, 1, pitch, 0, on=s3d.Frame((cx, 0, z), normal=(0, 1, 0)))
    )


def nut_traps(body, cx, pitch, z, diameter, depth, y, d):
    hex_tool = s3d.at(
        s3d.extrude("nut", s3d.polygon(6, diameter), depth), rx=90, x=pitch / 2, y=y, z=z
    )
    entry = s3d.at(
        s3d.extrude("entry", s3d.rect(d / 2, diameter * math.sqrt(3) / 2), depth),
        rx=90,
        x=pitch / 2 + d / 4,
        y=y,
        z=z,
    )
    tool = s3d.join(hex_tool, entry)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    s3d.cut(body, s3d.transform(tool, x=cx), s3d.transform(twin, x=cx))
