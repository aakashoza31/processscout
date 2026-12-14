import math

import sand3d as s3d


def coil_spring_alone():
    b0 = coil_spring_body()
    return s3d.assembly("coil_spring_alone", b0)


def coil_spring_body():
    return s3d.group(
        "coil_spring_body",
        s3d.transform(coil_spring("coil_spring"), x=0, y=0, z=9.37, rx=0, ry=0, rz=0),
    )


def coil_spring(name, diameter=18.29, length=19.05, wire_d=1.6, end_pitch=1.8):
    coil_d = diameter - wire_d
    pitch = (length - 2 * end_pitch) / 3
    spring = spring_winding(name, coil_d, wire_d, pitch, end_pitch)
    spring = s3d.transform(spring, rx=90)
    spring = s3d.transform(spring, y=length / 2)
    clip = s3d.extrude("end planes", s3d.rect(diameter * 2, length), diameter * 2, both=True)
    return s3d.intersect(spring, clip)


def spring_winding(name, coil_d, wire_d, pitch, end_pitch):
    first = s3d.wire(name, s3d.helix(coil_d, end_pitch, end_pitch), wire_d)
    middle = s3d.at(
        s3d.wire("active coils", s3d.helix(coil_d, pitch, 3 * pitch), wire_d), z=end_pitch
    )
    last = s3d.at(
        s3d.wire("closed end", s3d.helix(coil_d, end_pitch, end_pitch), wire_d),
        z=end_pitch + 3 * pitch,
    )
    return s3d.join(first, middle, last)
