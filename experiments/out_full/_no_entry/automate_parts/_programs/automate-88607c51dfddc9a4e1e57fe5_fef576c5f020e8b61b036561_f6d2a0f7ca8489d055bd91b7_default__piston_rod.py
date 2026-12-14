import math

import sand3d as s3d


def piston_rod_alone():
    b0 = piston_rod_body()
    return s3d.assembly("piston_rod_alone", b0)


def piston_rod_body():
    return s3d.group(
        "piston_rod_body",
        s3d.transform(piston_rod("piston_rod"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def piston_rod(
    name, d=5.81, length=35, bore_d=2.06, bore_z=14.25, slot_half_width=0.9, slot_bottom=12.8
):
    rod = s3d.extrude(name, s3d.circle(d), length, both=True)
    clevis_slot(rod, d, slot_half_width * 2, length / 2, slot_bottom)
    cross_bore(rod, bore_d, d, bore_z)
    return rod


def clevis_slot(rod, diameter, width, top, bottom):
    tool = s3d.at(s3d.extrude("clevis_slot", s3d.rect(diameter, width), top - bottom), z=bottom)
    s3d.cut(rod, tool)


def cross_bore(rod, diameter, shaft_diameter, height):
    frame = s3d.Frame(origin=(0, shaft_diameter / 2, height), normal=(0, 1, 0))
    s3d.hole(rod, diameter, on=frame)
