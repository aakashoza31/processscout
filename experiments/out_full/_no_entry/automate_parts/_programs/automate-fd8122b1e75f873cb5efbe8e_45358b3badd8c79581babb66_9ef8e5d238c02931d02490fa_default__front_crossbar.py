import math

import sand3d as s3d


def front_crossbar_alone():
    b0 = front_crossbar_body()
    return s3d.assembly("front_crossbar_alone", b0)


def front_crossbar_body():
    return s3d.group(
        "front_crossbar_body",
        s3d.transform(front_crossbar("front_crossbar"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def front_crossbar(name, length=75, width=10, height=5):
    end_length = 22.5
    middle_length = length - 2 * end_length
    recess = 2
    end = s3d.extrude("end", s3d.rect(end_length, width), height)
    left = s3d.at(s3d.copy(end), x=-(length - end_length) / 2)
    right = s3d.at(s3d.copy(end), x=(length - end_length) / 2)
    middle = s3d.extrude("middle", s3d.rect(middle_length, width), height - recess)
    s3d.join(left, middle, right)
    return s3d.at(left, z=-2.5)
