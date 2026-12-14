import math

import sand3d as s3d


def motor_housing_alone():
    b0 = motor_housing_body()
    return s3d.assembly("motor_housing_alone", b0)


def motor_housing_body():
    return s3d.group(
        "motor_housing_body",
        s3d.transform(motor_housing("motor_housing"), x=0, y=0, z=20.5, rx=0, ry=0, rz=0),
    )


def motor_housing(
    name,
    width=20,
    depth=28,
    height=41,
    outer_d=23,
    bore_d=21,
    axis_z=9,
    support_d=8,
    support_bore=7,
    support_z=-7,
    flare_r=5,
    flare_z=1.33,
    ear_t=2,
    ear_hole=2,
):
    base_z = support_z + support_d / 2 - 0.5
    outline = s3d.poly(
        [
            (-depth / 2, base_z),
            (depth / 2, base_z),
            (depth / 2, flare_z - flare_r * 0.866),
            s3d.arc((depth / 2 + flare_r / 2, flare_z), flare_r, 240, 180),
            (outer_d / 2, axis_z),
            s3d.arc((0, axis_z), outer_d / 2, 0, 180),
            (-outer_d / 2, flare_z),
            s3d.arc((-depth / 2 - flare_r / 2, flare_z), flare_r, 0, -60),
            (-depth / 2, base_z),
        ]
    )
    body = s3d.extrude(name, outline, width, both=True)
    body = s3d.at(body, rx=90, rz=90)
    body = arch_bore(body, bore_d, axis_z)
    profile = s3d.poly(
        [
            (-width / 2, base_z),
            (width / 2, base_z),
            (width / 2, base_z - 1),
            (support_d * 0.3125, support_z - support_d * 0.39),
            s3d.arc((0, support_z), support_d / 2, -51.32, -128.68),
            (-width / 2, base_z - 1),
        ]
    )
    support = s3d.at(s3d.extrude("support", profile, depth, both=True), rx=90)
    body = s3d.join(body, support)
    body = s3d.hole(body, support_bore, on=s3d.Frame((0, depth / 2, support_z), (0, 1, 0)))
    ear_radius = ear_hole / 2 + 0.5
    ear_z = -height / 2 + ear_radius
    ear_profile = s3d.poly(
        [
            (-support_d / 2, support_z),
            (support_d / 2, support_z),
            (ear_radius, ear_z),
            s3d.arc((0, ear_z), ear_radius, 0, -180),
            (-support_d / 2, support_z),
        ]
    )
    ear = s3d.at(s3d.extrude("ear", ear_profile, ear_t, both=True), rx=90, y=(depth - ear_t) / 2)
    body = s3d.join(body, ear)
    return s3d.hole(body, ear_hole, on=s3d.Frame((0, depth / 2, ear_z), (0, 1, 0)))


def arch_bore(body, diameter, z):
    return s3d.hole(body, diameter, on=s3d.Frame((0, 0, z), (1, 0, 0)))
