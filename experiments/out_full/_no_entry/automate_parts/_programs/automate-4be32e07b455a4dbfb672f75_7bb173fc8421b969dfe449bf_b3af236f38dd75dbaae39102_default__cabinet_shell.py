import math

import sand3d as s3d


def cabinet_shell_alone():
    b0 = cabinet_shell_body()
    return s3d.assembly("cabinet_shell_alone", b0)


def cabinet_shell_body():
    return s3d.group(
        "cabinet_shell_body",
        s3d.transform(cabinet_shell("cabinet_shell"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def cabinet_shell(
    name,
    w=150,
    d=120,
    h=100,
    t=5,
    wall_w=130,
    wall_d=100,
    wall_x=4.78,
    wall_y=-0.05,
    door_w=60,
    door_h=55,
):
    floor = -h / 2 + t
    left = wall_x - wall_w / 2
    right = wall_x + wall_w / 2
    slope = 0.45
    outline = s3d.poly(
        [
            (left, floor),
            (right, floor),
            (right, h / 2 - slope * right),
            (0, h / 2),
            (left, h / 2 + slope * left),
        ]
    )
    walls = s3d.at(s3d.extrude(name, outline, wall_d, both=True), rx=90, y=wall_y)
    inside = s3d.at(
        s3d.box("interior", wall_w - 2 * t, wall_d - 2 * t, h), x=wall_x, y=wall_y, z=floor
    )
    walls = s3d.cut(walls, inside)
    base = s3d.at(s3d.box("plinth", w, d, t), z=-h / 2)
    cabinet = s3d.join(walls, base)
    cabinet = doorway(cabinet, wall_x - 0.16, wall_y - wall_d / 2, floor, door_w, door_h, t)
    cabinet = windows(cabinet, left, right, wall_y, t)
    return cabinet


def doorway(ob, x, y, bottom, width, height, t):
    frame = s3d.Frame((x, y - t, bottom + height / 2), normal=(0, -1, 0))
    return s3d.pocket(ob, s3d.rect(width, height), depth=3 * t, on=frame)


def windows(ob, left, right, y, t):
    frames = s3d.grid(
        2, 1, right - left, on=s3d.Frame(((left + right) / 2, y, 0), normal=(0, 0, 1))
    )
    tool = s3d.at(s3d.extrude("window", s3d.rect(30, 15), 3 * t, both=True), rx=90)
    # Each side has two rectangular lights along its depth.
    opening = s3d.at(s3d.box("lights", right - left + 4 * t, 30, 15), y=y + 20, z=-19.48)
    ob = s3d.cut(ob, opening)
    opening = s3d.at(s3d.box("lights", right - left + 4 * t, 25, 15), y=y - 24, z=-19.48)
    s3d.delete(tool)
    return s3d.cut(ob, opening)
