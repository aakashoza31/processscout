import math

import sand3d as s3d


def spindle_cap_alone():
    b0 = spindle_cap_body()
    return s3d.assembly("spindle_cap_alone", b0)


def spindle_cap_body():
    return s3d.group(
        "spindle_cap_body",
        s3d.transform(spindle_cap("spindle_cap"), x=0, y=0, z=6.66, rx=0, ry=0, rz=0),
    )


def spindle_cap(
    name,
    diameter=29.85,
    height=13.31,
    floor_t=1.5,
    bore_d=25,
    tab_d=28,
    lip_d=30,
    low_bore=26.85,
    high_width=10,
    low_width=15,
    low_top=1.7,
    lip_z=4.7,
    lip_t=0.5,
    bevel_h=1.25,
    slope=5,
):
    bottom = -height / 2 + 0.2
    tilt = math.tan(math.radians(slope))
    floor_center = bottom + diameter / 2 * tilt + floor_t / 2
    base = s3d.at(
        s3d.extrude(name, s3d.circle(diameter), floor_t, both=True), rx=-slope, z=floor_center
    )
    high = cap_tabs("high_tabs", tab_d, bore_d, high_width, bottom, lip_z, "x")
    lip = cap_tabs("lip", lip_d, bore_d, high_width, lip_z, lip_z + lip_t, "x")
    bevel = s3d.revolve(
        "bevel",
        [
            (bore_d / 2, lip_z + lip_t),
            (lip_d / 2, lip_z + lip_t),
            ((lip_d - 2 * bevel_h) / 2, lip_z + lip_t + bevel_h),
            (bore_d / 2, lip_z + lip_t + bevel_h),
        ],
    )
    bevel = trim_tabs(bevel, lip_d, high_width, "x")
    low = cap_tabs("low_tabs", diameter, low_bore, low_width, bottom, low_top, "y")
    walls = s3d.join(high, lip, bevel, low)
    walls = s3d.split(walls, s3d.Frame((0, 0, floor_center - floor_t / 2), normal=(0, tilt, 1)))
    return s3d.join(base, walls)


def cap_tabs(name, outside, inside, width, bottom, top, direction):
    tabs = s3d.at(s3d.extrude(name, s3d.circle(outside), top - bottom), z=bottom)
    tabs = s3d.hole(tabs, inside)
    return trim_tabs(tabs, outside, width, direction)


def trim_tabs(ob, diameter, width, direction):
    strip = s3d.extrude("tab_strip", s3d.rect(diameter * 2, width), diameter * 2, both=True)
    if direction == "y":
        strip = s3d.at(strip, rz=90)
    return s3d.intersect(ob, strip)
