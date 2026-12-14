import math

import sand3d as s3d


def roller_axle_alone():
    b0 = roller_axle_body()
    return s3d.assembly("roller_axle_alone", b0)


def roller_axle_body():
    return s3d.group(
        "roller_axle_body",
        s3d.transform(roller_axle("roller_axle"), x=0, y=0, z=5.78, rx=0, ry=0, rz=0),
    )


def roller_axle(name, width=10, length=19, shaft_d=6, shaft_length=10, rear_length=5):
    front_length = length - shaft_length - rear_length
    rear = axle_end(name, width, rear_length)
    rear = s3d.at(rear, y=(-length + rear_length) / 2)
    front = axle_end(name + "_end", width, front_length)
    front = s3d.at(front, y=(length - front_length) / 2)
    shaft = s3d.extrude(name + "_shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, rx=90, y=(rear_length - front_length) / 2)
    return s3d.join(rear, front, shaft)


def axle_end(name, width, length):
    diameter = width / math.cos(math.radians(30))
    end = s3d.extrude(name, s3d.polygon(6, diameter), length, both=True)
    return s3d.at(end, rx=90, ry=90)
