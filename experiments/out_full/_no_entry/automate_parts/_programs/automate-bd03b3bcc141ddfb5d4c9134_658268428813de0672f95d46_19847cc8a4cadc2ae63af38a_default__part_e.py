import math

import sand3d as s3d


def part_e_alone():
    b0 = part_e_body()
    return s3d.assembly("part_e_alone", b0)


def part_e_body():
    return s3d.group(
        "part_e_body",
        s3d.transform(part_e("part_e"), x=0, y=0, z=9.5, rx=0, ry=0, rz=0),
    )


def part_e(name, length=98.01, width=12.5, height=19, thickness=0.5, bend_d=19.5, bend_x=-6.34):
    t = thickness
    bottom = -height / 2
    cz = height / 2 - 5.25
    r = bend_d / 2
    start = math.degrees(math.asin((height / 2 - cz) / r))
    profile = s3d.poly(
        [
            (-length / 2 + 5, height / 2),
            (bend_x - r * math.cos(math.radians(start)), height / 2),
            s3d.arc(center=(bend_x, cz), r=r, start=180 - start, end=270),
            (38.5, -6.91),
            (40.5, bottom),
            (-33.5, bottom),
            (-35, -2),
            (-44, -0.5),
            s3d.arc(center=(-44, 4.5), r=5, start=270, end=90),
        ]
    )
    side = s3d.at(s3d.extrude("side", profile, t, both=True), rx=90, y=width / 2 - t / 2)
    side = side_holes(side, width / 2, -44, -23.3, 3, 6, 4)
    twin = s3d.transform(s3d.copy(side), mirror="y")
    floor = s3d.at(s3d.extrude(name, s3d.rect(74, width), t), x=3.5, z=bottom)
    floor = floor_holes(floor, 3, 54.5, 5.25)
    tab = s3d.extrude(
        "tab",
        s3d.poly(
            [
                (40.5, bottom),
                (43, -7.11),
                (length / 2, -7.11),
                (length / 2, -6.61),
                (43, -6.61),
                (40.5, bottom + t),
            ]
        ),
        width,
        both=True,
    )
    tab = s3d.at(tab, rx=90)
    return s3d.join(floor, side, twin, tab)


def side_holes(ob, outer_y, round_x, square_x, diameter, square_w, square_h):
    ob = s3d.hole(ob, diameter, on=s3d.Frame((round_x, outer_y, 4.5), normal=(0, 1, 0)))
    ob = s3d.pocket(
        ob,
        s3d.rect(square_w, square_h),
        depth=outer_y,
        on=s3d.Frame((square_x, outer_y, 1.5), normal=(0, 1, 0)),
    )
    return s3d.pocket(
        ob,
        s3d.rect(square_w / 2, square_h / 2),
        depth=outer_y,
        on=s3d.Frame((square_x + 1, outer_y, -9), normal=(0, 1, 0)),
    )


def floor_holes(ob, diameter, pitch, center):
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch).move(x=center))
