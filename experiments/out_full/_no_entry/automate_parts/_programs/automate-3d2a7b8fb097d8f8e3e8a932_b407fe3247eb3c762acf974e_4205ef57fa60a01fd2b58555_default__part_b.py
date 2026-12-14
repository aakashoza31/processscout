import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def part_b(name, w=120.65, d=91.44, h=50.8, t=6.35, corner_r=5.08, pin_d=6.57, bore_d=6.73):
    pitch_x = w - 2 * t
    pitch_y = d - 2 * t
    plate = s3d.at(s3d.extrude(name, s3d.rect(pitch_x, pitch_y), t), z=-h / 2)
    slots(plate, w - 7 * t, t, 2 * t, 5)
    upright = corner_post(t, corner_r, h - t)
    upright = s3d.at(upright, x=pitch_x / 2, y=pitch_y / 2, z=-h / 2)
    other = s3d.transform(s3d.copy(upright), mirror="x")
    pair = s3d.join(upright, other)
    opposite = s3d.transform(s3d.copy(pair), mirror="y")
    s3d.join(plate, pair, opposite)
    frames = s3d.grid(2, 2, pitch_x, pitch_y)
    pins = s3d.at(s3d.cylinder("pin", pin_d, t), on=frames, z=h / 2 - t)
    s3d.join(plate, pins)
    bottom_bores(plate, bore_d, t * 1.2, pitch_x, pitch_y, -h / 2)
    return plate


def slots(ob, length, width, pitch, count):
    return s3d.pocket(
        ob, s3d.rect(length, width), on=s3d.grid(1, count, 0, pitch, on=ob.face("top"))
    )


def corner_post(half_width, radius, height):
    a = half_width
    c = a - radius
    outline = s3d.poly(
        [
            (-a, -a),
            (a - radius, -a),
            s3d.arc(center=(c, -c), r=radius, start=270, end=360),
            (a, c),
            s3d.arc(center=(c, c), r=radius, start=0, end=90),
            (-c, a),
            s3d.arc(center=(-c, c), r=radius, start=90, end=180),
            (-a, -a),
        ]
    )
    return s3d.extrude("post", outline, height)


def bottom_bores(ob, diameter, depth, px, py, bottom):
    frame = s3d.Frame((0, 0, bottom), normal=(0, 0, -1))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 2, px, py, on=frame))
