import math

import sand3d as s3d


def end_rail_alone():
    b0 = end_rail_body()
    return s3d.assembly("end_rail_alone", b0)


def end_rail_body():
    return s3d.group(
        "end_rail_body",
        s3d.transform(end_rail("end_rail"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def end_rail(name, width=4.76, length=450.85, height=50.8):
    large_d = 22.23
    small_d = 6.53
    large_y = 179.39
    small_y = 217.49
    large_z = -9.52
    small_z = 17.46
    rail = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    large_tool = s3d.extrude("large_bore", s3d.circle(large_d), width, both=True)
    small_tool = s3d.extrude("small_bore", s3d.circle(small_d), width, both=True)
    large_a = s3d.at(s3d.copy(large_tool), y=-large_y, z=large_z, ry=90)
    large_b = s3d.at(large_tool, y=large_y, z=large_z, ry=90)
    small_a = s3d.at(s3d.copy(small_tool), y=-small_y, z=small_z, ry=90)
    small_b = s3d.at(small_tool, y=small_y, z=small_z, ry=90)
    s3d.cut(rail, large_a, large_b, small_a, small_b)
    return rail
