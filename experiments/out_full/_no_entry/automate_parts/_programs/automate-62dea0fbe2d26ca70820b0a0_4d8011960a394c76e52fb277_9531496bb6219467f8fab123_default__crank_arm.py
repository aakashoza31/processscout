import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def crank_arm(name, diameter=76.2, thickness=25.4, chord_angle=20):
    radius = diameter / 2
    chord_distance = radius * math.cos(math.radians(45))
    blank = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    return clip_chords(blank, diameter, thickness, chord_distance, chord_angle)


def clip_chords(blank, diameter, thickness, distance, angle):
    cutter = s3d.extrude("clip", s3d.rect(diameter * 2, diameter), thickness * 2, both=True)
    cutter = s3d.at(cutter, y=distance + diameter / 2)
    cutter = s3d.transform(cutter, rz=angle)
    opposite = s3d.transform(s3d.copy(cutter), rz=180)
    return s3d.cut(blank, cutter, opposite)
