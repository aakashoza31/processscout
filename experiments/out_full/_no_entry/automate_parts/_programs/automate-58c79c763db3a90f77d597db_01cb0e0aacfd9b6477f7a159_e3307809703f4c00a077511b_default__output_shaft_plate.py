import math

import sand3d as s3d


def output_shaft_plate_alone():
    b0 = output_shaft_plate_body()
    return s3d.assembly("output_shaft_plate_alone", b0)


def output_shaft_plate_body():
    return s3d.group(
        "output_shaft_plate_body",
        s3d.transform(
            output_shaft_plate("output_shaft_plate"), x=0, y=0, z=25.41, rx=0, ry=0, rz=0
        ),
    )


def output_shaft_plate(
    name,
    w=45.08,
    d=53.34,
    h=50.8,
    t=7.62,
    shaft_d=12.7,
    disk_d=36.51,
    key=3.18,
    small_hole=3.8,
    bore=4.04,
    counter=4.85,
    mount=5.11,
    hole_pitch=30.16,
):
    zc = -shaft_d / 2
    yplate = d / 2 - t
    lower = h / 2 - shaft_d / 2
    outline = s3d.poly(
        [
            (0, h / 2),
            (w / 2, h / 2),
            (w / 2, shaft_d),
            (lower - key, shaft_d),
            (lower, shaft_d - key),
            (lower, -h / 2 + key),
            (lower - key, -h / 2),
            (0, -h / 2),
        ]
    )
    half = s3d.at(s3d.extrude(name, outline, t, both=True), y=yplate, rx=90)
    plate = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    front = round_boss(name + "_front", disk_d, t / 2, d / 2 - t / 4, zc)
    rear = round_boss(name + "_rear", disk_d, t / 2, yplate - t * 3 / 4, zc)
    shaft = round_boss(name + "_shaft", shaft_d, d - t * 2, (-d / 2 + yplate - t) / 2, zc)
    s3d.chamfer(shaft, key / 4, edges="top")
    s3d.join(plate, front, rear, shaft)
    mounting_holes(plate, small_hole, hole_pitch, zc - hole_pitch / 2, t, yplate + t / 2)
    mounting_holes(plate, small_hole, hole_pitch, zc + hole_pitch / 2, t, yplate + t / 2)
    mounting_holes(plate, mount, 2 * lower - key, lower, t, yplate + t / 2)
    s3d.hole(
        plate, counter, depth=shaft_d, on=s3d.grid(2, 1, shaft_d * 1.5).move(y=yplate, z=h / 2)
    )
    s3d.hole(
        plate, bore, depth=t, on=s3d.grid(2, 1, shaft_d * 1.5).move(y=yplate, z=h / 2 - shaft_d)
    )
    s3d.hole(
        plate, bore, depth=shaft_d - t / 2 + 1, on=s3d.Frame((0, -d / 2, zc), normal=(0, -1, 0))
    )
    keyway(plate, key, -d / 2, yplate - t - key, -key / 2)
    return plate


def round_boss(name, diameter, length, y, z):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), y=y, z=z, rx=90)


def mounting_holes(ob, diameter, pitch, z, depth, y):
    return s3d.hole(
        ob,
        diameter,
        depth=depth,
        on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, z), normal=(0, 1, 0))),
    )


def keyway(ob, width, start, end, bottom):
    path = s3d.poly(
        [
            (-width / 2, start - width),
            (width / 2, start - width),
            (width / 2, end),
            s3d.arc(center=(0, end), r=width / 2, start=0, end=180),
            (-width / 2, start - width),
        ]
    )
    return s3d.cut(ob, s3d.at(s3d.extrude("keyway", path, width), z=bottom))
