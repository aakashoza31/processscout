import math

import sand3d as s3d


def corner_clamp_alone():
    b0 = corner_clamp_body()
    return s3d.assembly("corner_clamp_alone", b0)


def corner_clamp_body():
    return s3d.group(
        "corner_clamp_body",
        s3d.transform(corner_clamp("corner_clamp"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def corner_clamp(name, length=26.5, depth=15, height=15, bore_d=5, tip_d=8, setback=3, bevel=2):
    spacing = length - (height + tip_d) / 2
    left = -length / 2 + height / 2
    right = left + spacing
    outline = s3d.wrap(s3d.at(s3d.circle(height), x=left), s3d.at(s3d.circle(tip_d), x=right))
    body = s3d.extrude(name, outline, depth - setback, both=True)
    body = bevel_ends(body, bevel)
    body = s3d.at(body, rx=90, y=setback / 2)
    boss = s3d.extrude("boss", s3d.circle(height), depth, both=True)
    boss = bevel_ends(boss, bevel)
    boss = s3d.at(boss, x=left, rx=90)
    body = s3d.join(body, boss)
    s3d.hole(body, bore_d, on=s3d.Frame(origin=(left, 0, 0), normal=(0, 1, 0)))
    return body


def bevel_ends(ob, distance):
    return s3d.chamfer(ob, distance, edges="top bottom")
