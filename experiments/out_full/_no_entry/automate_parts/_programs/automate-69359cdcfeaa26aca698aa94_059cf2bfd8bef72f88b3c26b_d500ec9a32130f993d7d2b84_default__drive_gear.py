import math

import sand3d as s3d


def drive_gear_alone():
    b0 = drive_gear_body()
    return s3d.assembly("drive_gear_alone", b0)


def drive_gear_body():
    return s3d.group(
        "drive_gear_body",
        s3d.transform(drive_gear("drive_gear"), x=0, y=0, z=39, rx=0, ry=0, rz=0),
    )


def drive_gear(
    name,
    width=20.5,
    diameter=78,
    bore_d=14.2,
    hub_d=58,
    flange_w=5,
    collar_d=59.5,
    groove_r=1.75,
    pitch=3.54,
    key_w=5,
    key_top=9,
    teeth=50,
):
    shoulder = width / 2 - flange_w
    gear = s3d.at(s3d.gear(name, teeth, diameter / (teeth + 2), flange_w), ry=90, x=shoulder)
    hub = grooved_hub("hub", width, shoulder, hub_d, collar_d, groove_r, pitch)
    gear = s3d.join(gear, hub)
    gear = axial_bore(gear, bore_d, width, key_w, key_top)
    return gear


def grooved_hub(name, width, shoulder, hub_d, collar_d, groove_r, pitch):
    low = -width / 2
    outline = [(0, low), (hub_d / 2, low)]
    for i in range(4):
        centre = low + groove_r + i * pitch
        outline.append(s3d.arc(center=(hub_d / 2, centre), r=groove_r, start=-90, end=-270))
    outline.extend(
        [(collar_d / 2, shoulder - (collar_d - hub_d) / 2), (collar_d / 2, shoulder), (0, shoulder)]
    )
    return s3d.at(s3d.revolve(name, s3d.poly(outline)), ry=90)


def axial_bore(ob, diameter, width, key_w, key_top):
    ob = s3d.hole(ob, diameter, on=s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0)))
    key = s3d.at(s3d.extrude("keyway", s3d.rect(width, key_w), key_top), z=0)
    return s3d.cut(ob, key)
