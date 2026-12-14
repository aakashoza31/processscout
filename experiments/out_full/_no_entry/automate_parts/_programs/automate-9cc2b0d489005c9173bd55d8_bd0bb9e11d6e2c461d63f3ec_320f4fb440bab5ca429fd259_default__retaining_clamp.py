import math

import sand3d as s3d


def retaining_clamp_alone():
    b0 = retaining_clamp_body()
    return s3d.assembly("retaining_clamp_alone", b0)


def retaining_clamp_body():
    return s3d.group(
        "retaining_clamp_body",
        s3d.transform(retaining_clamp("retaining_clamp"), x=0, y=0, z=4.5, rx=0, ry=0, rz=0),
    )


def retaining_clamp(
    name,
    w=25,
    d=40,
    h=9,
    lug_length=15,
    bore=7,
    pin=3.3,
    small=1.4,
    small_pitch=7.1,
    seat_d=14.14,
    seat_depth=1,
    origin_shift=0.1768,
):
    cx = -origin_shift
    cy = -origin_shift
    shoulder = cy - d / 2 + h
    body = s3d.at(
        s3d.extrude(name, s3d.rect(w, d - h), h, both=True), x=cx, y=(shoulder + cy + d / 2) / 2
    )
    body = add_lug(body, cx - w / 2 + lug_length / 2, shoulder - h / 2, lug_length, h, pin)
    body = bottom_bores(
        body, cx, cy - 1, -h / 2, bore, small, h * 2 / 3, small_pitch, lug_length / 2
    )
    body = retaining_seat(body, cx + w / 2 - h - 1, cy + d / 4, seat_d, seat_depth, h, w)
    return body


def add_lug(ob, x, y, length, diameter, pin):
    lug = s3d.at(s3d.extrude("lug", s3d.circle(diameter), length, both=True), x=x, y=y, ry=90)
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(length, diameter / 2), diameter, both=True),
        x=x,
        y=y + diameter / 4,
    )
    ob = s3d.join(ob, lug, bridge)
    return s3d.hole(ob, pin, on=s3d.Frame((x - length / 2, y, 0), normal=(-1, 0, 0)), depth=length)


def bottom_bores(ob, x, y, z, bore, small, depth, pitch, offset):
    ob = s3d.hole(ob, bore, on=s3d.Frame((x, y, z), normal=(0, 0, -1)), depth=depth)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x - offset, y + 13, z), normal=(0, 0, -1)))
    return s3d.hole(ob, small, on=frames, depth=depth)


def retaining_seat(ob, x, y, diameter, depth, height, extension):
    q = diameter / 2 / math.sqrt(2)
    outline = s3d.poly(
        [
            s3d.arc(center=(x, y), r=diameter / 2, start=135, end=315),
            (x + extension, y - q + extension),
            (x + extension, y + extension),
            (x - q + extension, y + q + extension),
        ]
    )
    return s3d.pocket(ob, outline, depth=depth, on=s3d.Frame((0, 0, height / 2)))
