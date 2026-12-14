import math

import sand3d as s3d


def lower_clamp_alone():
    b0 = lower_clamp_body()
    return s3d.assembly("lower_clamp_alone", b0)


def lower_clamp_body():
    return s3d.group(
        "lower_clamp_body",
        s3d.transform(lower_clamp("lower_clamp"), x=0, y=0, z=26.59, rx=0, ry=0, rz=0),
    )


def lower_clamp(
    name,
    w=107.76,
    d=40,
    h=53.19,
    hinge_x=28.27,
    hinge_z=20.59,
    hinge_d=12.01,
    bore_d=6,
    pitch=11.85,
    radius=85.45,
    curve_x=13.37,
    curve_z=96.64,
    wall=4,
    groove_length=68.2,
    groove_pitch=8,
    lug_length=5.83,
    clearance_d=13,
    clearance_pitch=11.52,
):
    left = -w / 2
    right = w / 2
    end_x = curve_x + math.sqrt(radius**2 - (curve_z - hinge_z) ** 2)
    end_angle = 360 - math.degrees(math.acos((end_x - curve_x) / radius))
    outline = s3d.poly(
        [
            (left, 10.74),
            (hinge_x, 19.79),
            (right, hinge_z),
            (end_x, hinge_z),
            s3d.arc(center=(curve_x, curve_z), r=radius, start=end_angle, end=270),
            (left + wall, 4.1),
            (left + 7, -h / 2 + 1),
            (left + 3, -h / 2),
        ]
    )
    part = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    part = add_knuckles(
        part, hinge_x, hinge_z, hinge_d, bore_d, pitch, lug_length, d, clearance_d, clearance_pitch
    )
    part = underside_reliefs(part, left, groove_length, groove_pitch, wall)
    slot_frame = s3d.Frame((left - wall, 0, -h / 2 + wall * 2), normal=(-1, 0, 0))
    return s3d.pocket(part, s3d.slot(d - wall * 2, wall), depth=wall * 4, on=slot_frame)


def add_knuckles(part, x, z, diameter, bore, pitch, length, depth, clearance_d, clearance_pitch):
    knuckle = s3d.extrude("knuckle", s3d.circle(diameter), length, both=True)
    knuckles = s3d.at(knuckle, on=s3d.grid(1, 3, 0, pitch), rx=90, x=x, z=z)
    part = s3d.join(part, knuckles)
    gap = clearance_pitch - length
    frames = s3d.grid(1, 4, 0, clearance_pitch).move(x=x, z=z, y=-gap / 2).turn(rx=90)
    part = s3d.hole(part, clearance_d, depth=gap, on=frames)
    return s3d.hole(part, bore, on=s3d.Frame((x, -depth / 2, z), normal=(0, -1, 0)))


def underside_reliefs(part, left, length, pitch, width):
    slope = math.degrees(math.atan(0.11 / 0.99))
    cutter = s3d.extrude("relief", s3d.rect(width * 2, width, r=width / 4), length, both=True)
    cutters = s3d.at(cutter, on=s3d.grid(1, 4, 0, pitch), ry=90 - slope, x=left + length / 2, z=7.5)
    return s3d.cut(part, cutters)
