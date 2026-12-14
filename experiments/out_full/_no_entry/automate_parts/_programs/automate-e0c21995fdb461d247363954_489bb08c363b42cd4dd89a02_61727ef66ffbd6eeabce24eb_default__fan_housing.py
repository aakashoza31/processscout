import math

import sand3d as s3d


def fan_housing_alone():
    b0 = fan_housing_body()
    return s3d.assembly("fan_housing_alone", b0)


def fan_housing_body():
    return s3d.group(
        "fan_housing_body",
        s3d.transform(fan_housing("fan_housing"), x=0, y=0, z=5.41, rx=0, ry=0, rz=0),
    )


def fan_housing(
    name,
    *,
    width=40,
    height=10.8,
    bore=38,
    ear_d=8,
    pitch=32,
    floor=1.8,
    hub_d=22,
    hub_h=2.8,
    strut=2,
    screw=3.3,
    nut_d=6.4,
    nut_depth=3,
    cable_width=5.4,
):
    base = s3d.at(
        s3d.extrude(name, s3d.rect(width, width, r=ear_d / 2), floor, both=True),
        z=(floor - height) / 2,
    )
    s3d.hole(base, bore)
    wall = s3d.extrude("wall", s3d.circle(width), height, both=True)
    s3d.hole(wall, bore)
    ears = s3d.at(
        s3d.extrude("ear", s3d.circle(ear_d), height, both=True), on=s3d.grid(2, 2, pitch, pitch)
    )
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), hub_h, both=True), z=(hub_h - height) / 2)
    radial_length = (width - hub_d) / 2
    rib = s3d.at(
        s3d.extrude("strut", s3d.rect(radial_length, strut), hub_h, both=True),
        x=(width + hub_d) / 4,
        z=(hub_h - height) / 2,
    )
    ribs = s3d.at(rib, on=s3d.ring(3, 0, start=90))
    cable = s3d.at(
        s3d.extrude("cable_support", s3d.rect(radial_length, cable_width), floor, both=True),
        x=(width + hub_d) / 4,
        z=(floor - height) / 2,
    )
    cable = s3d.transform(cable, rz=330)
    s3d.join(base, wall, ears, hub, ribs, cable)
    mounting_holes(base, screw, nut_d, nut_depth, pitch)
    return base


def mounting_holes(ob, d, nut_d, depth, pitch):
    frames = s3d.grid(2, 2, pitch, pitch, on=s3d.bbox(ob, "+Z"))
    s3d.hole(ob, d, on=frames)
    s3d.pocket(ob, s3d.polygon(6, nut_d), depth=depth, on=frames)
