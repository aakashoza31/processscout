import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=55.8, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    width=30.48,
    thickness=3.81,
    height=111.61,
    pitch=28.575,
    crown_z=45.155,
    ear_z=-46.285,
    hole_z=19.44,
    slot_z=33.73,
    ear_angle=20,
):
    stem = width / 2
    half = stem / 2
    radius = stem * 2 / 3
    shift = radius - half
    crown_angle = math.degrees(math.acos(shift / radius))
    bottom = -height / 2
    ear_dx = half * math.cos(math.radians(ear_angle))
    ear_dz = half * math.sin(math.radians(ear_angle))
    outline = s3d.poly(
        [
            (-half + thickness / 2, bottom),
            (half - thickness / 2, bottom),
            s3d.arc(center=(half, bottom), r=thickness / 2, start=180, end=90),
            (half + ear_dx, ear_z - ear_dz),
            s3d.arc(center=(half, ear_z), r=half, start=-ear_angle, end=ear_angle),
            (half, ear_z + half + thickness / 2),
            s3d.arc(
                center=(half, ear_z + half + thickness / 2), r=thickness / 2, start=-90, end=-270
            ),
            (half, crown_z),
            s3d.arc(center=(-shift, crown_z), r=radius, start=0, end=crown_angle),
            s3d.arc(center=(shift, crown_z), r=radius, start=180 - crown_angle, end=180),
            (-half, ear_z + half + thickness),
            s3d.arc(
                center=(-half, ear_z + half + thickness / 2), r=thickness / 2, start=90, end=-90
            ),
            (-half - ear_dx, ear_z + ear_dz),
            s3d.arc(center=(-half, ear_z), r=half, start=180 - ear_angle, end=180 + ear_angle),
            (-half, bottom + thickness / 2),
            s3d.arc(center=(-half, bottom), r=thickness / 2, start=90, end=0),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return perforations(plate, thickness, stem, pitch, ear_z, hole_z, slot_z)


def perforations(plate, t, stem, pitch, ear_z, hole_z, slot_z):
    face = s3d.Frame((0, 0, hole_z), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(plate, t * 4 / 3, on=s3d.grid(1, 3, 0, pitch, on=face))
    ear_frame = s3d.Frame((0, 0, ear_z), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(plate, t * 5 / 3, on=s3d.grid(2, 1, stem, 0, on=ear_frame))
    s3d.hole(plate, t * 4 / 3, on=ear_frame.move(y=-t * 4 / 3))
    slot_frame = s3d.Frame((0, t / 2, slot_z - pitch), normal=(0, 1, 0), up=(0, 0, 1)).turn(rz=90)
    s3d.pocket(plate, s3d.slot(stem, stem / 2), depth=t, on=s3d.grid(3, 1, pitch, 0, on=slot_frame))
    return plate
