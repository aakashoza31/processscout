import math

import sand3d as s3d


def star_wheel_alone():
    b0 = star_wheel_body()
    return s3d.assembly("star_wheel_alone", b0)


def star_wheel_body():
    return s3d.group(
        "star_wheel_body",
        s3d.transform(star_wheel("star_wheel"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def star_wheel(
    name,
    outer_d=177.8,
    t=3.175,
    scallop_d=71.12,
    scallop_radius=101.6,
    slot_d=20.32,
    slot_root=29.85,
    bore_d=19.05,
):
    plate = s3d.extrude(name, s3d.circle(outer_d), t, both=True)
    scallops(plate, scallop_d, scallop_radius)
    radial_slots(plate, slot_d, slot_root, outer_d)
    s3d.hole(plate, bore_d)
    return plate


def scallops(plate, diameter, radius):
    s3d.hole(plate, diameter, on=s3d.ring(6, radius))


def radial_slots(plate, diameter, root, extent):
    length = extent - root + diameter
    tool = s3d.extrude("radial_slot", s3d.slot(length, diameter), extent, both=True)
    tool = s3d.at(tool, on=s3d.ring(6, (extent + root) / 2, start=90))
    s3d.cut(plate, tool)
