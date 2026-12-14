import math

import sand3d as s3d


def slotted_divider_alone():
    b0 = slotted_divider_body()
    return s3d.assembly("slotted_divider_alone", b0)


def slotted_divider_body():
    return s3d.group(
        "slotted_divider_body",
        s3d.transform(slotted_divider("slotted_divider"), x=0, y=0, z=152.5, rx=0, ry=0, rz=0),
    )


def slotted_divider(name, width=250, thickness=3, height=305):
    plate = s3d.at(s3d.extrude("plate", s3d.rect(width, height), thickness, both=True), rx=90)
    face = s3d.Frame((0, -thickness / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    xs = s3d.grid(2, 1, 40).move(x=-60)
    left = s3d.at(s3d.extrude("slot", s3d.slot(25, 5), thickness * 2, both=True), on=face)
    frames = [
        face.move(x=x, z=z)
        for x in (-80, -40, 40, 80)
        for z in (-118, -88, -58, -28, 2, 32, 62, 92, 122)
    ]
    cutters = s3d.at(s3d.extrude("slot", s3d.slot(25, 5), thickness * 2, both=True), on=frames)
    s3d.cut(plate, cutters)
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(5, 152), thickness * 2, both=True), z=height / 2 - 152 / 2
    )
    s3d.cut(plate, notch)
    return plate
