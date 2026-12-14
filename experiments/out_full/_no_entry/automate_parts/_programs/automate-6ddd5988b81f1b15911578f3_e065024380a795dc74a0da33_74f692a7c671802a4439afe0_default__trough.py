import math

import sand3d as s3d


def trough_alone():
    b0 = trough_body()
    return s3d.assembly("trough_alone", b0)


def trough_body():
    return s3d.group(
        "trough_body",
        s3d.transform(trough("trough"), x=0, y=0, z=35.7, rx=0, ry=0, rz=0),
    )


def trough(name, length=346.08, width=130.18, height=71.39, wall=1.59, end_height=20):
    floor_z = -height / 2 + wall / 2
    wall_z = -height / 2 + wall + (height - wall) / 2
    floor = s3d.transform(s3d.extrude("floor", s3d.rect(length, width), wall, both=True), z=floor_z)
    side = s3d.transform(
        s3d.extrude("side", s3d.rect(length, wall), height - wall, both=True),
        y=width / 2 - wall / 2,
        z=wall_z,
    )
    other_side = s3d.transform(s3d.copy(side), mirror="y")
    end = s3d.transform(
        s3d.extrude("end", s3d.rect(wall, width - 2 * wall), end_height, both=True),
        x=length / 2 - wall / 2,
        z=floor_z + end_height / 2,
    )
    other_end = s3d.transform(s3d.copy(end), mirror="x")
    body = s3d.join(floor, side, other_side, end, other_end)
    return body
