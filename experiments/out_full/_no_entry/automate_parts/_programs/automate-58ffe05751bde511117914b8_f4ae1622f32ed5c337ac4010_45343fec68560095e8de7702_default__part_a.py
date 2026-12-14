import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=2.8, rx=0, ry=0, rz=0),
    )


def part_a(name, diameter=5.6, length=36.2, bore_d=2, waist_length=21.6, flat_height=2.06):
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    shaft = s3d.at(shaft, rx=90)
    shaft = end_flats(shaft, diameter, length, waist_length, flat_height)
    return axial_bore(shaft, bore_d, length)


def end_flats(shaft, diameter, length, waist_length, flat_height):
    end_length = (length - waist_length) / 2
    cutter = s3d.at(
        s3d.box("flat cutter", diameter * 2, end_length, diameter),
        y=-(length + waist_length) / 4,
        z=flat_height,
    )
    lower = s3d.transform(s3d.copy(cutter), mirror="z")
    other = s3d.transform(s3d.copy(cutter), mirror="y")
    other_lower = s3d.transform(s3d.copy(lower), mirror="y")
    return s3d.cut(shaft, cutter, lower, other, other_lower)


def axial_bore(shaft, diameter, length):
    return s3d.hole(
        shaft, diameter, depth=length, on=s3d.Frame(origin=(0, length / 2, 0), normal=(0, 1, 0))
    )
