import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=18.21, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    w=76.55,
    d=50,
    h=36.42,
    thickness=2.5,
    web_x=4.025,
    web_bottom=-14.29,
    slot_pitch=14,
    slot_top=10.21,
):
    web_t = thickness * 2
    web = s3d.at(s3d.extrude(name, s3d.rect(web_t, d), h / 2 - web_bottom), x=web_x, z=web_bottom)
    foot = curved_foot(w, d, thickness, web_x, web_bottom)
    part = s3d.join(web, foot)
    return web_slot(part, web_x, web_t, slot_pitch, slot_top)


def curved_foot(w, d, t, web_x, base):
    left = -w / 2
    right = w / 2
    crest = web_x - t
    path_top = s3d.spline(
        [(left, base - t / 2), (crest, base + t), (right, base + t / 5)],
        tangents=((1, 0.09), (1, -0.09)),
    )
    path_bottom = s3d.spline(
        [(right, base - t * 0.8), (crest, base), (left, base - t * 1.5)],
        tangents=((-1, 0.09), (-1, -0.09)),
    )
    profile = s3d.poly(
        [
            (left, base - t * 1.5),
            (left, base - t / 2),
            path_top,
            (right, base - t * 0.8),
            path_bottom,
        ]
    )
    foot = s3d.at(s3d.extrude("curved flange", profile, d, both=True), rx=90)
    notch = s3d.at(
        s3d.extrude("trim", s3d.rect(w / 2 - web_x - t, d / 2), d, both=True),
        x=(w / 2 + web_x + t) / 2,
        y=d / 4,
    )
    return s3d.cut(foot, notch)


def web_slot(part, x, diameter, pitch, top):
    frame = s3d.Frame((x + diameter / 2, 0, top - pitch / 2), normal=(1, 0, 0)).turn(rz=90)
    return s3d.pocket(part, s3d.slot(pitch + diameter, diameter), depth=diameter, on=frame)
