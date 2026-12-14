import math

import sand3d as s3d


def paddle_blade_alone():
    b0 = paddle_blade_body()
    return s3d.assembly("paddle_blade_alone", b0)


def paddle_blade_body():
    return s3d.group(
        "paddle_blade_body",
        s3d.transform(paddle_blade("paddle_blade"), x=0, y=0, z=31.4, rx=0, ry=0, rz=0),
    )


def paddle_blade(name, length=400.83, width=201.46, thickness=62.8):
    skin = thickness / 16
    blade = s3d.loft(
        name,
        s3d.station(0, width / 100, skin, y=thickness * 0.38, n=4),
        s3d.station(length * 0.05, width * 0.75, skin, y=thickness * 0.43, n=4),
        s3d.station(length * 0.15, width * 0.98, skin, y=thickness * 0.52, n=4),
        s3d.station(length * 0.25, width, skin, y=thickness * 0.62, n=4),
        s3d.station(length * 0.5, width * 0.80, skin, y=thickness * 0.80, n=4),
        s3d.station(length * 0.75, width * 0.47, skin * 2, y=thickness * 0.70, n=4),
        s3d.station(length, width * 0.14, thickness * 0.44, y=thickness * 0.38, n=4),
    )
    return s3d.at(blade, rx=90, y=length / 2, z=-thickness / 2)
