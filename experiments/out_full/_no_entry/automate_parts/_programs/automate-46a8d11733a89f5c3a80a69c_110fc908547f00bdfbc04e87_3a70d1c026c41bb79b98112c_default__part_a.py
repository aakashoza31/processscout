import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=152.5, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=397,
    d=30,
    h=305,
    corner=30,
    rail=15,
    window_left=-55.5,
    window_right=175.5,
    recess_left=-168.5,
    recess_right=-69.5,
    recess_bottom=-128.75,
    recess_top=-66.75,
):
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner), d, both=True)
    cut_window(plate, window_left, window_right, h / 2 - rail, d)
    rear = s3d.poly(
        [
            (window_left, -48),
            (-59, -45),
            (-59, -14),
            (-91, -14),
            (-91, 77.5),
            (-59, 77.5),
            (-59, 119),
            (window_left, 122),
        ]
    )
    s3d.cut(plate, s3d.at(s3d.extrude("stepped_notch", rear, d / 2 + 3), z=-d / 2))
    front = s3d.poly([(window_left, 22.5), (-75.5, 22.5), (-75.5, 66.5), (window_left, 66.5)])
    s3d.cut(plate, s3d.extrude("front_notch", front, d, both=True))
    pocket_window(plate, recess_left, recess_right, recess_bottom, recess_top, d, 4)
    s3d.hole(plate, 7, on=(-144.75, -23.25), depth=d + 1)
    s3d.hole(plate, 2, on=s3d.grid(2, 2, 45, 117).move(x=-144.75 + 45 / 2, y=17), depth=d + 1)
    return s3d.at(plate, rx=90)


def cut_window(plate, left, right, half_height, depth):
    outline = s3d.poly(
        [
            (left, -half_height),
            (right, -half_height),
            (right, -110.5),
            (right + 3, -107.5),
            (right + 3, -35.5),
            (right, -32.5),
            (right, 22.5),
            (right + 3, 25.5),
            (right + 3, 97.5),
            (right, 100.5),
            (right, half_height),
            (left, half_height),
        ]
    )
    s3d.cut(plate, s3d.extrude("window", outline, depth + 2, both=True))


def pocket_window(plate, left, right, bottom, top, depth, floor):
    tool = s3d.extrude("recess", s3d.rect(right - left, top - bottom, r=2), depth - floor)
    s3d.cut(plate, s3d.at(tool, x=(left + right) / 2, y=(top + bottom) / 2, z=-depth / 2))
