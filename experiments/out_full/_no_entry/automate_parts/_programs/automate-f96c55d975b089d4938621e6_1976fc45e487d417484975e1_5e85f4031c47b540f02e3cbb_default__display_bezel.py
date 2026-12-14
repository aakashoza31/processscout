import math

import sand3d as s3d


def display_bezel_alone():
    b0 = display_bezel_body()
    return s3d.assembly("display_bezel_alone", b0)


def display_bezel_body():
    return s3d.group(
        "display_bezel_body",
        s3d.transform(display_bezel("display_bezel"), x=0, y=0, z=201.59, rx=0, ry=0, rz=0),
    )


def display_bezel(
    name,
    w=1041.4,
    d=423.45,
    h=403.18,
    t=12.5,
    lip=30,
    angle=35,
    opening_w=818.6,
    opening_l=400,
    corner=35,
    opening_offset=22,
    hole_d=5,
    hole_span=850,
    row_span=440,
):
    a = math.radians(angle)
    y0 = -d / 2 + lip
    z0 = h / 2
    length = (d - lip) / math.cos(a)
    z1 = z0 - length * math.sin(a)
    cy = (y0 + d / 2) / 2
    cz = (z0 + z1) / 2
    plate = s3d.extrude(name, s3d.rect(w, length), t)
    plate = s3d.at(plate, rx=-angle, y=cy - t * math.sin(a), z=cz - t * math.cos(a))
    mounting = plate.face("top").move(y=opening_offset)
    plate = s3d.pocket(plate, s3d.rect(opening_w, opening_l, r=corner), on=mounting)
    plate = fasteners(plate, mounting, hole_d, hole_span, row_span, opening_l)
    side = side_return(w, d, h, t, lip, z1, a)
    other = s3d.transform(s3d.copy(side), mirror="x")
    back = s3d.at(s3d.box("back_lip", w, lip, t), y=-d / 2 + lip / 2, z=h / 2 - t)
    front = s3d.at(s3d.box("front_return", w, t, z1 + h / 2), y=d / 2 - t / 2, z=-h / 2)
    return s3d.join(plate, side, other, back, front)


def side_return(w, d, h, t, lip, z1, a):
    outline = s3d.poly(
        [
            (-d / 2, h / 2),
            (-d / 2 + lip, h / 2),
            (d / 2, z1),
            (d / 2, -h / 2),
            (-d / 2, -h / 2 + (d - t) * math.tan(a)),
        ]
    )
    frame = s3d.Frame((w / 2 - t, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.extrude("side", outline, t, on=frame)


def fasteners(ob, frame, diameter, span, rows, opening_l):
    ob = s3d.hole(ob, diameter, on=s3d.grid(7, 2, span / 6, rows, on=frame))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 3, span, opening_l / 4, on=frame))
