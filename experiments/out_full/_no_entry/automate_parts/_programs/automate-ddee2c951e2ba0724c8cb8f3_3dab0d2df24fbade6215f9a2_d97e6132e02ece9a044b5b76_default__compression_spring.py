import math

import sand3d as s3d


def compression_spring_alone():
    b0 = compression_spring_body()
    return s3d.assembly("compression_spring_alone", b0)


def compression_spring_body():
    return s3d.group(
        "compression_spring_body",
        s3d.transform(
            compression_spring("compression_spring"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0
        ),
    )


def compression_spring(name, d=9.144, h=38.1, wire_d=1.27, turns=15):
    mean_d = d - wire_d
    pitch = (h - 3 * wire_d) / turns
    lower = spring_turn(name, mean_d, wire_d, wire_d, wire_d)
    middle = spring_turn("active", mean_d, wire_d, pitch, turns * pitch)
    middle = s3d.at(middle, z=wire_d)
    upper = spring_turn("upper", mean_d, wire_d, wire_d, wire_d)
    upper = s3d.at(upper, z=wire_d + turns * pitch)
    spring = s3d.join(lower, middle, upper)
    return s3d.at(spring, z=-(h - wire_d) / 2)


def spring_turn(name, mean_d, wire_d, pitch, height):
    return s3d.wire(name, s3d.helix(mean_d, pitch, height), wire_d)
