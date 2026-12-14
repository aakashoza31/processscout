import math

import sand3d as s3d


def box_lid_alone():
    b0 = box_lid_body()
    return s3d.assembly("box_lid_alone", b0)


def box_lid_body():
    return s3d.group(
        "box_lid_body",
        s3d.transform(box_lid("box_lid"), x=0, y=0, z=10.5, rx=0, ry=0, rz=0),
    )


def box_lid(
    name,
    length=89,
    width=72,
    height=21,
    wall=2,
    hinge_d=5,
    bore_d=2.3,
    hinge_length=8.84,
    hinge_pitch=18.89,
    latch_width=21,
    latch_thickness=1.2,
):
    bottom = -height / 2
    body_width = width - hinge_d
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(length, body_width, r=wall / 2), wall, both=True),
        y=-hinge_d / 2,
        z=bottom + wall / 2,
    )
    rim_profile = s3d.poly(
        [
            (-length / 2, -width / 2),
            (length / 2, -width / 2),
            (length / 2, width / 2 - hinge_d),
            (length / 2 - wall, width / 2 - hinge_d),
            (length / 2 - wall, -width / 2 + wall),
            (-length / 2 + wall, -width / 2 + wall),
            (-length / 2 + wall, width / 2 - hinge_d),
            (-length / 2, width / 2 - hinge_d),
        ]
    )
    rim = s3d.at(s3d.extrude("rim", rim_profile, wall), z=bottom + wall)
    s3d.join(plate, rim)
    add_latch(plate, latch_width, latch_thickness, width, bottom, height, wall)
    add_hinges(plate, hinge_d, bore_d, hinge_length, hinge_pitch, width, bottom, wall)
    return plate


def add_latch(plate, span, thickness, width, bottom, height, wall):
    profile = s3d.poly(
        [
            (-width / 2, bottom + wall),
            (-width / 2, bottom + height),
            (-width / 2 + wall, bottom + height),
            (-width / 2 + wall, bottom + height - thickness / 2),
            (-width / 2 + thickness, bottom + height - wall),
            (-width / 2 + thickness, bottom + wall),
        ]
    )
    tab = s3d.extrude("latch", profile, span, both=True)
    tab = s3d.at(tab, rx=90, rz=90)
    s3d.join(plate, tab)


def add_hinges(plate, diameter, bore, length, pitch, width, bottom, wall):
    frames = (
        s3d.grid(4, 1, pitch).move(y=width / 2 - diameter / 2, z=bottom + diameter / 2).turn(ry=90)
    )
    barrels = s3d.at(s3d.extrude("hinges", s3d.circle(diameter), length, both=True), on=frames)
    s3d.join(plate, barrels)
    s3d.hole(plate, bore, on=frames)
