import math

import sand3d as s3d


def hydration_chamber_alone():
    b0 = hydration_chamber_body()
    return s3d.assembly("hydration_chamber_alone", b0)


def hydration_chamber_body():
    return s3d.group(
        "hydration_chamber_body",
        s3d.transform(hydration_chamber("hydration_chamber"), x=0, y=0, z=10.3, rx=0, ry=0, rz=0),
    )


def hydration_chamber(
    name,
    diameter=28,
    height=20,
    bore_d=22.5,
    lower_bore=15,
    shoulder=6.5,
    rim_bore=23.1,
    rim_depth=2.7,
    slot_width=3,
    slot_depth=3.5,
    center_z=-0.28,
):
    chamber = s3d.at(s3d.extrude(name, s3d.circle(diameter), height, both=True), z=center_z)
    s3d.hole(chamber, lower_bore)
    s3d.hole(chamber, bore_d, depth=height - shoulder, on=s3d.bbox(chamber, "+Z"))
    s3d.hole(chamber, rim_bore, depth=rim_depth, on=s3d.bbox(chamber, "+Z"))
    bottom_slots(chamber, diameter, lower_bore, slot_width, slot_depth)
    return chamber


def bottom_slots(chamber, diameter, lower_bore, width, depth):
    frames = s3d.ring(4, (diameter + lower_bore) / 4, on=s3d.bbox(chamber, "-Z"))
    s3d.pocket(
        chamber, s3d.rect((diameter - lower_bore) / 2 + width, width), depth=depth, on=frames
    )
