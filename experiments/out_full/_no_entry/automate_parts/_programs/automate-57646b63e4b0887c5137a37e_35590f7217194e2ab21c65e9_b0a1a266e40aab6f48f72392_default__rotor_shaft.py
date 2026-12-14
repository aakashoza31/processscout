import math

import sand3d as s3d


def rotor_shaft_alone():
    b0 = rotor_shaft_body()
    return s3d.assembly("rotor_shaft_alone", b0)


def rotor_shaft_body():
    return s3d.group(
        "rotor_shaft_body",
        s3d.transform(rotor_shaft("rotor_shaft"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def rotor_shaft(name, diameter=5, length=10, flat_z=1, flat_y=1.5):
    shaft = s3d.at(s3d.cylinder(name, diameter, length), z=-length / 2)
    lower_length = length / 2 + flat_z
    tool = s3d.extrude("flat_tool", s3d.rect(diameter * 2, diameter), lower_length, both=True)
    tool = s3d.at(tool, y=flat_y + diameter / 2, z=(flat_z - length / 2) / 2)
    other = s3d.transform(s3d.copy(tool), mirror="y")
    s3d.cut(shaft, tool, other)
    return shaft
