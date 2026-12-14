import math

import sand3d as s3d


def brake_actuating_lever_alone():
    b0 = brake_actuating_lever_body()
    return s3d.assembly("brake_actuating_lever_alone", b0)


def brake_actuating_lever_body():
    return s3d.group(
        "brake_actuating_lever_body",
        s3d.transform(
            brake_actuating_lever("brake_actuating_lever"), x=0, y=0, z=60.53, rx=0, ry=0, rz=0
        ),
    )


def brake_actuating_lever(name, w=45.16, d=14.94, h=121.06, t=4):
    outline = s3d.poly(
        [
            s3d.arc(center=(-4.37, -50.53), r=10, start=180, end=360),
            s3d.arc(center=(26.79, -44.53), r=22, start=196, end=145),
            (4, -30),
            s3d.arc(center=(24.55, -16.06), r=21, start=220, end=150),
            s3d.arc(center=(-19.42, -2.27), r=26, start=-18, end=20),
            s3d.arc(center=(44.38, 19.1), r=42, start=210, end=140),
            (w / 2, 47),
            (w / 2, h / 2),
            (12.12, h / 2),
            s3d.arc(center=(12.12, 43.03), r=17.5, start=90, end=140),
            s3d.arc(center=(-4.37, -10.53), r=18, start=155, end=200),
            s3d.arc(center=(-12.58, -27.98), r=10, start=170, end=200),
            (-14.37, -50.53),
        ]
    )
    lever = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90, y=d / 2 - t / 2)
    drill_eyes(lever, 10, 8.5)
    fork_tabs(lever, d, t, w / 2, h / 2)
    return lever


def drill_eyes(ob, lower, upper):
    s3d.hole(ob, lower, on=s3d.Frame((-4.37, 0, -50.53), normal=(0, 1, 0)))
    s3d.hole(ob, upper, on=s3d.Frame((10.24, 0, 53.45), normal=(0, 1, 0)))
    s3d.pocket(ob, s3d.rect(12, 4), on=s3d.Frame((20, 7.47, 53.45), normal=(0, 1, 0)))


def fork_tabs(ob, depth, t, xmax, zmax):
    tab = s3d.extrude("upper_tab", s3d.rect(t, depth), t, both=True)
    tab = s3d.at(tab, x=xmax - t / 2, z=zmax - t / 2)
    low = s3d.extrude("lower_tab", s3d.rect(t, depth), t, both=True)
    low = s3d.at(low, x=xmax - t, z=zmax - 11)
    return s3d.join(ob, tab, low)
