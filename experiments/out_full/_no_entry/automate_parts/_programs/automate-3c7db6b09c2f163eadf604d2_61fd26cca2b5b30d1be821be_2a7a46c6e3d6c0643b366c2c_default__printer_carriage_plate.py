import math

import sand3d as s3d


def printer_carriage_plate_alone():
    b0 = printer_carriage_plate_body()
    return s3d.assembly("printer_carriage_plate_alone", b0)


def printer_carriage_plate_body():
    return s3d.group(
        "printer_carriage_plate_body",
        s3d.transform(
            printer_carriage_plate("printer_carriage_plate"), x=0, y=0, z=7.07, rx=0, ry=0, rz=0
        ),
    )


def printer_carriage_plate(
    name,
    w=56,
    d=68,
    t=14,
    channel_pitch=45,
    channel_d=15,
    rim_d=11,
    land=12,
    gap=10,
    slot_w=3.5,
    slot_pitch=16,
    hole_d=4.5,
    relief=16.5,
    cradle_length=24.5,
):
    floor = -t / 2
    top = land + floor
    web = land / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=4), land), z=floor)
    s3d.cut(
        plate, s3d.at(s3d.extrude("middle relief", s3d.rect(w + 2, relief), land), z=floor + web)
    )
    block = s3d.at(
        s3d.extrude("raised jaw", s3d.rect((w - gap) / 2, relief / 2, chamfer=2), t - web),
        x=-(w + gap) / 4,
        y=2.5 - relief / 4,
        z=floor + web,
    )
    s3d.join(plate, block, s3d.transform(s3d.copy(block), mirror="x"))
    cradle_channels(plate, w, channel_pitch, channel_d, rim_d, cradle_length)
    mounting_holes(plate, hole_d, 23, top)
    strap_slots(plate, slot_w, slot_pitch, channel_pitch, land, floor, web)
    return plate


def cradle_channels(ob, w, pitch, d, rim_d, length):
    frames = s3d.grid(1, 2, 0, pitch).move(x=w / 2, z=4).turn(ry=90)
    s3d.hole(ob, rim_d, on=frames, depth=w)
    frames_inner = s3d.grid(2, 2, 27, pitch).move(z=4).turn(ry=90)
    tool = s3d.extrude("cradle", s3d.circle(d), length, both=True)
    s3d.cut(ob, s3d.at(tool, on=frames_inner))


def mounting_holes(ob, d, pitch, top):
    s3d.hole(ob, d, on=s3d.grid(2, 2, pitch, pitch).move(z=top))


def strap_slots(ob, width, pitch, channel_pitch, land, floor, web):
    frame = s3d.grid(2, 2, pitch, channel_pitch).move(x=-13.25, z=floor + web)
    tool = s3d.extrude("strap clearance", s3d.rect(width, 20), land - web)
    left = s3d.at(tool, on=frame)
    for piece in left:
        s3d.cut(ob, piece, s3d.transform(s3d.copy(piece), mirror="x"))
    ends = s3d.grid(2, 2, pitch, 18).move(x=-13.25, y=-channel_pitch / 2, z=floor)
    end_tool = s3d.extrude("strap end", s3d.rect(width, 1.5), land)
    a = s3d.at(end_tool, on=ends)
    for piece in a:
        twin = s3d.transform(s3d.copy(piece), mirror="x")
        upper = s3d.transform(s3d.copy(piece), mirror="y")
        upper_twin = s3d.transform(s3d.copy(twin), mirror="y")
        s3d.cut(ob, piece, twin, upper, upper_twin)
