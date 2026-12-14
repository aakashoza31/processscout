import math

import sand3d as s3d


def angle_bracket_alone():
    b0 = angle_bracket_body()
    return s3d.assembly("angle_bracket_alone", b0)


def angle_bracket_body():
    return s3d.group(
        "angle_bracket_body",
        s3d.transform(angle_bracket("angle_bracket"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def angle_bracket(name, w=88.9, d=44.45, h=76.2):
    t = 7.94
    foot = s3d.at(s3d.extrude("foot", s3d.rect(w, d), t, both=True), z=-h / 2 + t / 2)
    upright = s3d.at(s3d.extrude("upright", s3d.rect(w, t), h, both=True), y=-d / 2 + t / 2)
    part = s3d.join(foot, upright)
    s3d.hole(part, 6.35, on=s3d.grid(3, 1, 31.75).move(y=11.11, z=-h / 2), depth=t)
    s3d.hole(part, 7.94, on=s3d.Frame((0, -18.26, 12.7), normal=(0, -1, 0)), depth=t)
    s3d.hole(
        part,
        9.53,
        on=s3d.grid(3, 1, 31.75).move(y=-1.59, z=-h / 2 + t),
        depth=3.18,
        cbore=(9.53, 3.18),
    )
    return part
