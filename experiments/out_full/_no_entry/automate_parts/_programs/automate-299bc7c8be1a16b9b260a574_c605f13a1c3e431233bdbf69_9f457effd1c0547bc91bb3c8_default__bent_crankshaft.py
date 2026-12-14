import math

import sand3d as s3d


def bent_crankshaft_alone():
    b0 = bent_crankshaft_body()
    return s3d.assembly("bent_crankshaft_alone", b0)


def bent_crankshaft_body():
    return s3d.group(
        "bent_crankshaft_body",
        s3d.transform(bent_crankshaft("bent_crankshaft"), x=0, y=0, z=16.32, rx=0, ry=0, rz=0),
    )


def bent_crankshaft(name, length=101.6, diameter=6.35, height=32.64):
    quarter = length / 4
    level = height * 0.58
    step = level / 3
    path = [
        (-length / 2, 0, level),
        (-quarter, 0, level),
        (-quarter, 0, step),
        (-quarter / 2, 0, step),
        (-quarter / 2, 0, -step),
        (quarter / 2, 0, -step),
        (quarter / 2, 0, step),
        (quarter, 0, step),
        (quarter, 0, level),
        (length / 2, 0, level),
    ]
    shaft = s3d.wire(name, path, diameter)
    return s3d.at(shaft, z=-height / 6)
