import math

import sand3d as s3d


def left_bearing_block_alone():
    b0 = left_bearing_block_body()
    return s3d.assembly("left_bearing_block_alone", b0)


def left_bearing_block_body():
    return s3d.group(
        "left_bearing_block_body",
        s3d.transform(left_bearing_block("left_bearing_block"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0),
    )


def left_bearing_block(
    name,
    w=24.5,
    length=109.4,
    h=65,
    axis_z=8,
    seat_d=38.6,
    front_d=21,
    back_d=18.5,
    front_depth=10,
    back_depth=6,
    rebate=3.3,
    rebate_floor=5,
    rebate_top=18.5,
    back_flat=8.2,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2),
            s3d.arc(center=(w / 2, axis_z), r=w, start=90, end=180),
            (-w / 2, -h / 2),
        ]
    )
    body = s3d.extrude(name, outline, length, both=True)
    body = s3d.at(body, rx=90)
    bearing_seats(body, w, length, axis_z, seat_d, front_d, back_d, front_depth, back_depth)
    side_rebate(body, w, length, h, rebate, rebate_floor, rebate_top)
    fill = s3d.extrude("end_flat", s3d.rect(w - back_flat, back_depth), back_d, both=True)
    fill = s3d.at(fill, x=-back_flat / 2, y=-(length - back_depth) / 2, z=axis_z)
    return s3d.join(body, fill)


def bearing_seats(body, w, length, axis_z, seat_d, front_d, back_d, front_depth, back_depth):
    s3d.hole(
        body,
        seat_d,
        depth=length - front_depth - back_depth,
        on=s3d.Frame((w / 2, length / 2 - front_depth, axis_z), (0, 1, 0)),
    )
    s3d.hole(body, front_d, depth=front_depth, on=s3d.Frame((w / 2, length / 2, axis_z), (0, 1, 0)))
    s3d.hole(
        body,
        back_d,
        depth=back_depth,
        on=s3d.Frame((w / 2, -length / 2 + back_depth, axis_z), (0, 1, 0)),
    )


def side_rebate(body, w, length, h, depth, floor, top):
    s3d.pocket(
        body,
        s3d.rect(length, top - floor),
        depth=depth,
        on=s3d.Frame((-w / 2, 0, -h / 2 + (top + floor) / 2), (-1, 0, 0)),
    )
