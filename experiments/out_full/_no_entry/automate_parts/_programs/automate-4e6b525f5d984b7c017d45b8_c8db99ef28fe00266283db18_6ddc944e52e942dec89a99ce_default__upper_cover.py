import math

import sand3d as s3d


def upper_cover_alone():
    b0 = upper_cover_body()
    return s3d.assembly("upper_cover_alone", b0)


def upper_cover_body():
    return s3d.group(
        "upper_cover_body",
        s3d.transform(upper_cover("upper_cover"), x=0, y=0, z=14.29, rx=0, ry=0, rz=0),
    )


def upper_cover(
    name,
    w=146.05,
    d=139.7,
    h=28.58,
    wall=6.35,
    floor=3.18,
    corner=5.08,
    seat_d=31.75,
    bolt_d=7.11,
    counter_d=10.4,
    counter_depth=18,
    vent_d=20.32,
    pilot_d=4.22,
):
    body = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    tray_pocket(body, w, d, h, wall, floor)
    saddle = s3d.at(
        s3d.extrude("saddle", s3d.rect(2 * wall, 8 * wall), h - floor), z=-h / 2 + floor
    )
    s3d.join(body, saddle)
    bearing_seat(body, w, h, seat_d)
    mounting_holes(body, w, d, h, bolt_d, counter_d, counter_depth)
    floor_holes(body, wall, h, vent_d, pilot_d)
    return body


def tray_pocket(body, w, d, h, wall, floor):
    s3d.pocket(
        body,
        s3d.rect(w - 2 * wall, d - 2 * wall, r=4 * wall),
        depth=h - floor,
        on=s3d.Frame((0, 0, h / 2)),
    )


def bearing_seat(body, w, h, diameter):
    s3d.hole(body, diameter, on=s3d.Frame((w / 2, 0, h / 2), normal=(1, 0, 0)))


def mounting_holes(body, w, d, h, diameter, counter_d, counter_depth):
    inset = 7.62
    frames = s3d.grid(2, 2, w - 2 * inset, d - 2 * inset)
    s3d.hole(body, diameter, on=frames.move(z=h / 2))
    s3d.hole(
        body,
        counter_d,
        depth=counter_depth,
        on=s3d.grid(
            2, 2, w - 2 * inset, d - 2 * inset, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1))
        ),
    )


def floor_holes(body, wall, h, vent_d, pilot_d):
    s3d.hole(body, vent_d, on=s3d.grid(4, 2, 5 * wall, 14 * wall).move(z=h / 2))
    s3d.hole(body, pilot_d, on=s3d.grid(2, 1, 40.13).move(z=h / 2))
