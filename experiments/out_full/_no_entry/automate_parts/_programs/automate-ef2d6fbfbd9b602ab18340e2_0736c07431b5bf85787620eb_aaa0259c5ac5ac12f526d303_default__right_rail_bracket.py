import math

import sand3d as s3d


def right_rail_bracket_alone():
    b0 = right_rail_bracket_body()
    return s3d.assembly("right_rail_bracket_alone", b0)


def right_rail_bracket_body():
    return s3d.group(
        "right_rail_bracket_body",
        s3d.transform(right_rail_bracket("right_rail_bracket"), x=0, y=0, z=45.5, rx=0, ry=0, rz=0),
    )


def right_rail_bracket(
    name,
    width=25,
    length=120,
    height=91,
    shoulder_height=30,
    step=5,
    pitch=90,
    bolt_d=9,
    counter_d=14.5,
    counter_depth=9,
    pilot_d=5,
    base_d=6.8,
    base_depth=25.75,
    pilot_depth=20,
):
    lower_h = height - shoulder_height
    lower = s3d.at(
        s3d.extrude(name, s3d.rect(width, length), lower_h, both=True), z=-shoulder_height / 2
    )
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(width - step, length), shoulder_height, both=True),
        x=-step / 2,
        z=lower_h / 2,
    )
    part = s3d.join(lower, upper)
    bolt_z = height / 2 - shoulder_height / 2
    part = cross_bores(part, width, pitch, bolt_z, bolt_d, counter_d, counter_depth, pilot_d)
    part = bottom_bores(part, height, pitch, base_d, base_depth, pilot_d, pilot_depth)
    return part


def cross_bores(part, width, pitch, z, diameter, counter_d, counter_depth, pilot_d):
    entry = s3d.Frame((-width / 2, 0, z), normal=(-1, 0, 0))
    part = s3d.hole(
        part, diameter, on=s3d.grid(2, 1, pitch, on=entry), cbore=(counter_d, counter_depth)
    )
    return s3d.hole(part, pilot_d, on=entry)


def bottom_bores(part, height, pitch, diameter, depth, pilot_d, pilot_depth):
    entry = s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1))
    part = s3d.hole(part, diameter, on=s3d.grid(1, 2, 0, pitch, on=entry), depth=depth)
    return s3d.hole(part, pilot_d, on=entry, depth=pilot_depth)
