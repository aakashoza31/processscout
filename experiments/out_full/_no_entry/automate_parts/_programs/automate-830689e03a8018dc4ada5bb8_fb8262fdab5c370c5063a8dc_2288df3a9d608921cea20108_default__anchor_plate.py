import math

import sand3d as s3d


def anchor_plate_alone():
    b0 = anchor_plate_body()
    return s3d.assembly("anchor_plate_alone", b0)


def anchor_plate_body():
    return s3d.group(
        "anchor_plate_body",
        s3d.transform(anchor_plate("anchor_plate"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def anchor_plate(
    name,
    w=30,
    d=35,
    t=4,
    corner=11,
    bore_d=2,
    hole_pitch=25,
    nut_d=5.5,
    relief=1.5,
    groove_w=1.2,
    groove_pitch=2,
    groove_length=12,
):
    plate = s3d.extrude(name, s3d.rect(w, d, chamfer=corner), t, both=True)
    limit = s3d.extrude("round ends", s3d.circle(d), t, both=True)
    plate = s3d.intersect(plate, limit)
    plate = nut_seats(plate, bore_d, hole_pitch, nut_d, t - relief)
    plate = serrations(plate, w, groove_length, groove_w, groove_pitch, relief, t)
    return plate


def nut_seats(plate, bore_d, pitch, nut_d, depth):
    s3d.hole(plate, bore_d, on=s3d.grid(1, 2, 0, pitch))
    s3d.pocket(
        plate, s3d.polygon(6, nut_d), depth=depth, on=s3d.grid(1, 2, 0, pitch, on=plate.face("top"))
    )
    return plate


def serrations(plate, width, length, groove_w, pitch, depth, thickness):
    tool = s3d.extrude("grooves", s3d.rect(groove_w, length), depth)
    tool = s3d.at(tool, on=s3d.grid(int(width / pitch), 1, pitch), z=-thickness / 2)
    return s3d.cut(plate, tool)
