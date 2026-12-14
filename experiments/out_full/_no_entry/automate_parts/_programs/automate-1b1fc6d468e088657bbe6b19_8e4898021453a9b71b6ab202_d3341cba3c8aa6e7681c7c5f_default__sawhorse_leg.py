import math

import sand3d as s3d


def sawhorse_leg_alone():
    b0 = sawhorse_leg_body()
    return s3d.assembly("sawhorse_leg_alone", b0)


def sawhorse_leg_body():
    return s3d.group(
        "sawhorse_leg_body",
        s3d.transform(sawhorse_leg("sawhorse_leg"), x=0, y=0, z=425.15, rx=0, ry=0, rz=0),
    )


def sawhorse_leg(
    name,
    w=38.1,
    d=372.34,
    h=850.3,
    board=88.9,
    notch_depth=76.2,
    rebate=59.16,
    bevel=15.875,
    slope=20,
    bore_d=12.7,
    bore_y=-107.96,
    bore_z=296.61,
):
    y0 = -d / 2
    y1 = d / 2
    z0 = -h / 2
    z1 = h / 2
    shoulder = z1 - notch_depth
    span = board / math.cos(math.radians(slope))
    gradient = math.tan(math.radians(slope))
    trim = (h - (d - span) / gradient) / 2
    left_start = z1 - trim
    right_start = z0 + trim
    bottom_inside = y0 + (left_start - z0) * gradient
    shoulder_end = y1 - (shoulder - right_start) * gradient
    outline = [
        (y0, z1 - bevel),
        (y0 + bevel, z1),
        (y0 + rebate, z1),
        (y0 + rebate, shoulder),
        (shoulder_end, shoulder),
        (y1, right_start),
        (y1, z0),
        (bottom_inside, z0),
        (y0, left_start),
    ]
    profile = s3d.poly([(-z, y) for y, z in outline])
    leg = s3d.at(s3d.extrude(name, profile, w, both=True), ry=90)
    return pivot_bore(leg, bore_d, bore_y, bore_z)


def pivot_bore(leg, diameter, y, z):
    return s3d.hole(leg, diameter, on=s3d.Frame(origin=(0, y, z), normal=(1, 0, 0)))
