import math

import sand3d as s3d


def end_bracket_alone():
    b0 = end_bracket_body()
    return s3d.assembly("end_bracket_alone", b0)


def end_bracket_body():
    return s3d.group(
        "end_bracket_body",
        s3d.transform(end_bracket("end_bracket"), x=0, y=0, z=20.64, rx=0, ry=0, rz=0),
    )


def end_bracket(
    name,
    w=32.13,
    d=12.7,
    h=41.28,
    neck=20.06,
    notch=16.9,
    shoulder=3.82,
    bevel=2.54,
    shoulder_run=4.19,
    relief=12.83,
    bore=6.35,
    counterbore=7.94,
    counter_depth=4.83,
    bore_z=-0.14,
    upper_bore=10.92,
    upper_z=11.11,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (-w / 2, shoulder - shoulder_run),
            (-w / 2 + shoulder_run, shoulder),
            (-neck / 2, shoulder),
            (-neck / 2, h / 2 - bevel),
            (-neck / 2 + bevel, h / 2),
            (neck / 2 - bevel, h / 2),
            (neck / 2, h / 2 - bevel),
            (neck / 2, shoulder),
            (w / 2 - shoulder_run, shoulder),
            (w / 2, shoulder - shoulder_run),
            (w / 2, -h / 2),
        ]
    )
    part = s3d.extrude(name, outline, d, both=True, on=s3d.Frame(normal=(0, -1, 0), up=(0, 0, 1)))
    bottom_clearance(part, notch, d, h, relief)
    bracket_bores(part, d, bore, counterbore, counter_depth, bore_z, upper_bore, upper_z)
    return part


def bottom_clearance(part, width, depth, height, relief):
    profile = s3d.poly(
        [
            (-depth / 2, -height / 2),
            (depth / 2, -height / 2),
            (depth / 2, -relief - depth / 2),
            (-depth / 2, -relief + depth / 2),
        ]
    )
    tool = s3d.extrude(
        "bottom clearance", profile, width, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    )
    s3d.cut(part, tool)


def bracket_bores(part, depth, bore, counterbore, counter_depth, bore_z, upper_bore, upper_z):
    s3d.hole(
        part,
        bore,
        on=s3d.Frame((0, depth / 2, bore_z), normal=(0, 1, 0)),
        cbore=(counterbore, counter_depth),
    )
    s3d.hole(part, upper_bore, on=s3d.Frame((0, depth / 2, upper_z), normal=(0, 1, 0)))
