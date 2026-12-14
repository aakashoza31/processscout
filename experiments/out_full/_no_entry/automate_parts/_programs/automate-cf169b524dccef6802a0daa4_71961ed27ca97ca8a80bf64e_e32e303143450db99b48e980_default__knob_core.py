import math

import sand3d as s3d


def knob_core_alone():
    b0 = knob_core_body()
    return s3d.assembly("knob_core_alone", b0)


def knob_core_body():
    return s3d.group(
        "knob_core_body",
        s3d.transform(knob_core("knob_core"), x=0, y=0, z=9.83, rx=0, ry=0, rz=0),
    )


def knob_core(
    name,
    diameter=17.5,
    height=19.66,
    foot_d=15,
    foot_h=5,
    bore_d=13.5,
    bore_foot=11.5,
    bore_h=8,
    chord=1.5,
    lip_y=6,
    lip_z=7.17,
    scoop_d=10,
    scoop_y=7.89,
    scoop_z=2.1,
):
    bottom = -height / 2
    shoulder = bottom + foot_h
    rim = shoulder + bore_h
    ob = s3d.at(s3d.cylinder(name, foot_d, foot_h), z=bottom)
    upper = s3d.at(s3d.cylinder("body", diameter, height - foot_h), z=shoulder)
    ob = s3d.join(ob, upper)
    ob = d_socket(ob, bore_foot, chord, bottom, foot_h)
    ob = d_socket(ob, bore_d, chord, shoulder, bore_h)
    reach = diameter
    roof_start = diameter / 2 - (height / 2 - lip_z) / math.tan(math.radians(30))
    removal = yz_prism(
        "open_front",
        [
            (-reach, rim),
            (lip_y, rim),
            (lip_y, lip_z),
            (roof_start, lip_z),
            (diameter / 2, height / 2),
            (-reach, height / 2),
        ],
        diameter * 2,
    )
    ob = s3d.cut(ob, removal)
    ob = transverse_scoop(ob, diameter, scoop_d, scoop_y, scoop_z, lip_y, rim)
    return ob


def yz_prism(name, points, length):
    return s3d.at(s3d.extrude(name, s3d.poly(points), length, both=True), rx=90, rz=90)


def d_socket(ob, diameter, chord, z, depth):
    radius = diameter / 2
    angle = math.degrees(math.asin(chord / radius))
    x = math.sqrt(radius * radius - chord * chord)
    profile = s3d.poly(
        [
            (x, chord),
            s3d.arc(center=(0, 0), r=radius, start=180 - angle, end=360 + angle),
            (x, chord),
        ]
    )
    return s3d.pocket(ob, profile, depth=depth, on=s3d.Frame((0, 0, z + depth)))


def transverse_scoop(ob, width, diameter, y, z, wall, rim):
    tool = s3d.at(s3d.cylinder("scoop", diameter, width * 2), y=y, z=z, ry=90, x=-width)
    span = width
    slope = math.tan(math.radians(10))
    limit = yz_prism(
        "scoop_limit",
        [
            (-span, -span),
            (wall + (rim + span) * slope, -span),
            (wall + (rim - span) * slope, span),
            (-span, span),
        ],
        width * 2,
    )
    tool = s3d.intersect(tool, limit)
    return s3d.cut(ob, tool)
