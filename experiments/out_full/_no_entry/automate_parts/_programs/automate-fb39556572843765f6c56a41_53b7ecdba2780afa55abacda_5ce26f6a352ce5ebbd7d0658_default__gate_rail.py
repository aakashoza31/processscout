import math

import sand3d as s3d


def gate_rail_alone():
    b0 = gate_rail_body()
    return s3d.assembly("gate_rail_alone", b0)


def gate_rail_body():
    return s3d.group(
        "gate_rail_body",
        s3d.transform(gate_rail("gate_rail"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def gate_rail(name, length=2110, width=50, thickness=10):
    rail = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(rail, 20, on=(-1025.16, 0), depth=thickness)
    return rail
