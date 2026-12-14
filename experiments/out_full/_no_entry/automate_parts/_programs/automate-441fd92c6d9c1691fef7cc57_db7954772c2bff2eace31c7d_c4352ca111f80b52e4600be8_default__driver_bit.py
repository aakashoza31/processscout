import math

import sand3d as s3d


def driver_bit_alone():
    b0 = driver_bit_body()
    return s3d.assembly("driver_bit_alone", b0)


def driver_bit_body():
    return s3d.group(
        "driver_bit_body",
        s3d.transform(driver_bit("driver_bit"), x=0, y=0, z=20.04, rx=0, ry=0, rz=0),
    )


def driver_bit(
    name,
    length=40.08,
    width=8,
    flange_d=7.65,
    shank_d=4.43,
    flange_h=1.25,
    bore_d=1.2,
    flute_width=5.4,
    fin_t=0.8,
    split_width=0.72,
):
    bottom = -length / 2 + fin_t / 2
    shoulder = -10.64
    neck = -9.07
    tip_start = 15.64
    core = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (flange_d / 2, bottom),
                (flange_d / 2, bottom + flange_h),
                (shank_d / 2, bottom + flange_h),
                (2, shoulder),
                (5.27 / 2, shoulder),
                (3.77 / 2, neck),
                (1, tip_start),
                (0.5, length / 2),
                (0, length / 2),
            ]
        ),
    )
    fin = make_fin("fin", width, flute_width, fin_t, shoulder, neck, tip_start)
    twin = s3d.at(make_fin("split_fin", width, flute_width, 1.76, shoulder, neck, tip_start), rz=90)
    core = s3d.join(core, fin, twin)
    core = hollow_core(core, bore_d, bottom, tip_start, flange_h)
    core = split_flutes(core, split_width, flute_width)
    return core


def make_fin(name, width, flute_width, thickness, shoulder, neck, tip_start):
    outline = s3d.poly(
        [
            (0, shoulder - 2),
            (width / 2 - 1, shoulder - 2),
            (width / 2, shoulder),
            (width / 2, neck),
            (flute_width / 2, neck + 4),
            (flute_width / 2, 0),
            (1.7, tip_start - 4),
            (1, tip_start),
            (0, tip_start),
        ]
    )
    half = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))


def hollow_core(ob, bore_d, bottom, tip_start, flange_h):
    ob = s3d.hole(ob, bore_d, on=s3d.Frame((0, 0, tip_start)), depth=23.17)
    return s3d.hole(ob, 4, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)), depth=flange_h)


def split_flutes(ob, gap, flute_width):
    tool = s3d.at(
        s3d.extrude("groove", s3d.rect(gap, flute_width, r=gap / 2), 13, both=True),
        y=flute_width / 2 + 1.6,
        z=-2,
    )
    return s3d.cut(ob, tool, s3d.transform(s3d.copy(tool), mirror="y"))
