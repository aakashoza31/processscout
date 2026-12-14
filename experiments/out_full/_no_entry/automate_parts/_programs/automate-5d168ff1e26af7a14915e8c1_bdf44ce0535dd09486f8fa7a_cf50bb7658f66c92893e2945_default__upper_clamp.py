import math

import sand3d as s3d


def upper_clamp_alone():
    b0 = upper_clamp_body()
    return s3d.assembly("upper_clamp_alone", b0)


def upper_clamp_body():
    return s3d.group(
        "upper_clamp_body",
        s3d.transform(upper_clamp("upper_clamp"), x=0, y=0, z=26.61, rx=0, ry=0, rz=0),
    )


def upper_clamp(
    name,
    length=107.78,
    width=40.03,
    height=53.22,
    thickness=7.25,
    slope=6.36,
    hinge_x=28.27,
    hinge_z=-20.59,
    hinge_d=12.01,
    pin_d=6,
    hinge_pitch=11.66,
    groove_d=4,
    groove_pitch=8,
    screw_d=10.48,
    land_d=14,
):
    left = -length / 2
    top = height / 2
    radius = 170.9 / 2
    cx, cz = 13.37, -96.64
    a = math.degrees(math.acos((length / 2 - cx) / radius))
    side = s3d.poly(
        [
            (left, -10.75),
            (-49.7, top),
            (-45.7, top - 0.7),
            (-48.9, -4.3),
            (
                cx + radius * math.cos(math.radians(81.5)),
                cz + radius * math.sin(math.radians(81.5)),
            ),
            s3d.arc(center=(cx, cz), r=radius, start=81.5, end=a),
            (length / 2, hinge_z),
            (hinge_x, hinge_z),
            (left, -10.75),
        ]
    )
    part = s3d.at(s3d.extrude(name, side, width, both=True), rx=90)
    normal = (math.sin(math.radians(slope)), 0, math.cos(math.radians(slope)))
    screw_frame = s3d.Frame(origin=(-35.58, 0, 0), normal=normal)
    land = s3d.extrude("screw_land", s3d.circle(land_d), -height, on=screw_frame)
    land = s3d.intersect(land, s3d.copy(part))
    part = add_grooves(part, groove_d, groove_pitch, slope)
    part = s3d.join(part, land)
    part = add_hinge(part, hinge_x, hinge_z, hinge_d, pin_d, width, hinge_pitch)
    part = s3d.hole(part, screw_d, on=screw_frame)
    slot_frame = s3d.Frame(
        origin=(-52, 0, top - 6),
        normal=(-math.cos(math.radians(slope)), 0, math.sin(math.radians(slope))),
        up=(0, 0, 1),
    )
    part = s3d.pocket(part, s3d.slot(width - 6, 3), on=slot_frame, depth=thickness * 2)
    return part


def add_grooves(part, diameter, pitch, slope):
    frame = s3d.Frame(
        origin=(-15, 0, -8),
        normal=(math.sin(math.radians(slope)), 0, math.cos(math.radians(slope))),
        up=(0, 1, 0),
    )
    return s3d.pocket(
        part,
        s3d.rect(68, diameter, r=diameter / 2),
        depth=diameter,
        on=s3d.grid(1, 4, 0, pitch, on=frame),
    )


def add_hinge(part, x, z, diameter, bore, width, pitch):
    knuckle = s3d.extrude("knuckle", s3d.circle(diameter), width - 3 * pitch, both=True)
    knuckles = s3d.at(knuckle, on=s3d.grid(1, 4, 0, pitch), rx=90, x=x, z=z)
    part = s3d.join(part, knuckles)
    return s3d.hole(part, bore, on=s3d.Frame(origin=(x, 0, z), normal=(0, 1, 0)))
