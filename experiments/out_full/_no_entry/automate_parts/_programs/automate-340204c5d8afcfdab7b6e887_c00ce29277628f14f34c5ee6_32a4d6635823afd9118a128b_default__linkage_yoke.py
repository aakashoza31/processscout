import math

import sand3d as s3d


def linkage_yoke_alone():
    b0 = linkage_yoke_body()
    return s3d.assembly("linkage_yoke_alone", b0)


def linkage_yoke_body():
    return s3d.group(
        "linkage_yoke_body",
        s3d.transform(linkage_yoke("linkage_yoke"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def linkage_yoke(
    name,
    width=70,
    thickness=15,
    height=120,
    ear_width=10,
    notch_width=20,
    notch_floor=-44,
    crown_height=35,
    crown_radius=5,
    bore=6,
    bore_spacing=104,
):
    end_z = (height - thickness) / 2
    inner_width = width - 2 * ear_width
    body = crown_section(name, inner_width, thickness, notch_floor, crown_height, crown_radius)
    lug = round_lug("outer_lug", ear_width, thickness, -end_z, end_z)
    lug = s3d.at(lug, x=(width - ear_width) / 2)
    twin = s3d.transform(s3d.copy(lug), mirror="x")
    lower_width = (inner_width - notch_width) / 2
    lower = round_lug("lower_lug", lower_width, thickness, -end_z, 0)
    lower = s3d.at(lower, x=(inner_width + notch_width) / 4)
    lower_twin = s3d.transform(s3d.copy(lower), mirror="x")
    body = s3d.join(body, lug, twin, lower, lower_twin)
    return cross_bores(body, bore, bore_spacing, width)


def crown_section(name, length, thickness, floor, top, radius):
    half = thickness / 2
    flat = half - radius
    spring = top - radius
    profile = s3d.poly(
        [
            (-half, floor),
            (half, floor),
            (half, spring),
            s3d.arc(center=(flat, spring), r=radius, start=0, end=90),
            (-flat, top),
            s3d.arc(center=(-flat, spring), r=radius, start=90, end=180),
            (-half, floor),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90, rz=90)


def round_lug(name, length, diameter, bottom, top):
    r = diameter / 2
    profile = s3d.poly(
        [
            (-r, bottom),
            s3d.arc(center=(0, bottom), r=r, start=180, end=360),
            (r, top),
            s3d.arc(center=(0, top), r=r, start=0, end=180),
            (-r, bottom),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90, rz=90)


def cross_bores(body, diameter, spacing, width):
    frame = s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0))
    return s3d.hole(body, diameter, on=s3d.grid(1, 2, 0, spacing, on=frame))
