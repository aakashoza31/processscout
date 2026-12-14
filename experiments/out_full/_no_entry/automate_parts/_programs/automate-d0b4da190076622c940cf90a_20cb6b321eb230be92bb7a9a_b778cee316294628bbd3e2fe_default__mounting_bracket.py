import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=66,
    d=78.8,
    h=25,
    t=5,
    window_w=17.5,
    window_l=24,
    window_x=18.85,
    window_y=-2.5,
    window_pitch=39,
    screw_d=2.95,
    screw_pitch=61,
    screw_x=0.4,
):
    top = h / 2
    underside = top - t
    part = s3d.at(s3d.extrude(name, s3d.rect(w, d), t, both=True), z=top - t / 2)
    flange = s3d.at(
        s3d.extrude("flange", s3d.rect(w, h - t), t, both=True), y=d / 2 - t / 2, z=-t / 2, rx=90
    )
    part = s3d.join(part, flange)
    s3d.pocket(
        part,
        s3d.rect(window_w, window_l),
        depth=t,
        on=s3d.grid(2, 2, 2 * window_x, window_pitch).move(y=window_y, z=top),
    )
    part = s3d.join(part, reinforcement(d, h, t))
    screw_holes(part, screw_d, screw_pitch, screw_x, top, t)
    s3d.hole(part, t + 1, depth=t, on=s3d.grid(2, 1, w - 16).move(y=d / 2, z=-t / 2).turn(rx=90))
    return part


def reinforcement(d, h, t):
    underside = h / 2 - t
    section = s3d.poly(
        [
            (-t, underside),
            (-t / 2, underside - t / 2),
            (-t / 2, -h / 2),
            (t / 2, -h / 2),
            (t / 2, underside - t / 2),
            (t, underside),
        ]
    )
    rib = s3d.at(s3d.extrude("rib", section, d - t, both=True), y=-t / 2, rx=90)
    slope = s3d.poly([(-underside, -d / 2), (h / 2, d / 2 - t), (-underside, d / 2 - t)])
    limit = s3d.at(s3d.extrude("slope", slope, 2 * t, both=True), ry=90)
    return s3d.intersect(rib, limit)


def screw_holes(part, diameter, pitch, x, top, t):
    s3d.hole(part, diameter, depth=t, on=s3d.grid(2, 2, pitch, 5.5).move(x=x, y=-t / 2, z=top))
    s3d.hole(part, diameter, depth=t, on=s3d.grid(2, 2, pitch, 68).move(x=x, y=-t / 2, z=top))
