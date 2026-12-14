import math

import sand3d as s3d


def flanged_hub_alone():
    b0 = flanged_hub_body()
    return s3d.assembly("flanged_hub_alone", b0)


def flanged_hub_body():
    return s3d.group(
        "flanged_hub_body",
        s3d.transform(flanged_hub("flanged_hub"), x=0, y=0, z=21, rx=0, ry=0, rz=0),
    )


def flanged_hub(name, d=42, depth=30, boss_d=21, bore_d=12):
    flange = s3d.extrude(name, s3d.circle(d), 6, both=True)
    flange = s3d.at(flange, rx=90, y=-12)
    boss = s3d.extrude("boss", s3d.circle(boss_d), 24, both=True)
    boss = s3d.at(boss, rx=90, y=3)
    body = s3d.join(flange, boss)
    axial = s3d.extrude("boretool", s3d.circle(bore_d), depth, both=True)
    axial = s3d.at(axial, rx=90)
    body = s3d.cut(body, axial)
    s3d.hole(body, 8, on=s3d.Frame((0, -12.8, 16), normal=(0, 1, 0)), depth=4.4)
    s3d.hole(body, 8, on=s3d.Frame((16, -12.8, 0), normal=(0, 1, 0)), depth=4.4)
    s3d.hole(body, 8, on=s3d.Frame((0, -12.8, -16), normal=(0, 1, 0)), depth=4.4)
    s3d.hole(body, 8, on=s3d.Frame((-16, -12.8, 0), normal=(0, 1, 0)), depth=4.4)
    s3d.hole(body, 4.5, on=s3d.Frame((-16, -9.8, 0), normal=(0, 1, 0)), depth=1.6)
    s3d.hole(body, 4.5, on=s3d.Frame((16, -9.8, 0), normal=(0, 1, 0)), depth=1.6)
    s3d.hole(body, 4, on=s3d.Frame((0, -9.8, -16), normal=(0, 1, 0)), depth=1.6)
    s3d.hole(body, 4.5, on=s3d.Frame((0, -9.8, 16), normal=(0, 1, 0)), depth=1.6)
    return body
