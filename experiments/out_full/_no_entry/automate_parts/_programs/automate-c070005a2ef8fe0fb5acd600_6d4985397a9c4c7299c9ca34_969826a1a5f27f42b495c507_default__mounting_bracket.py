import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=33.34, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, w=101.6, d=38.1, h=66.68):
    t = 3.175
    foot = s3d.at(s3d.extrude("foot", s3d.rect(w, d), t, both=True), z=-h / 2 + t / 2)
    upright = s3d.at(s3d.extrude("upright", s3d.rect(w, t), h - t, both=True), z=t / 2)
    bracket = s3d.join(foot, upright)
    s3d.hole(bracket, 6.35, depth=t, on=s3d.grid(2, 2, w - 38.1, d - 12.7).move(z=-h / 2))
    vertical_holes(bracket, w, h, t)
    return bracket


def vertical_holes(ob, w, h, t):
    frame = s3d.Frame((0, -t / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(ob, 6.35, depth=t, on=s3d.grid(2, 2, w - 38.1, h - 15.24, on=frame).move(z=t / 2))
