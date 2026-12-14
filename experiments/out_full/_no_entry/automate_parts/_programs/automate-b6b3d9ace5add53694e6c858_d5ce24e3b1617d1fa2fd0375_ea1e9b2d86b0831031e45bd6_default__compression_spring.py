import math

import sand3d as s3d


def compression_spring_alone():
    b0 = compression_spring_body()
    return s3d.assembly("compression_spring_alone", b0)


def compression_spring_body():
    return s3d.group(
        "compression_spring_body",
        s3d.transform(
            compression_spring("compression_spring"), x=0, y=0, z=46.75, rx=0, ry=0, rz=0
        ),
    )


def compression_spring(name, diameter=25.98, wire_d=3.5, rise=90, turns=8):
    spring = s3d.wire(name, s3d.helix(diameter, rise / turns, rise), wire_d)
    spring = s3d.transform(spring, z=-rise / 2 - wire_d / 4)
    seat = upper_seat(diameter, wire_d, rise / 2 - wire_d / 4)
    spring = s3d.join(spring, seat)
    return s3d.split(spring, s3d.Frame((0, 0, rise / 2 - wire_d / 4)), keep="below")


def upper_seat(diameter, wire_d, z):
    seat = s3d.wire("seat", s3d.arc(r=diameter / 2, start=0, end=180), wire_d)
    return s3d.at(seat, z=z)
