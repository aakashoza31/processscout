import math

import sand3d as s3d


def pipe_clamp_alone():
    b0 = pipe_clamp_body()
    return s3d.assembly("pipe_clamp_alone", b0)


def pipe_clamp_body():
    return s3d.group(
        "pipe_clamp_body",
        s3d.transform(pipe_clamp("pipe_clamp"), x=0, y=0, z=17, rx=0, ry=0, rz=0),
    )


def pipe_clamp(
    name,
    w=76,
    d=84.03,
    h=34,
    bore=46.5,
    outer=60,
    cx=-8,
    cy=-12.02,
    lug_top=28.44,
    slit=3,
    lug_w=8,
    ear_d=16,
    boss_d=11,
    boss_l=21.8,
):
    ear_x = w / 2 - ear_d / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(outer), h, both=True), x=cx, y=cy)
    jaws = s3d.at(
        s3d.extrude("jaw", s3d.rect(2 * lug_w + slit, lug_top - cy), h, both=True),
        x=cx,
        y=(lug_top + cy) / 2,
    )
    s3d.join(body, jaws)
    add_ears(body, ear_x, cy, ear_d, h)
    s3d.hole(body, bore, on=s3d.Frame((cx, cy, h / 2)))
    opening = s3d.at(
        s3d.extrude("split", s3d.rect(slit, lug_top - cy), h, both=True), x=cx, y=(lug_top + cy) / 2
    )
    s3d.cut(body, opening)
    boss_x = -0.8
    boss_y = d / 2 - boss_l * math.sqrt(3) / 4 - boss_d / 4
    bolt = s3d.extrude("boss", s3d.circle(boss_d), boss_l, both=True)
    bolt = s3d.at(bolt, x=boss_x, y=boss_y, rx=90, rz=30)
    s3d.join(body, bolt)
    s3d.hole(
        body,
        6.5,
        on=s3d.Frame(
            (boss_x - boss_l / 4, boss_y + boss_l * math.sqrt(3) / 4, 0),
            normal=(-0.5, math.sqrt(3) / 2, 0),
        ),
        depth=boss_l,
    )
    add_bolt_holes(body, cx, 22.44, 12.3, lug_w, slit)
    return body


def add_ears(body, x, y, diam, h):
    thick = h / 5
    profile = s3d.poly(
        [
            (x - diam, y - diam / 2),
            (x, y - diam / 2),
            s3d.arc(center=(x, y), r=diam / 2, start=-90, end=90),
            (x - diam, y + diam / 2),
        ]
    )
    ears = s3d.extrude("ear", profile, thick, both=True)
    ears = s3d.at(ears, on=s3d.grid(1, 3, 0, 2 * thick, on=s3d.Frame(normal=(0, -1, 0))), rx=-90)
    s3d.join(body, ears)
    s3d.hole(body, 6, on=s3d.Frame((x, y, h / 2)))


def add_bolt_holes(body, cx, y, r, lug_w, slit):
    frame = s3d.Frame((cx - lug_w - slit / 2, y, 0), normal=(-1, 0, 0))
    s3d.hole(body, 5.5, on=s3d.grid(1, 2, 0, 2 * r, on=frame), depth=2 * lug_w + slit)
