import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=13.51, rx=0, ry=0, rz=0),
    )


def part_a(name, length=100.5, thickness=3, height=25, heel_radius=10.5, bore_d=4, hole_pitch=12):
    heel_x = -length / 2 + heel_radius
    bottom = -13.46
    top = bottom + height
    heel_z = bottom + heel_radius
    tip_x = length / 2
    flat_end = heel_x + hole_pitch
    tip_z = (top + bottom) / 2
    outline = s3d.poly(
        [
            (heel_x, bottom),
            s3d.arc(center=(heel_x, heel_z), r=heel_radius, start=270, end=90),
            (heel_x, top),
            (flat_end, top),
            s3d.spline([(flat_end, top), (12, 7.8), (tip_x, tip_z)], tangents=((1, 0), (1, -0.27))),
            s3d.spline(
                [(tip_x, tip_z), (12, -9.7), (flat_end, bottom)], tangents=((-1, -0.27), (-1, 0))
            ),
        ]
    )
    blade = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    blade = grind_blade(blade, flat_end, bottom, top, tip_x, tip_z, thickness, height)
    return drill_heel(blade, heel_x, heel_z, bore_d, hole_pitch, thickness)


def grind_blade(blade, start, bottom, top, tip, tip_z, t, h):
    bevel_z = bottom + h * 0.6
    sections = [
        s3d.station(start, 2 * (bevel_z - bottom), t, x=-bevel_z, n=1),
        s3d.station(0, 2 * (h * 0.68), t, x=-(bevel_z + h * 0.12), n=1),
        s3d.station(tip / 2, 2 * (h * 0.5), t, x=-(bevel_z + h * 0.22), n=1),
        s3d.station(tip, 0.01, 0.01, x=-tip_z, n=1),
    ]
    lower = s3d.at(s3d.loft("ground", *sections), ry=90)
    upper_profile = s3d.poly(
        [
            (start, bottom),
            (start, top + h),
            (tip, top + h),
            (tip, tip_z),
            (tip / 2, bevel_z + h * 0.22),
            (0, bevel_z + h * 0.12),
            (start, bevel_z),
        ]
    )
    upper = s3d.at(s3d.extrude("spine", upper_profile, t, both=True), rx=90)
    heel = s3d.at(
        s3d.extrude("heel mask", s3d.rect(h * 2, h * 2), t, both=True), rx=90, x=start - h
    )
    envelope = s3d.join(heel, upper, lower)
    return s3d.intersect(blade, envelope)


def drill_heel(blade, x, z, d, pitch, t):
    face = s3d.Frame((x, -t / 2, z), normal=(0, -1, 0))
    s3d.hole(blade, d, on=face)
    s3d.hole(blade, d * 0.75, on=s3d.grid(1, 2, 0, pitch, on=face), depth=t / 2)
    return blade
