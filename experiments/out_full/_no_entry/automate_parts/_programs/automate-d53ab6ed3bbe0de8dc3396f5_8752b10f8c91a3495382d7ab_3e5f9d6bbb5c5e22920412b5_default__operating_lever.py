import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def operating_lever(
    name,
    width=25.4,
    length=63.5,
    thickness=19.05,
    nose_d=15.88,
    wall=3.175,
    pivot_y=-18.53,
    nose_y=24.34,
    bend_y=-4.89,
    roof_angle=20,
):
    lever = lever_blank(name, width, nose_d, pivot_y, nose_y, thickness)
    roof = roof_limit("roof", width, length, thickness, bend_y, width / 2, roof_angle)
    lever = s3d.intersect(lever, roof)
    cavity = lever_blank("cavity", width - 2 * wall, nose_d - 2 * wall, pivot_y, nose_y, thickness)
    inner_roof = roof_limit(
        "inner_roof", width, length, thickness, bend_y, width / 2 - wall, roof_angle
    )
    cavity = s3d.intersect(cavity, inner_roof)
    nose_core = s3d.at(
        s3d.extrude("nose_core", s3d.circle(nose_d), thickness * 2, both=True), y=nose_y
    )
    cavity = s3d.cut(cavity, nose_core)
    lever = s3d.cut(lever, cavity)
    boss = s3d.at(
        s3d.cylinder("pivot_boss", width / 2, thickness - wall), y=pivot_y, z=-thickness / 2
    )
    lever = s3d.join(lever, boss)
    lever = pivot_holes(lever, wall * 2, nose_d - 2 * wall, pivot_y, nose_y)
    return lever


def lever_blank(name, large_d, small_d, low_y, high_y, height):
    body = s3d.extrude(
        name,
        s3d.poly(
            [
                (-large_d / 2, low_y),
                (large_d / 2, low_y),
                (small_d / 2, high_y),
                (-small_d / 2, high_y),
            ]
        ),
        height,
        both=True,
    )
    low = s3d.at(s3d.extrude("heel", s3d.circle(large_d), height, both=True), y=low_y)
    high = s3d.at(s3d.extrude("tip", s3d.circle(small_d), height, both=True), y=high_y)
    return s3d.join(body, low, high)


def roof_limit(name, width, length, height, bend_y, radius, angle):
    center_z = height / 2 - width / 2
    a = math.radians(angle)
    end_y = bend_y + radius * math.sin(a)
    end_z = center_z + radius * math.cos(a)
    outline = s3d.poly(
        [
            (-length, -height),
            (length, -height),
            (length, end_z - (length - end_y) * math.tan(a)),
            (end_y, end_z),
            s3d.arc(center=(bend_y, center_z), r=radius, start=90 - angle, end=90),
            (-length, center_z + radius),
        ]
    )
    return s3d.extrude(
        name, outline, width * 2, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    )


def pivot_holes(ob, pivot_d, nose_d, pivot_y, nose_y):
    ob = s3d.hole(ob, pivot_d, on=(0, pivot_y))
    return s3d.hole(ob, nose_d, on=(0, nose_y))
