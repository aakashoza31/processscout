import math

import sand3d as s3d


def earcup_shell_alone():
    b0 = earcup_shell_body()
    return s3d.assembly("earcup_shell_alone", b0)


def earcup_shell_body():
    return s3d.group(
        "earcup_shell_body",
        s3d.transform(earcup_shell("earcup_shell"), x=0, y=0, z=16.25, rx=0, ry=0, rz=0),
    )


def earcup_shell(
    name,
    diameter=81.36,
    height=32.48,
    crown_d=57.73,
    neck_d=53.14,
    underside_z=-3.92,
    bore_d=6.35,
    bore_z=9.54,
    boss_d=9.14,
    boss_pitch=54.69,
    boss_length=3.73,
    dimple_d=11.24,
    dimple_r=27.63,
    dimple_z=7.64,
):
    r = diameter / 2
    bottom = -height / 2
    profile = s3d.poly(
        [
            (0, underside_z),
            (20, underside_z),
            s3d.spline(
                [
                    (20, underside_z),
                    (16, -6),
                    (15, -10),
                    (17, -14),
                    (24, bottom),
                    (31, bottom),
                    (38, -14),
                    (r, -11),
                    (r, -8),
                    (40, -6),
                    (40, -3),
                    (38, -0.8),
                ]
            ),
            (neck_d / 2, 0.43),
            (neck_d / 2, 2.02),
            (crown_d / 2, 2.02),
            (crown_d / 2, 13.7),
            (0, 13.7),
        ]
    )
    part = s3d.revolve(name, profile)
    cap = s3d.at(s3d.sphere("cap", 270.77), z=-119.14 - 270.77 / 2)
    limit = s3d.at(s3d.cylinder("cap_limit", crown_d, height), z=13.7)
    s3d.intersect(cap, limit)
    s3d.join(part, cap)
    add_dimples(part, dimple_d, dimple_r + boss_d / 2, dimple_z)
    add_bosses(part, boss_d, boss_length, boss_pitch, bore_z)
    s3d.hole(part, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(1, 0, 0)))
    lid_pockets(part, height / 2, crown_d)
    return part


def add_dimples(part, diameter, radius, z):
    tool = s3d.sphere("dimple", diameter)
    tools = s3d.at(tool, on=s3d.ring(18, radius), z=z - diameter / 2)
    s3d.cut(part, tools)


def add_bosses(part, diameter, length, pitch, z):
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(diameter), length, both=True), x=pitch / 2, z=z, ry=90
    )
    twin = s3d.transform(s3d.copy(boss), mirror="x")
    s3d.join(part, boss, twin)


def lid_pockets(part, top, diameter):
    frames = s3d.ring(3, diameter / 7, start=90, on=s3d.Frame((0, 0, top)))
    s3d.pocket(part, s3d.polygon(3, diameter * 0.29), depth=top - 13.7, on=frames)
