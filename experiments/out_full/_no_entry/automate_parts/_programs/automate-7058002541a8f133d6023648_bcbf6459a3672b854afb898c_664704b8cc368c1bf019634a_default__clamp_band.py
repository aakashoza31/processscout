import math

import sand3d as s3d


def clamp_band_alone():
    b0 = clamp_band_body()
    return s3d.assembly("clamp_band_alone", b0)


def clamp_band_body():
    return s3d.group(
        "clamp_band_body",
        s3d.transform(clamp_band("clamp_band"), x=0, y=0, z=20.02, rx=0, ry=0, rz=0),
    )


def clamp_band(
    name,
    outer_d=57,
    bore_d=52,
    band_h=15,
    ear_w=17,
    ear_l=13,
    ear_h=13,
    split=3,
    center_y=1.04,
    ear_end=-40.46,
    boss_y=35.04,
    boss_d=10,
    pin_d=6,
    pin_h=11,
):
    bottom = -20
    top = bottom + band_h
    band = s3d.revolve(
        name,
        [
            (bore_d / 2, bottom),
            (outer_d / 2, bottom),
            (outer_d / 2, top),
            (bore_d / 2 - 2, top),
            (bore_d / 2 - 2, top - 2),
            (bore_d / 2, top - 2),
        ],
    )
    band = s3d.at(band, y=center_y)
    slot = s3d.at(
        s3d.box("split", split, outer_d / 2, band_h + 2), y=center_y - outer_d / 2, z=bottom - 1
    )
    band = s3d.cut(band, slot)
    ear = s3d.at(
        s3d.extrude("ear", s3d.rect((ear_w - split) / 2, ear_l, r=1), ear_h),
        x=(ear_w + split) / 4,
        y=ear_end + ear_l / 2,
        z=bottom,
    )
    s3d.join(band, ear, s3d.transform(s3d.copy(ear), mirror="x"))
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(boss_d, boss_d), ear_h), y=boss_y - boss_d / 2, z=bottom
    )
    boss = s3d.at(s3d.cylinder("boss", boss_d, ear_h), y=boss_y, z=bottom)
    collar = s3d.at(s3d.cylinder("collar", boss_d - 2, 12), y=boss_y, z=bottom + ear_h)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_h), y=boss_y, z=5)
    tip = s3d.at(s3d.cylinder("tip", pin_d + 2, 4), y=boss_y, z=16)
    s3d.join(band, bridge, boss, collar, pin, tip)
    drill_ears(band, 4.1, ear_end + 7, bottom + ear_h / 2)
    return band


def drill_ears(ob, d, y, z):
    return s3d.hole(ob, d, on=s3d.Frame((0, y, z), normal=(1, 0, 0)))
