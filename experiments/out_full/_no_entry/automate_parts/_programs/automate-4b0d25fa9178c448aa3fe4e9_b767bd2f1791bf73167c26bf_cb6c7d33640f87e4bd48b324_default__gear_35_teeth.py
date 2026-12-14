import math

import sand3d as s3d


def gear_35_teeth_alone():
    b0 = gear_35_teeth_body()
    return s3d.assembly("gear_35_teeth_alone", b0)


def gear_35_teeth_body():
    return s3d.group(
        "gear_35_teeth_body",
        s3d.transform(gear_35_teeth("gear_35_teeth"), x=0, y=0, z=2.54, rx=0, ry=0, rz=0),
    )


def gear_35_teeth(
    name, d=20.31, thickness=5.08, bore_d=6.35, hub_d=8.89, face_d=15.24, pitch=4.45, teeth=35
):
    gear = s3d.gear(name, teeth, d / (teeth + 2), thickness, bore=0)
    gear = s3d.at(gear, z=-thickness / 2, rz=90 + 180 / teeth)
    gear = face_recesses(gear, face_d, thickness - pitch)
    hub = s3d.extrude("hub", s3d.circle(hub_d), thickness, both=True)
    gear = s3d.join(gear, hub)
    gear = s3d.hole(gear, bore_d)
    return gear


def face_recesses(gear, diameter, depth):
    gear = s3d.pocket(gear, s3d.circle(diameter), depth=depth, on=gear.face("top"))
    gear = s3d.pocket(gear, s3d.circle(diameter), depth=depth, on=gear.face("bottom"))
    return gear
