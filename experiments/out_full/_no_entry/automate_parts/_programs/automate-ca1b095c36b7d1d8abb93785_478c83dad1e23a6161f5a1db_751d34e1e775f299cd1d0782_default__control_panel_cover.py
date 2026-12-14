import math

import sand3d as s3d


def control_panel_cover_alone():
    b0 = control_panel_cover_body()
    return s3d.assembly("control_panel_cover_alone", b0)


def control_panel_cover_body():
    return s3d.group(
        "control_panel_cover_body",
        s3d.transform(
            control_panel_cover("control_panel_cover"), x=0, y=0, z=178.47, rx=0, ry=0, rz=0
        ),
    )


def control_panel_cover(
    name, width=146.1, depth=95.25, height=29.72, wall=1.5875, flange=3.175, rim=12.7, dial_d=31.75
):
    bottom = -26.92
    top = bottom + height
    plate_top = top - wall
    body_w = width - 2 * rim
    body_d = depth - 2 * rim
    body_h = height - wall - flange
    body = s3d.at(s3d.extrude("case", s3d.rect(body_w, body_d), body_h), z=bottom)
    body = s3d.shell(body, wall, open="top")
    cover = s3d.at(
        s3d.extrude(name, s3d.rect(width, depth, r=flange), flange), z=plate_top - flange
    )
    s3d.join(cover, body)
    mounting_holes(cover, width, depth, flange, wall)
    display_recess(cover, plate_top, wall)
    control_recess(cover, plate_top, wall)
    dial_seat(cover, dial_d, plate_top, wall)
    return cover


def mounting_holes(ob, width, depth, flange, wall):
    s3d.hole(
        ob,
        flange,
        on=s3d.grid(2, 2, width - 2 * flange, depth - 2 * flange),
        cbore=(2 * flange, wall),
    )


def display_recess(ob, top, wall):
    # The broad display has a thin floor below the moulded fascia.
    pad = s3d.at(
        s3d.extrude("display_floor", s3d.rect(82, 32, r=wall), 2 * wall),
        x=-10,
        y=10,
        z=top - 3 * wall,
    )
    s3d.join(ob, pad)
    s3d.pocket(ob, s3d.rect(82, 32, r=wall), depth=2 * wall, on=s3d.Frame((-10, 10, top)))


def control_recess(ob, top, wall):
    profile = s3d.poly(
        [(-59, -33), (36, -33), (36, -23), (32, -15), (-39, -15), (-39, 0), (-59, 0)], fillet=wall
    )
    s3d.pocket(ob, profile, depth=wall, on=s3d.Frame((0, 0, top)))
    buttons = s3d.at(
        s3d.cylinder("keys", 8, 2 * wall), on=s3d.grid(5, 1, 14).move(x=0, y=-23), z=top - wall
    )
    side = s3d.at(
        s3d.cylinder("side_keys", 8, 2 * wall),
        on=s3d.grid(1, 2, 0, 16).move(x=-49, y=-15),
        z=top - wall,
    )
    leds = s3d.at(
        s3d.cylinder("indicators", 2.5, wall / 2),
        on=s3d.grid(1, 4, 0, 6.35).move(x=-42, y=16.5),
        z=top,
    )
    s3d.join(ob, buttons, side, leds)


def dial_seat(ob, diameter, top, wall):
    boss = s3d.at(
        s3d.cylinder("dial_boss", diameter + 2 * wall, 7.81), x=51.1, y=-10.03, z=top - 7.81
    )
    s3d.join(ob, boss)
    s3d.hole(ob, diameter, depth=3.03, on=s3d.Frame((51.1, -10.03, top)))
