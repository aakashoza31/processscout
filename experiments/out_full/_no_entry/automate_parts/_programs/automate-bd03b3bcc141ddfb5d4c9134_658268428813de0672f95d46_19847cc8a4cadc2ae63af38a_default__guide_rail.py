import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=3.75, rx=0, ry=0, rz=0),
    )


def guide_rail(
    name,
    length=95.79,
    width=8.2,
    height=7.51,
    thickness=0.25,
    floor_length=80.37,
    floor_center=4.21,
    wall_height=5.25,
):
    bottom = -height / 2
    end = floor_center + floor_length / 2
    start = floor_center - floor_length / 2
    floor = s3d.at(
        s3d.extrude(name, s3d.rect(floor_length, width), thickness), x=floor_center, z=bottom
    )
    wall = rail_wall(length, width, height, thickness, wall_height, start, end)
    twin = s3d.transform(s3d.copy(wall), mirror="y")
    floor = s3d.join(floor, wall, twin)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(length / 2 - end, 1.8), thickness),
        x=(end + length / 2) / 2,
        z=bottom,
    )
    return s3d.join(floor, tongue)


def rail_wall(length, width, height, thickness, wall_height, start, end):
    low = -height / 2
    high = low + wall_height
    outline = s3d.poly(
        [
            (-length / 2, height / 2),
            (-length / 2, height / 2 - 2.8),
            (start, low),
            (end, low),
            (end + 1, high),
            (-31.5, high),
            (-39.5, height / 2),
        ]
    )
    wall = s3d.at(s3d.extrude("wall", outline, thickness), rx=90, y=-width / 2 + thickness)
    return wall_details(wall, width, thickness, height, high, low)


def wall_details(wall, width, thickness, height, high, low):
    wall = s3d.hole(wall, 1.7, on=s3d.Frame((-11, -width / 2, -1), normal=(0, -1, 0)))
    wall = s3d.hole(wall, 1.7, on=s3d.Frame((42.5, -width / 2, -0.5), normal=(0, -1, 0)))
    wall = s3d.hole(wall, 3.5, on=s3d.Frame((-45, -width / 2, height / 2), normal=(0, -1, 0)))
    wall = s3d.pocket(
        wall,
        s3d.rect(6, 3.25),
        depth=thickness * 2,
        on=s3d.Frame((10.5, -width / 2, low + 3.25 / 2), normal=(0, -1, 0), up=(0, 0, 1)),
    )
    return s3d.pocket(
        wall,
        s3d.rect(5.7, 2),
        depth=thickness * 2,
        on=s3d.Frame((31, -width / 2, high - 0.5), normal=(0, -1, 0), up=(0, 0, 1)),
    )
