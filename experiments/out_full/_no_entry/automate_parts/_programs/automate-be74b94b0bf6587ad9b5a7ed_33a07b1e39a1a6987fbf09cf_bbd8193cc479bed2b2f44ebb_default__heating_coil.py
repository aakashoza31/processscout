import math

import sand3d as s3d


def heating_coil_alone():
    b0 = heating_coil_body()
    return s3d.assembly("heating_coil_alone", b0)


def heating_coil_body():
    return s3d.group(
        "heating_coil_body",
        s3d.transform(heating_coil("heating_coil"), x=0, y=0, z=780.08, rx=0, ry=0, rz=0),
    )


def heating_coil(name, d=664.5, height=1560.16):
    wire_d = d / 16
    radius = (d - wire_d) / 2
    turns = 11
    pitch = height / turns
    path = s3d.helix(2 * radius, pitch, height - wire_d)
    coil = s3d.wire(name, path, wire_d)
    return s3d.at(coil, z=-height / 2 + wire_d / 2)
