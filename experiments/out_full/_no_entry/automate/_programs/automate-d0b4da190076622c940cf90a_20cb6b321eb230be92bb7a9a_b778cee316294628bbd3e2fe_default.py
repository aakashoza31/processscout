import math
import sand3d as s3d


def double_spacer_mount():
    anchor_spacer = anchor_spacer_body()
    bracket_carriage = support_bracket(anchor_spacer, "bracket_carriage", x=-30.07, y=0.23, z=25.01)
    adjustable_spacer = standoff(bracket_carriage, "adjustable_spacer", y=-5.5)
    return s3d.assembly("double_spacer_mount", anchor_spacer, bracket_carriage, adjustable_spacer)


def support_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_carriage = s3d.at(bracket_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", bracket_carriage, frame, kind="prismatic", range=(0, 3))
    s3d.joint(f"{name}_spin", bracket_carriage, frame, kind="continuous")
    return bracket_carriage


def standoff(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_spacer = s3d.at(adjustable_spacer_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", adjustable_spacer, frame, kind="prismatic", range=(-25, 0))
    s3d.joint(f"{name}_spin", adjustable_spacer, frame, kind="continuous")
    return adjustable_spacer


def anchor_spacer_body():
    sleeve_spacer_1 = s3d.transform(sleeve_spacer("sleeve_spacer_1"), x=-30.07, y=0.23, z=26.51, rx=0, ry=0, rz=0)
    return s3d.group("anchor_spacer", sleeve_spacer_1)


def bracket_carriage_body(name):
    bracket_carriage_piece = s3d.transform(
        mounting_bracket(f"{name}_piece"), x=30.1, y=-0.25, z=-12.5, rx=0, ry=0, rz=0
    )
    return s3d.group(name, bracket_carriage_piece)


def adjustable_spacer_body(name):
    adjustable_spacer_piece = s3d.transform(sleeve_spacer(f"{name}_piece"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0)
    return s3d.group(name, adjustable_spacer_piece)


def sleeve_spacer(name):
    ob = s3d.extrude(name, s3d.circle(5.25), 3.0, both=True)
    s3d.hole(ob, 3.25)
    return s3d.at(ob)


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
    flange = s3d.at(s3d.extrude("flange", s3d.rect(w, h - t), t, both=True), y=d / 2 - t / 2, z=-t / 2, rx=90)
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
