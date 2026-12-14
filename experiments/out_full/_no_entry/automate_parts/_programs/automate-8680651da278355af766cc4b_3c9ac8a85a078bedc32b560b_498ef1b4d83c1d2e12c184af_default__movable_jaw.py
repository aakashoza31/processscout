import math

import sand3d as s3d


def movable_jaw_alone():
    b0 = movable_jaw_body()
    return s3d.assembly("movable_jaw_alone", b0)


def movable_jaw_body():
    return s3d.group(
        "movable_jaw_body",
        s3d.transform(movable_jaw("movable_jaw"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def movable_jaw(
    name,
    w=22.13,
    d=15,
    h=50,
    wall=3,
    tongue=3.5,
    lip_y=2.83,
    back_y=8.71,
    shoulder_y=5.21,
    step=5,
    bore_d=30,
    bore_l=22.5,
    bore_y=-18.29,
):
    front = back_y - d
    floor = front + 2 * wall
    outer = w / 2
    inner = outer - wall
    lip = inner - wall
    half = tongue / 2
    outline = s3d.poly(
        [
            (-outer, front),
            (outer, front),
            (outer, shoulder_y),
            (lip, shoulder_y),
            (lip, lip_y),
            (inner, lip_y),
            (inner, floor),
            (half, floor),
            (half, back_y),
            (-half, back_y),
            (-half, floor),
            (-inner, floor),
            (-inner, lip_y),
            (-lip, lip_y),
            (-lip, shoulder_y),
            (-outer, shoulder_y),
        ]
    )
    jaw = s3d.at(s3d.extrude(name, outline, h - step), z=-h / 2)
    top = s3d.at(
        s3d.extrude("tongue_top", s3d.rect(tongue, d), step), y=(front + back_y) / 2, z=h / 2 - step
    )
    jaw = s3d.join(jaw, top)
    jaw = end_relief(jaw, tongue, back_y - floor, step, floor, -h / 2)
    return seat_relief(jaw, bore_d, bore_l, bore_y, -h / 2)


def end_relief(jaw, width, depth, height, y, z):
    tool = s3d.at(s3d.extrude("end_relief", s3d.rect(width, depth), height), y=y + depth / 2, z=z)
    return s3d.cut(jaw, tool)


def seat_relief(jaw, diameter, length, y, z):
    jaw = s3d.hole(jaw, diameter, on=s3d.Frame((0, y, z), (0, 0, -1)), depth=length)
    ball = s3d.at(s3d.sphere("seat_end", diameter), y=y, z=z + length - diameter / 2)
    return s3d.cut(jaw, ball)
