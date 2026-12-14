import math

import sand3d as s3d


def shaft_support_bracket_alone():
    b0 = shaft_support_bracket_body()
    return s3d.assembly("shaft_support_bracket_alone", b0)


def shaft_support_bracket_body():
    return s3d.group(
        "shaft_support_bracket_body",
        s3d.transform(
            shaft_support_bracket("shaft_support_bracket"), x=0, y=0, z=24.24, rx=0, ry=0, rz=0
        ),
    )


def shaft_support_bracket(
    name,
    w=63.48,
    d=10,
    h=48.48,
    flange_t=5,
    overhang=10,
    shaft_d=25.48,
    split_w=4,
    mounting_d=4,
    clamp_d=5,
    clamp_edge=4.5,
):
    web_w = w - 2 * overhang
    web_h = h - flange_t
    flange = s3d.at(s3d.extrude(name, s3d.rect(w, d), flange_t, both=True), z=(h - flange_t) / 2)
    web = s3d.at(s3d.extrude("web", s3d.rect(web_w, d), web_h, both=True), z=-flange_t / 2)
    part = s3d.join(flange, web)
    drill_mounts(part, mounting_d, w - overhang, h / 2, flange_t)
    drill_shaft(part, shaft_d, d, -flange_t / 2)
    split_h = h / 2 - flange_t / 2
    split_tool = s3d.at(s3d.extrude("split", s3d.rect(split_w, d), split_h), z=-h / 2)
    part = s3d.cut(part, split_tool)
    drill_clamp(part, clamp_d, web_w, -h / 2 + clamp_edge)
    return part


def drill_mounts(part, diameter, pitch, top, depth):
    return s3d.hole(part, diameter, depth=depth, on=s3d.grid(2, 1, pitch).move(z=top))


def drill_shaft(part, diameter, depth, height):
    return s3d.hole(
        part, diameter, depth=depth, on=s3d.Frame((0, depth / 2, height), normal=(0, 1, 0))
    )


def drill_clamp(part, diameter, width, height):
    return s3d.hole(
        part, diameter, depth=width, on=s3d.Frame((width / 2, 0, height), normal=(1, 0, 0))
    )
