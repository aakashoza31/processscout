import math

import sand3d as s3d


def part_j_alone():
    b0 = part_j_body()
    return s3d.assembly("part_j_alone", b0)


def part_j_body():
    return s3d.group(
        "part_j_body",
        s3d.transform(part_j("part_j"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def part_j(name, width=127, depth=101.6, height=76.2, wall=8.89, slope=0.48, window_base=-21.0):
    half_top = width / 2 - height * slope
    outline = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (half_top, height / 2),
            (-half_top, height / 2),
        ]
    )
    frame = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    return open_frame(frame, width, depth, height, wall, slope, window_base)


def open_frame(frame, width, depth, height, wall, slope, window_base):
    lower = -height / 2 + wall
    upper = height / 2 - wall
    inset = wall * (1 + slope * slope) ** 0.5
    low_x = width / 2 - wall * slope - inset
    high_x = width / 2 - (height - wall) * slope - inset
    opening = s3d.poly([(-low_x, lower), (low_x, lower), (high_x, upper), (-high_x, upper)])
    tool = s3d.at(s3d.extrude("end opening", opening, depth * 2, both=True), rx=90)
    frame = s3d.cut(frame, tool)
    top_intercept = upper - slope * (width / 2 - (upper + height / 2) * slope)
    bottom_intercept = window_base - slope * (width / 2 - (window_base + height / 2) * slope)
    profile = s3d.poly(
        [
            (0, bottom_intercept),
            (width, bottom_intercept + slope * width),
            (width, top_intercept + slope * width),
            (0, top_intercept),
        ]
    )
    window_tool = s3d.at(s3d.extrude("side window", profile, depth - 2 * wall, both=True), rx=90)
    mirrored = s3d.transform(s3d.copy(window_tool), mirror="x")
    frame = s3d.cut(frame, window_tool, mirrored)
    bottom_tool = s3d.at(
        s3d.extrude(
            "bottom opening", s3d.rect(width - 2 * wall, depth - 2 * wall), wall * 2, both=True
        ),
        z=-height / 2,
    )
    return s3d.cut(frame, bottom_tool)
