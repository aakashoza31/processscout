import math

import sand3d as s3d


def pivot_base_alone():
    b0 = pivot_base_body()
    return s3d.assembly("pivot_base_alone", b0)


def pivot_base_body():
    return s3d.group(
        "pivot_base_body",
        s3d.transform(pivot_base("pivot_base"), x=0, y=0, z=8.25, rx=0, ry=0, rz=0),
    )


def pivot_base(name, diameter=24, height=16.5, plate=2.5, lug=2.6, gap=3.8, hole_d=3.3):
    bottom = -height / 2
    base_z = bottom + plate / 2
    ear_bottom = bottom + plate
    pivot_z = 3.25
    ear_radius = 5
    ear_height = pivot_z - ear_bottom
    base = s3d.at(s3d.extrude(name, s3d.circle(diameter), plate, both=True), z=base_z)
    s3d.hole(base, hole_d, depth=plate, on=[(0, 9), (-7.79, -4.5), (7.79, -4.5)])
    ears = []
    for x in (-4.5, 1.9):
        middle = x + lug / 2
        stem = s3d.at(
            s3d.extrude(
                name + "_stem", s3d.rect(lug, 2 * ear_radius), ear_height + 0.02, both=True
            ),
            x=middle,
            z=(ear_bottom + pivot_z) / 2,
        )
        crown = s3d.at(
            s3d.extrude(name + "_crown", s3d.circle(2 * ear_radius), lug, both=True),
            x=middle,
            z=pivot_z,
            ry=90,
        )
        ears.append(s3d.join(stem, crown))
    part = s3d.join(base, ears)
    s3d.hole(
        part,
        hole_d,
        on=[
            s3d.Frame((-3.2, 0, pivot_z), normal=(1, 0, 0)),
            s3d.Frame((3.2, 0, pivot_z), normal=(1, 0, 0)),
        ],
    )
    return part
