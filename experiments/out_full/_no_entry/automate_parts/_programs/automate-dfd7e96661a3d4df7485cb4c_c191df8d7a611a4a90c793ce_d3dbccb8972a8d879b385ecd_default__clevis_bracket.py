import math

import sand3d as s3d


def clevis_bracket_alone():
    b0 = clevis_bracket_body()
    return s3d.assembly("clevis_bracket_alone", b0)


def clevis_bracket_body():
    return s3d.group(
        "clevis_bracket_body",
        s3d.transform(clevis_bracket("clevis_bracket"), x=0, y=0, z=13.5, rx=0, ry=0, rz=0),
    )


def clevis_bracket(
    name, width=18, length=40, height=27, wall=1, floor=2, hole_d=6, roof=10, bore_z=7.5
):
    half_w = width / 2
    half_h = height / 2
    inner = half_w - wall
    profile = s3d.poly(
        [
            (-half_w, -half_h),
            (half_w, -half_h),
            (half_w, half_h),
            (inner, half_h),
            (inner, -half_h + 2 * floor),
            (inner - floor, -half_h + floor),
            (-(inner - floor), -half_h + floor),
            (-inner, -half_h + 2 * floor),
            (-inner, half_h),
            (-half_w, half_h),
        ]
    )
    part = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    part = slope_ends(part, width, length, height, roof)
    return pin_bore(part, width, hole_d, bore_z)


def slope_ends(part, width, length, height, roof):
    end = length / 2
    top = height / 2
    outline = s3d.poly(
        [
            (-end, -top),
            (end, -top),
            (end, top - roof),
            (end - roof, top),
            (-end + roof, top),
            (-end, top - roof),
        ]
    )
    envelope = s3d.at(s3d.extrude("roof envelope", outline, width, both=True), rx=90, rz=90)
    return s3d.intersect(part, envelope)


def pin_bore(part, width, diameter, elevation):
    return s3d.hole(part, diameter, on=s3d.Frame((width / 2, 0, elevation), normal=(1, 0, 0)))
