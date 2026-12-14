import math

import sand3d as s3d


def part_35_04_10_000_outline_alone():
    b0 = part_35_04_10_000_outline_body()
    return s3d.assembly("part_35_04_10_000_outline_alone", b0)


def part_35_04_10_000_outline_body():
    return s3d.group(
        "part_35_04_10_000_outline_body",
        s3d.transform(
            part_35_04_10_000_outline("part_35_04_10_000_outline"),
            x=0,
            y=0,
            z=39.69,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def part_35_04_10_000_outline(
    name,
    body_d=44.96,
    height=79.38,
    axis_x=4.06,
    stem_d=41.27,
    foot_d=36.51,
    band_d=40.89,
    groove_d=43.94,
    neck_d=40.51,
    lip_d=34.9,
    bottom_bore=33.02,
    inner_d=24.14,
    mouth_d=29.08,
    boss_d=27.94,
):
    bottom = -height / 2
    # Axial turning stations: lower spigot, retaining bands, barrel and upper lip.
    profile = [
        (0, bottom),
        (foot_d / 2, bottom),
        (foot_d / 2, -33.34),
        (band_d / 2, -33.34),
        (band_d / 2, -30.04),
        (body_d / 2, -30.04),
        (body_d / 2, -24.95),
        (groove_d / 2, -24.95),
        (groove_d / 2, -22.67),
        (body_d / 2, -22.67),
        (body_d / 2, -13.78),
        (stem_d / 2, -13.78),
        (stem_d / 2, 14.565),
        (neck_d / 2, 14.565),
        (neck_d / 2, 21.675),
        (stem_d / 2, 21.675),
        (stem_d / 2, 30.255),
        (31.5 / 2, 30.255),
        (lip_d / 2, 36.52),
        (lip_d / 2, height / 2),
        (0, height / 2),
    ]
    body = s3d.at(s3d.revolve(name, profile), x=axis_x)
    body = end_bores(body, axis_x, height, bottom_bore, inner_d, mouth_d)
    boss = s3d.at(s3d.cylinder("boss", boss_d, 8.43), x=-26.535, z=1.59, ry=90)
    bevel = s3d.at(s3d.cone("boss bevel", boss_d, 0.76, d2=boss_d - 1.52), x=-18.105, z=1.59, ry=90)
    root = s3d.at(s3d.cylinder("boss root", 23.8, 4.57), x=-17.345, z=1.59, ry=90)
    body = s3d.join(body, boss, bevel, root)
    body = s3d.hole(body, 24.54, depth=7.615, on=s3d.Frame((-26.535, 0, 1.59), normal=(-1, 0, 0)))
    peg = s3d.at(s3d.cylinder("peg", 7.87, 3.17), x=-25.275, z=-27.5, ry=90)
    stalk = s3d.at(s3d.cylinder("peg stalk", 5, 5), x=-22.105, z=-27.5, ry=90)
    return s3d.join(body, peg, stalk)


def end_bores(body, axis_x, height, bottom_bore, inner_d, mouth_d):
    body = s3d.hole(
        body, bottom_bore, depth=13.42, on=s3d.Frame((axis_x, 0, -height / 2), normal=(0, 0, -1))
    )
    body = s3d.hole(
        body, inner_d, depth=10.16, on=s3d.Frame((axis_x, 0, -height / 2), normal=(0, 0, -1))
    )
    body = s3d.hole(body, mouth_d, depth=10.805, on=s3d.Frame((axis_x, 0, height / 2)))
    flare = s3d.at(s3d.cone("mouth taper", mouth_d, 9.435, d2=32.41), x=axis_x, z=30.255)
    return s3d.cut(body, flare)
