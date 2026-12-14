import math

import sand3d as s3d


def pump_cylinder_alone():
    b0 = pump_cylinder_body()
    return s3d.assembly("pump_cylinder_alone", b0)


def pump_cylinder_body():
    return s3d.group(
        "pump_cylinder_body",
        s3d.transform(pump_cylinder("pump_cylinder"), x=0, y=0, z=30.92, rx=0, ry=0, rz=0),
    )


def pump_cylinder(
    name,
    body_d=19.96,
    body_l=51.42,
    total_h=61.84,
    axial_bore=7.62,
    axial_l=48.26,
    lug_t=6.32,
    cross_bore=5.08,
    cross_z=27.7,
    shoulder_z=26.52,
    lip_y=5.45,
    lip_outer=6.84,
):
    bottom = -total_h / 2
    deck = bottom + body_l
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l, both=True), z=bottom + body_l / 2)
    drill_axial(body, axial_bore, axial_l, bottom)
    lug = make_lug(lug_t, deck, total_h / 2, shoulder_z, lip_y, lip_outer)
    s3d.join(body, lug)
    s3d.hole(body, cross_bore, on=s3d.Frame((lug_t / 2, 0, cross_z), normal=(1, 0, 0)))
    return body


def drill_axial(body, diameter, depth, bottom):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)))


def make_lug(thickness, deck, top, shoulder, lip_y, lip_outer):
    profile = s3d.poly(
        [
            (-8.27, deck),
            (-5.67, shoulder),
            (-3.83, shoulder),
            (-2.30, top),
            (2.30, top),
            (lip_y, 28.17),
            (lip_y, 30.16),
            (lip_outer, 30.16),
            (lip_outer, 24.49),
            (8.27, deck),
        ]
    )
    return s3d.at(s3d.extrude("lug", profile, thickness, both=True), rx=90, rz=90)
