import math

import sand3d as s3d


def ladder_mounting_bracket_alone():
    b0 = ladder_mounting_bracket_body()
    return s3d.assembly("ladder_mounting_bracket_alone", b0)


def ladder_mounting_bracket_body():
    return s3d.group(
        "ladder_mounting_bracket_body",
        s3d.transform(
            ladder_mounting_bracket("ladder_mounting_bracket"), x=0, y=0, z=250, rx=0, ry=0, rz=0
        ),
    )


def ladder_mounting_bracket(
    name, w=660, d=170, h=500, plate_w=410, plate_t=25, rail=30, wall=2.5, rung_h=15, pitch=91
):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(plate_w, plate_t), h, both=True),
        x=(plate_w - w) / 2,
        y=(plate_t - d) / 2,
    )
    left = plate_w - w / 2 - rail / 2
    right = w / 2 - rail / 2
    front = (d - rail) / 2
    side = s3d.at(square_tube("left_rail", rail, wall, h), x=left, y=front)
    far = s3d.at(s3d.extrude("right_rail", s3d.rect(rail, rail), h, both=True), x=right, y=front)
    cross_w = right - left - rail
    ends = vertical_bars("end_rail", cross_w, rail, rail, 2, h - rail, (left + right) / 2, front)
    rungs = vertical_bars("rung", cross_w, rail, rung_h, 4, pitch, (left + right) / 2, front)
    return_post = s3d.at(
        square_tube("return_post", rail + 5, wall, h), x=left, y=-d / 2 + plate_t + (rail + 5) / 2
    )
    bridge = vertical_bars(
        "bridge",
        rail,
        front - (-d / 2 + plate_t),
        rail,
        2,
        h - rail,
        left,
        (-d / 2 + plate_t + front) / 2,
    )
    return s3d.join(plate, side, far, ends, rungs, return_post, bridge)


def square_tube(name, width, wall, length):
    ob = s3d.extrude(name, s3d.rect(width, width), length, both=True)
    return s3d.pocket(ob, s3d.rect(width - 2 * wall, width - 2 * wall), on=ob.face("top"))


def vertical_bars(name, width, depth, height, count, pitch, x, y):
    ob = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    frames = s3d.grid(1, count, 0, pitch, on=s3d.Frame((x, y, 0), normal=(0, -1, 0)))
    return s3d.at(ob, on=frames, rx=90)
