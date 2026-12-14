import math

import sand3d as s3d


def piston_alone():
    b0 = piston_body()
    return s3d.assembly("piston_alone", b0)


def piston_body():
    return s3d.group(
        "piston_body",
        s3d.transform(piston("piston"), x=0, y=0, z=31.8, rx=0, ry=0, rz=0),
    )


def piston(
    name,
    d=101.6,
    h=63.5,
    groove_d=90.17,
    step=6.35,
    cavity_d=76.2,
    lower_d=88.9,
    boss_d=25.4,
    pin_d=10.16,
):
    r = d / 2
    root = groove_d / 2
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, -h / 2),
                (r, -h / 2),
                (r, step),
                (root, step),
                (root, 2 * step),
                (r, 2 * step),
                (r, 3 * step),
                (root, 3 * step),
                (root, 4 * step),
                (r, 4 * step),
                (r, h / 2),
                (0, h / 2),
            ]
        ),
    )
    hollow_piston(body, cavity_d, lower_d, h, step)
    pin_bosses(body, boss_d, lower_d, step)
    s3d.hole(
        body,
        pin_d,
        on=s3d.Frame((0, -d / 2, -2 * step), normal=(0, -1, 0)),
        csk=(pin_d + step * 1.2, 95),
    )
    return body


def hollow_piston(body, cavity_d, lower_d, h, step):
    r = lower_d / 2
    upper = cavity_d / 2
    tool = s3d.revolve(
        "hollow",
        s3d.poly(
            [
                (0, -h / 2),
                (r, -h / 2),
                (r, -step / 2),
                s3d.tangent_arc((r - step / 2, 0)),
                s3d.tangent_arc((upper, step / 2)),
                (upper, 2 * step),
                s3d.tangent_arc((upper - step, 3 * step)),
                (0, 3 * step),
            ]
        ),
    )
    s3d.cut(body, tool)


def pin_bosses(body, boss_d, lower_d, step):
    length = lower_d / 2 - boss_d / 2
    cap = s3d.extrude("boss", s3d.circle(boss_d), length)
    cap = s3d.at(cap, rx=90, y=lower_d / 2, z=-2 * step)
    web = s3d.extrude("boss web", s3d.rect(boss_d, length), 4 * step)
    web = s3d.at(web, y=(lower_d / 2 + boss_d / 2) / 2, z=-2 * step)
    half = s3d.join(cap, web)
    other = s3d.transform(s3d.copy(half), mirror="y")
    bridge = s3d.at(s3d.extrude("crown rib", s3d.rect(boss_d, lower_d), 2 * step), z=step)
    s3d.join(body, half, other, bridge)
