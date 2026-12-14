import math

import sand3d as s3d


def rear_bit_holder_alone():
    b0 = rear_bit_holder_body()
    return s3d.assembly("rear_bit_holder_alone", b0)


def rear_bit_holder_body():
    return s3d.group(
        "rear_bit_holder_body",
        s3d.transform(rear_bit_holder("rear_bit_holder"), x=0, y=0, z=7.48, rx=0, ry=0, rz=0),
    )


def rear_bit_holder(
    name,
    w=55.8,
    d=17.55,
    h=14.96,
    pitch=15.24,
    slot_w=8.13,
    front=3.5,
    back_y=5.62,
    roof=1.77,
    corner=1.0,
    lip=1.28,
    end=3.9,
    seat_d=8.73,
    groove_d=1.2,
):
    body = s3d.extrude(name, s3d.rect(w, h, r=corner), d, both=True)
    body = s3d.at(body, rx=90)
    pocket_slots(body, slot_w, d, h, pitch, front, roof, back_y, corner)
    rear_relief(body, w, d, h, back_y, lip, end)
    cone_seats(body, pitch, back_y, seat_d)
    rear_grooves(body, pitch, back_y, h, lip, groove_d)
    return body


def pocket_slots(body, width, depth, height, pitch, front, roof, back, corner):
    low = -height / 2
    left = -depth / 2 + front
    right = back - 2
    ceiling = height / 2 - roof
    rad = 2
    outline = s3d.poly(
        [
            (left, low - 1),
            (right, low - 1),
            (right, ceiling - rad),
            s3d.spline(
                [
                    (right, ceiling - rad),
                    (right - 0.5, ceiling - 0.5),
                    (right - rad, ceiling),
                    (left + rad, ceiling),
                    (left + 0.5, ceiling - 0.5),
                    (left, ceiling - rad),
                ]
            ),
            (left, low - 1),
        ]
    )
    tool = s3d.extrude("bottom_socket", outline, width, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    s3d.cut(body, s3d.at(tool, on=s3d.grid(3, 1, pitch)))
    step = s3d.extrude("mouth", s3d.rect(width + roof, depth), roof)
    s3d.cut(body, s3d.at(step, on=s3d.grid(3, 1, pitch), z=low))
    lower = s3d.extrude("lower_step", s3d.rect(width + 2 * roof, depth), corner)
    s3d.cut(body, s3d.at(lower, on=s3d.grid(3, 1, pitch), z=low))
    return body


def rear_relief(body, width, depth, height, back, lip, end):
    plan = s3d.poly(
        [
            (-width / 2, depth / 2),
            (-width / 2 + end, back),
            (width / 2 - end, back),
            (width / 2, depth / 2),
            (width / 2, depth),
            (-width / 2, depth),
        ]
    )
    tool = s3d.extrude("rear_recess", plan, height - lip)
    return s3d.cut(body, s3d.at(tool, z=-height / 2))


def cone_seats(body, pitch, back, diameter):
    length = diameter / 2 / math.tan(math.radians(70))
    tool = s3d.cone("seat", diameter, length)
    tool = s3d.at(tool, rx=90, y=back)
    return s3d.cut(body, s3d.at(tool, on=s3d.grid(3, 1, pitch)))


def rear_grooves(body, pitch, back, height, lip, diameter):
    return s3d.hole(
        body,
        diameter,
        depth=height - lip,
        on=s3d.grid(4, 1, pitch).move(y=back, z=height / 2 - lip),
    )
