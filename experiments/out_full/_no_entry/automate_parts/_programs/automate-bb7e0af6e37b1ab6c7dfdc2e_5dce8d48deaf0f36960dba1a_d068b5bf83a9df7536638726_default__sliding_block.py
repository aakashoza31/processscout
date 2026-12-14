import math

import sand3d as s3d


def sliding_block_alone():
    b0 = sliding_block_body()
    return s3d.assembly("sliding_block_alone", b0)


def sliding_block_body():
    return s3d.group(
        "sliding_block_body",
        s3d.transform(sliding_block("sliding_block"), x=0, y=0, z=19.96, rx=0, ry=0, rz=0),
    )


def sliding_block(
    name,
    w=30,
    d=11.5,
    h=39.92,
    bottom_w=24,
    crown_d=79.83,
    bevel=0.5,
    bore_d=8.5,
    bore_x=-6.25,
    relief_offset=2,
    slot_root=2,
    slot_w=4,
    cross_d=4,
    cross_x=8.64,
    cross_z=12.84,
    screw_z=11,
):
    radius = crown_d / 2
    crown_edge = math.sqrt(radius**2 - (w / 2) ** 2)
    slope = (w - bottom_w) / 2 / crown_edge
    upper_w = bottom_w + 2 * slope * h
    outline = s3d.poly(
        [
            (-bottom_w / 2, -h / 2),
            (bottom_w / 2, -h / 2),
            (upper_w / 2, h / 2),
            (-upper_w / 2, h / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    body = s3d.chamfer(body, bevel, edges="top bottom")
    crown = s3d.at(s3d.extrude("crown", s3d.circle(crown_d), d, both=True), rx=90, z=-h / 2)
    crown = s3d.chamfer(crown, bevel, edges="top bottom")
    body = s3d.intersect(body, crown)
    slot_length = w / 2 - slot_root + 2 * bevel
    tool = s3d.at(
        s3d.extrude("fork opening", s3d.rect(slot_length, slot_w), h + 2 * bevel, both=True),
        x=slot_root + slot_length / 2,
    )
    body = s3d.cut(body, tool)
    body = axial_bores(body, bore_d, bore_x, relief_offset, h)
    body = transverse_holes(body, d, slot_w, cross_d, cross_x, cross_z, bevel)
    body = screw_hole(body, w, screw_z)
    return body


def axial_bores(body, diameter, x, offset, height):
    body = s3d.hole(
        body, diameter, on=s3d.Frame((x - offset, 0, height / 2)), depth=height / 2 - 0.04
    )
    return s3d.hole(body, diameter, on=s3d.Frame((x, 0, height / 2)), depth=height)


def transverse_holes(body, depth, slot_width, diameter, x, z, bevel):
    face = s3d.Frame((x, -depth / 2, z), normal=(0, -1, 0))
    body = s3d.hole(
        body, diameter, on=face, depth=(depth - slot_width) / 2, csk=(diameter + 2 * bevel, 90)
    )
    other = s3d.Frame((x, depth / 2, z), normal=(0, 1, 0))
    return s3d.hole(
        body, diameter, on=other, depth=(depth - slot_width) / 2, csk=(diameter + 2 * bevel, 90)
    )


def screw_hole(body, width, z):
    face = s3d.Frame((-width / 2, 0, z), normal=(-1, 0, 0))
    return s3d.hole(body, 3.5, on=face, depth=4, cbore=(7, 1))
