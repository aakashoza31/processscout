import math

import sand3d as s3d


def gearcase_cover_alone():
    b0 = gearcase_cover_body()
    return s3d.assembly("gearcase_cover_alone", b0)


def gearcase_cover_body():
    return s3d.group(
        "gearcase_cover_body",
        s3d.transform(gearcase_cover("gearcase_cover"), x=0, y=0, z=10.9, rx=0, ry=0, rz=0),
    )


def gearcase_cover(
    name,
    length=31.71,
    diameter=20.2,
    flat_width=15.52,
    nose_radius=3,
    boss_d=9.9,
    boss_length=2.2,
    pin_d=2,
    pin_length=0.8,
    notch_d=3.5,
    notch_pitch=17.9,
    notch_depth=6.3,
    tab_width=1.5,
):
    rear = -length / 2
    end = length / 2 - pin_length - boss_length
    housing = s3d.cylinder(name, diameter, end - rear)
    housing = s3d.fillet(housing, nose_radius, edges="top")
    housing = s3d.transform(housing, ry=90, x=rear)
    clip = s3d.extrude("side_limits", s3d.rect(length * 2, flat_width), diameter * 2, both=True)
    housing = s3d.intersect(housing, clip)
    boss = clipped_boss(boss_d, boss_length, end, flat_width / 2 - (diameter - flat_width) / 2)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), pin_length), ry=90, x=end + boss_length)
    housing = s3d.join(housing, boss, pin)
    housing = end_notches(housing, notch_d, notch_pitch, notch_depth, end)
    tab = s3d.at(
        s3d.box("tab", tab_width, tab_width * 2, boss_d),
        x=end - tab_width / 2,
        y=-flat_width / 2,
        z=-boss_d / 2,
    )
    return s3d.join(housing, tab)


def clipped_boss(diameter, length, start, flat):
    boss = s3d.at(s3d.cylinder("boss", diameter, length), ry=90, x=start)
    limit = s3d.at(
        s3d.extrude("boss_limit", s3d.rect(length * 2, diameter * 2), diameter * 2, both=True),
        x=start + length / 2,
        y=flat - diameter,
    )
    return s3d.intersect(boss, limit)


def end_notches(ob, diameter, pitch, depth, end):
    frame = s3d.Frame((end, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(1, 2, 0, pitch, on=frame))
