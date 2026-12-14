import math

import sand3d as s3d


def rack_guide_plate_alone():
    b0 = rack_guide_plate_body()
    return s3d.assembly("rack_guide_plate_alone", b0)


def rack_guide_plate_body():
    return s3d.group(
        "rack_guide_plate_body",
        s3d.transform(rack_guide_plate("rack_guide_plate"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def rack_guide_plate(
    name, width=12.7, span=44.45, height=63.5, bore=4.76, counterbore=9.53, channel_depth=3.23
):
    corner = width / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(height, span, r=corner), width, both=True), ry=90)
    plate = mounting_bores(plate, width, span, height, corner, bore, counterbore)
    plate = guide_channel(plate, width, height, span - 2 * width, channel_depth)
    return plate


def mounting_bores(plate, thickness, span, height, corner, bore, counterbore):
    rear = s3d.Frame((-thickness / 2, 0, 0), normal=(-1, 0, 0), up=(0, 0, 1))
    return s3d.hole(
        plate,
        bore,
        cbore=(counterbore, thickness / 2),
        on=s3d.grid(2, 2, span - 2 * corner, height - 2 * corner, on=rear),
    )


def guide_channel(plate, thickness, height, opening, depth):
    front = s3d.Frame((thickness / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.pocket(plate, s3d.rect(opening, height), depth=depth, on=front)
