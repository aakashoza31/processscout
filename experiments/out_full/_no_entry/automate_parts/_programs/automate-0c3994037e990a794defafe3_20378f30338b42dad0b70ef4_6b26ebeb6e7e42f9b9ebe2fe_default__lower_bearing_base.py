import math

import sand3d as s3d


def lower_bearing_base_alone():
    b0 = lower_bearing_base_body()
    return s3d.assembly("lower_bearing_base_alone", b0)


def lower_bearing_base_body():
    return s3d.group(
        "lower_bearing_base_body",
        s3d.transform(lower_bearing_base("lower_bearing_base"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def lower_bearing_base(
    name, length=90, depth=40, height=25, bore_d=4.5, race_d=15, race_pitch=35, end_step=10, rim=5
):
    base = s3d.at(
        s3d.extrude(name, s3d.rect(length, depth - 2 * rim), height - end_step, both=True),
        z=-end_step / 2,
    )
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(length - 2 * end_step, depth - 2 * rim), end_step, both=True),
        z=(height - end_step) / 2,
    )
    s3d.join(base, upper)
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(race_pitch, depth), height / 2, both=True), z=height / 4
    )
    stem = s3d.at(s3d.extrude("stem", s3d.rect(race_d, depth), height - rim, both=True), z=rim / 2)
    s3d.join(base, bridge, stem)
    bearing_lips(base, race_pitch, race_d + 2 * rim, depth, height)
    dovetail(base, length - 2 * end_step - 2 * rim, rim, depth, height)
    bearing_races(base, race_pitch, race_d, depth, height)
    mounting_holes(base, bore_d, race_pitch + height, depth - 2 * rim, race_d, height - rim * 2)
    return base


def bearing_lips(ob, pitch, diameter, depth, height):
    profile = s3d.poly(
        [
            (-diameter / 2, 0),
            s3d.arc(center=(0, 0), r=diameter / 2, start=180, end=360),
            (diameter / 2, 0),
        ]
    )
    lip = s3d.extrude("lip", profile, depth, both=True)
    lip = s3d.at(lip, rx=90, x=pitch / 2, z=height / 2)
    s3d.join(ob, lip, s3d.transform(s3d.copy(lip), mirror="x"))


def dovetail(ob, width, rise, depth, height):
    profile = s3d.poly(
        [
            (-width / 2 + rise, -height / 2),
            (width / 2 - rise, -height / 2),
            (width / 2, -height / 2 + rise),
            (-width / 2, -height / 2 + rise),
        ]
    )
    tool = s3d.at(s3d.extrude("dovetail", profile, depth, both=True), rx=90)
    s3d.cut(ob, tool)


def bearing_races(ob, pitch, diameter, depth, height):
    frame = s3d.Frame((0, depth / 2, height / 2), normal=(0, -1, 0))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))


def mounting_holes(ob, diameter, pitch, spacing, inner_spacing, reach):
    s3d.hole(ob, diameter, depth=reach, on=s3d.grid(2, 2, pitch, inner_spacing, on=ob.face("top")))
    s3d.hole(ob, diameter, depth=reach, on=s3d.grid(1, 2, 0, spacing, on=ob.face("top")))
