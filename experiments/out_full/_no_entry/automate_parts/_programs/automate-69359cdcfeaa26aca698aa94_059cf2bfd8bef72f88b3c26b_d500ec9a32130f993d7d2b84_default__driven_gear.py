import math

import sand3d as s3d


def driven_gear_alone():
    b0 = driven_gear_body()
    return s3d.assembly("driven_gear_alone", b0)


def driven_gear_body():
    return s3d.group(
        "driven_gear_body",
        s3d.transform(driven_gear("driven_gear"), x=0, y=0, z=39, rx=0, ry=0, rz=0),
    )


def driven_gear(
    name,
    width=32.5,
    diameter=78,
    hub_d=40.8,
    hub_length=12,
    gear_length=5,
    drum_d=58,
    flange_d=59.5,
    flange_length=0.75,
    bore_d=14.2,
    counterbore_d=30,
    key_width=5,
    key_top=9,
    teeth=50,
    groove_r=1.75,
    groove_pitch=3.54,
):
    rear = -width / 2
    shoulder = width / 2 - hub_length
    gear_start = shoulder - gear_length
    drum = s3d.at(s3d.cylinder(name, drum_d, gear_start - rear), ry=90, x=rear)
    drum = grooves(drum, drum_d, groove_r, groove_pitch, rear)
    flange = s3d.at(
        s3d.cylinder("flange", flange_d, flange_length), ry=90, x=gear_start - flange_length
    )
    wheel = s3d.at(
        s3d.gear("teeth", teeth, diameter / (teeth + 2), gear_length), ry=90, x=gear_start
    )
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_length), ry=90, x=shoulder)
    part = s3d.join(drum, flange, wheel, hub)
    part = stepped_bore(part, bore_d, counterbore_d, width, hub_length)
    key = s3d.at(
        s3d.extrude("keyway", s3d.rect(width - hub_length, key_width), key_top),
        x=(rear + shoulder) / 2,
    )
    return s3d.cut(part, key)


def grooves(part, diameter, radius, pitch, rear):
    cutter = s3d.torus("groove", diameter, radius * 2)
    frames = s3d.grid(4, 1, pitch, on=s3d.Frame((rear + radius + pitch * (4 - 1) / 2, 0, 0)))
    cutter = s3d.at(cutter, ry=90, on=frames)
    return s3d.cut(part, cutter)


def stepped_bore(part, bore_d, counterbore_d, width, hub_length):
    entry = s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0))
    s3d.hole(part, bore_d, on=entry)
    return s3d.hole(part, counterbore_d, depth=hub_length, on=entry)
