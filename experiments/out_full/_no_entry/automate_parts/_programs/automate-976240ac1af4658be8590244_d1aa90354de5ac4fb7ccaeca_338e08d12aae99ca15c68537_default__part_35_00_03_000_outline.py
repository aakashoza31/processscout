import math

import sand3d as s3d


def part_35_00_03_000_outline_alone():
    b0 = part_35_00_03_000_outline_body()
    return s3d.assembly("part_35_00_03_000_outline_alone", b0)


def part_35_00_03_000_outline_body():
    return s3d.group(
        "part_35_00_03_000_outline_body",
        s3d.transform(
            part_35_00_03_000_outline("part_35_00_03_000_outline"),
            x=0,
            y=0,
            z=7.83,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def part_35_00_03_000_outline(
    name,
    d=31.75,
    h=15.66,
    body_d=31.24,
    lower_d=28.75,
    top_d=25,
    neck_d=23.9,
    top_bore=21.34,
    bottom_bore=22.96,
    shoulder_z=3.7,
    body_top=0.81,
    body_bottom=-6.31,
    lower_top=-7.67,
    neck_top=5.16,
    lip_bottom=5.46,
    lip_top=7.54,
    top_floor=2.69,
    top_peak=3.61,
    bottom_floor=-4.875,
    bottom_peak=-5.39,
):
    half = h / 2
    lip_r = top_d / 2
    chamfer_r = lip_r - (half - lip_top) * 2
    outline = [
        (0, bottom_peak),
        (bottom_bore / 2, bottom_floor),
        (bottom_bore / 2, lower_top),
        (lower_d / 2 - (lower_top + half) * 2, -half),
        (lower_d / 2, lower_top),
        (lower_d / 2, body_bottom),
        (body_d / 2, body_bottom),
        (body_d / 2, body_top),
        (d / 2, body_top),
        (d / 2, shoulder_z),
        (neck_d / 2, shoulder_z),
        (neck_d / 2, neck_top),
        (lip_r, lip_bottom),
        (lip_r, lip_top),
        (chamfer_r, half),
        (top_bore / 2, half),
        (top_bore / 2, top_floor),
        (0, top_peak),
    ]
    return s3d.revolve(name, s3d.poly(outline))
