import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=24.98, rx=0, ry=0, rz=0),
    )


def support_bracket(name, w=24, d=8, h=49.29, t=4.5, r=4, lean=10, hole_d=2.4, pin_d=1.95):
    y = -3.31
    base = -21.75
    edge = -2.6
    top = base + h - 3
    foot = s3d.at(s3d.extrude(name, s3d.rect(w, d), t), y=y, z=base)
    profile = s3d.poly(
        [
            (-w / 2 + r, -r),
            (edge, -r),
            (edge, r),
            (-w / 2 + r, r),
            s3d.arc(center=(-w / 2 + r, 0), r=r, start=90, end=270),
        ]
    )
    upright = s3d.at(s3d.extrude("upright", profile, h), y=y, z=-18.95, rx=-lean)
    cutter = s3d.extrude(
        "bevel", s3d.poly([(-w, 5), (-w / 2, 5), (edge, top), (edge, h), (-w, h)]), h, both=True
    )
    s3d.cut(upright, s3d.at(cutter, rx=90))
    relief(upright, -w / 4, y, h / 2 - r * 2)
    s3d.join(foot, upright)
    heel(foot, edge, base + t, d, y, 5)
    mounting_holes(foot, hole_d, w, y, t, base)
    pins = s3d.at(s3d.cylinder("pins", pin_d, 3), on=s3d.grid(2, 1, w - 6), y=y, z=base - 3)
    s3d.join(foot, pins)
    return foot


def heel(ob, x, z, d, y, r):
    p = s3d.poly(
        [(x, z), (x + r, z), s3d.arc(center=(x + r, z + r), r=r, start=270, end=180), (x, z)]
    )
    s3d.join(ob, s3d.at(s3d.extrude("heel", p, d, both=True), rx=90, y=y))


def relief(ob, x, y, length):
    s3d.transform(ob, rx=180)
    s3d.hole(ob, 4, on=(x, -y), depth=length)
    s3d.transform(ob, rx=180)


def mounting_holes(ob, d, w, y, t, base):
    s3d.hole(ob, d, on=s3d.grid(2, 1, w / 2, on=s3d.Frame((0, y - 2, base + t))), depth=t)
    s3d.hole(ob, d, on=s3d.Frame((w / 4, y + 2, base + t)), depth=t)
