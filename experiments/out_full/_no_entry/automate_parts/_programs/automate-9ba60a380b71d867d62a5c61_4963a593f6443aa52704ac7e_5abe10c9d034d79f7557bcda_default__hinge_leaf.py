import math

import sand3d as s3d


def hinge_leaf_alone():
    b0 = hinge_leaf_body()
    return s3d.assembly("hinge_leaf_alone", b0)


def hinge_leaf_body():
    return s3d.group(
        "hinge_leaf_body",
        s3d.transform(hinge_leaf("hinge_leaf"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def hinge_leaf(
    name,
    width=16,
    length=46.5,
    height=15,
    plate_t=4,
    ear_t=6,
    pitch=20.5,
    crown_d=8,
    pivot_d=3.2,
    lower_d=3.3,
    fixing_d=4.3,
    end_radius=5,
    slot_t=2.5,
    nut_flat=5.65,
):
    bottom = -height / 2
    deck = bottom + plate_t
    crown_z = height / 2 - crown_d / 2
    base = s3d.at(s3d.extrude(name, s3d.rect(width, length, r=end_radius), plate_t), z=bottom)
    base = bevel_bridge(base, width, deck, pitch - ear_t, ear_t / 2)
    ear = make_ear(width, deck, crown_z, crown_d, ear_t)
    ear = s3d.at(ear, y=pitch / 2)
    ear = drill_ear(ear, crown_z, pivot_d, lower_d, ear_t, pitch, slot_t, nut_flat, width)
    twin = s3d.transform(s3d.copy(ear), mirror="y")
    base = s3d.join(base, ear, twin)
    base = s3d.hole(base, fixing_d, on=s3d.grid(1, 2, 0, length - 2 * end_radius))
    return base


def make_ear(width, deck, crown_z, crown_d, thickness):
    radius = crown_d / 2
    angle = 25
    x = radius * math.cos(math.radians(angle))
    z = crown_z + radius * math.sin(math.radians(angle))
    outline = s3d.poly(
        [
            (-width / 2, deck),
            (width / 2, deck),
            (width / 2, -2.09),
            s3d.arc(center=(3, -2.09), r=5, start=0, end=60),
            s3d.arc(center=(8.78, 6.07), r=5, start=220, end=205),
            (x, z),
            s3d.arc(center=(0, crown_z), r=radius, start=angle, end=180 - angle),
            (-width / 2, deck),
        ]
    )
    return s3d.at(s3d.extrude("ear", outline, thickness, both=True), rx=90)


def drill_ear(ear, crown_z, pivot_d, lower_d, thickness, pitch, slot_t, nut_flat, width):
    face = s3d.Frame((0, pitch / 2 + thickness / 2, crown_z), (0, 1, 0))
    ear = s3d.hole(ear, pivot_d, on=face)
    bore_x = width / 4
    bore_z = -0.5
    ear = s3d.hole(
        ear, lower_d, on=s3d.Frame((bore_x, pitch / 2 + thickness / 2, bore_z), (0, 1, 0))
    )
    radius = nut_flat / math.sqrt(3)
    recess = s3d.poly(
        [
            (bore_x - radius, bore_z),
            (bore_x - radius / 2, bore_z + nut_flat / 2),
            (width, bore_z + nut_flat / 2),
            (width, bore_z - nut_flat / 2),
            (bore_x - radius / 2, bore_z - nut_flat / 2),
        ]
    )
    slot = s3d.at(s3d.extrude("nut_slot", recess, slot_t, both=True), rx=90, y=pitch / 2)
    return s3d.cut(ear, slot)


def bevel_bridge(base, width, deck, span, bevel):
    profile = s3d.poly([(width / 2 - bevel, deck), (width / 2, deck - bevel), (width / 2, deck)])
    tool = s3d.at(s3d.extrude("bridge_bevel", profile, span, both=True), rx=90)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(base, tool, twin)
