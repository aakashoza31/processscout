import math

import sand3d as s3d


def single_knuckle_leaf_alone():
    b0 = single_knuckle_leaf_body()
    return s3d.assembly("single_knuckle_leaf_alone", b0)


def single_knuckle_leaf_body():
    return s3d.group(
        "single_knuckle_leaf_body",
        s3d.transform(single_knuckle_leaf("single_knuckle_leaf"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def single_knuckle_leaf(name, w=40, d=50, h=10, pin_d=4, screw_d=4.5, bevel=0.5):
    r = h / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d - h), r, both=True), y=r, z=-r / 2)
    plate = s3d.chamfer(plate, bevel)
    plate = mounting_holes(plate, screw_d, w / 2 - h / 2 - pin_d / 2, r, bevel)
    knuckle = knuckle_section(w / 2, r, -d / 2 + r, d / 2, bevel)
    knuckle = pin_hole(knuckle, pin_d, -d / 2 + r, w / 2, bevel)
    return s3d.join(plate, knuckle)


def knuckle_section(length, r, cy, end_y, bevel):
    blend_y = cy + math.sqrt(3) * r
    outline = s3d.poly(
        [
            (cy, -r),
            (end_y, -r),
            (end_y, 0),
            (blend_y, 0),
            s3d.arc(center=(blend_y, r), r=r, start=270, end=210),
            s3d.arc(center=(cy, 0), r=r, start=30, end=270),
        ]
    )
    knuckle = s3d.extrude("knuckle", outline, length, both=True)
    knuckle = s3d.chamfer(knuckle, bevel, edges="top bottom")
    return s3d.at(knuckle, rx=90, rz=90)


def mounting_holes(part, diameter, offset, center_y, bevel):
    radius = offset * math.sqrt(2)
    top = s3d.Frame((0, center_y, 0))
    bottom = s3d.Frame((0, center_y, -center_y), normal=(0, 0, -1))
    s3d.hole(
        part, diameter, on=s3d.ring(4, radius, start=45, on=top), csk=(diameter + 2 * bevel, 90)
    )
    s3d.hole(
        part, diameter, on=s3d.ring(4, radius, start=45, on=bottom), csk=(diameter + 2 * bevel, 90)
    )
    return part


def pin_hole(part, diameter, y, length, bevel):
    s3d.hole(
        part,
        diameter,
        on=s3d.Frame((length / 2, y, 0), normal=(1, 0, 0)),
        csk=(diameter + 2 * bevel, 90),
    )
    s3d.hole(
        part,
        diameter,
        on=s3d.Frame((-length / 2, y, 0), normal=(-1, 0, 0)),
        csk=(diameter + 2 * bevel, 90),
    )
    return part
