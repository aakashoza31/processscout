import math

import sand3d as s3d


def mounting_rail_alone():
    b0 = mounting_rail_body()
    return s3d.assembly("mounting_rail_alone", b0)


def mounting_rail_body():
    return s3d.group(
        "mounting_rail_body",
        s3d.transform(mounting_rail("mounting_rail"), x=0, y=0, z=52.5, rx=0, ry=0, rz=0),
    )


def mounting_rail(
    name,
    width=12,
    depth=25,
    length=105,
    back=7,
    corner=5,
    throat=13,
    flare=17,
    bore=5.2,
    counterbore=10.2,
    spacing=6,
    end_margin=6,
):
    shoulder = back - width / 2
    plate = s3d.extrude(name, s3d.rect(length, depth, r=corner), back, both=True)
    plate = s3d.at(plate, ry=90, x=(back - width) / 2)
    tail = s3d.extrude(
        "dovetail",
        s3d.poly(
            [
                (shoulder, -throat / 2),
                (width / 2, -flare / 2),
                (width / 2, flare / 2),
                (shoulder, throat / 2),
            ]
        ),
        length,
        both=True,
    )
    plate = s3d.join(plate, tail)
    mounting_slots(plate, width, length, back, bore, counterbore, spacing, end_margin)
    return plate


def mounting_slots(plate, width, length, back, bore, counterbore, spacing, end_margin):
    pitch = length - 2 * end_margin - spacing
    face = s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0), up=(0, 1, 0))
    frames = s3d.grid(2, 1, pitch, on=face)
    s3d.pocket(plate, s3d.slot(counterbore + spacing, counterbore), depth=back, on=frames)
    rear = s3d.Frame((-width / 2, 0, 0), normal=(-1, 0, 0), up=(0, 1, 0))
    s3d.pocket(
        plate, s3d.slot(bore + spacing, bore), depth=width - back, on=s3d.grid(2, 1, pitch, on=rear)
    )
    return plate
