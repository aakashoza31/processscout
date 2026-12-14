import math

import sand3d as s3d


def axle_alone():
    b0 = axle_body()
    return s3d.assembly("axle_alone", b0)


def axle_body():
    return s3d.group(
        "axle_body",
        s3d.transform(axle("axle"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def axle(name, length=8, diameter=4, tip_diameter=2.5, socket_depth=1.5, socket_flats=2):
    tip_length = (diameter - tip_diameter) / 2
    shaft_length = length - tip_length
    shaft = s3d.extrude(name, s3d.circle(diameter), shaft_length, both=True)
    shaft = s3d.at(shaft, x=-tip_length / 2, ry=90)
    tip = s3d.cone("tip", diameter, tip_length, d2=tip_diameter)
    tip = s3d.at(tip, x=length / 2 - tip_length, ry=90)
    part = s3d.join(shaft, tip)
    return hex_socket(part, socket_flats, socket_depth)


def hex_socket(part, flats, depth):
    frame = s3d.bbox(part, "-X").turn(rz=15)
    return s3d.pocket(
        part, s3d.polygon(6, flats / math.cos(math.radians(30))), depth=depth, on=frame
    )
