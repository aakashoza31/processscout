import math

import sand3d as s3d


def fixed_wrench_alone():
    b0 = fixed_wrench_body()
    return s3d.assembly("fixed_wrench_alone", b0)


def fixed_wrench_body():
    return s3d.group(
        "fixed_wrench_body",
        s3d.transform(fixed_wrench("fixed_wrench"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def fixed_wrench(
    name,
    w=22,
    d=24,
    h=60,
    stem_w=16,
    neck_w=10,
    waist_w=10,
    shoulder_z=9,
    neck_z=15,
    slope_z=16,
    top_depth=7,
    groove_w=3.75,
    groove_depth=9,
    foot=5,
    socket_d=7,
    socket_depth=24,
    socket_y=2,
):
    low = -h / 2
    high = h / 2
    front_step = -d / 2 + 3
    band_front = -6.5
    band_back = 2.5
    profile = s3d.poly(
        [
            (-stem_w / 2, -d / 2),
            (stem_w / 2, -d / 2),
            (stem_w / 2, front_step),
            (waist_w / 2, front_step),
            (waist_w / 2, band_front),
            (w / 2, band_front),
            (w / 2, band_back),
            (stem_w / 2, band_back),
            (stem_w / 2, d / 2),
            (-stem_w / 2, d / 2),
            (-stem_w / 2, band_back),
            (-w / 2, band_back),
            (-w / 2, band_front),
            (-waist_w / 2, band_front),
            (-waist_w / 2, front_step),
            (-stem_w / 2, front_step),
        ]
    )
    part = s3d.extrude(name, profile, h, both=True)
    shoulder_profile = s3d.poly(
        [
            (-w / 2, low),
            (w / 2, low),
            (w / 2, shoulder_z),
            (neck_w / 2, neck_z),
            (neck_w / 2, high),
            (-neck_w / 2, high),
            (-neck_w / 2, neck_z),
            (-w / 2, shoulder_z),
        ]
    )
    shoulders = s3d.at(s3d.extrude("shoulders", shoulder_profile, d, both=True), rx=90)
    part = s3d.intersect(part, shoulders)
    side_profile = s3d.poly(
        [
            (-d / 2, low),
            (d / 2, low),
            (d / 2, slope_z),
            (-d / 2 + groove_depth + top_depth, high),
            (-d / 2, high),
        ]
    )
    slope = s3d.at(s3d.extrude("slope", side_profile, w, both=True), rx=90, rz=90)
    part = s3d.intersect(part, slope)
    part = front_keyway(part, groove_w, groove_depth, d, h, foot)
    return hex_socket(part, socket_d, socket_depth, socket_y, low)


def front_keyway(part, width, depth, d, h, foot):
    tool = s3d.at(
        s3d.extrude("keyway", s3d.rect(width, depth), h - foot),
        y=-d / 2 + depth / 2,
        z=-h / 2 + foot,
    )
    return s3d.cut(part, tool)


def hex_socket(part, diameter, depth, y, bottom):
    return s3d.pocket(
        part, s3d.polygon(6, diameter), depth=depth, on=s3d.Frame((0, y, bottom), normal=(0, 0, -1))
    )
