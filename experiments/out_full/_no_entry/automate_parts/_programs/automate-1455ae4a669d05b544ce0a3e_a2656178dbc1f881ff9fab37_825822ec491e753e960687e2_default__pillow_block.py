import math

import sand3d as s3d


def pillow_block_alone():
    b0 = pillow_block_body()
    return s3d.assembly("pillow_block_alone", b0)


def pillow_block_body():
    return s3d.group(
        "pillow_block_body",
        s3d.transform(pillow_block("pillow_block"), x=0, y=0, z=41.25, rx=0, ry=0, rz=0),
    )


def pillow_block(
    name,
    width=35,
    length=140,
    height=82.5,
    base_h=30,
    outer_d=65,
    bore_d=35,
    relief_d=20,
    mounting_d=12,
    mounting_pitch=112,
):
    bottom = -height / 2
    deck = bottom + base_h
    center = height / 2 - outer_d / 2
    relief_z = deck + relief_d / 2
    spacing = math.sqrt(((outer_d + relief_d) / 2) ** 2 - (center - relief_z) ** 2)
    angle = math.degrees(math.atan2(center - relief_z, spacing))
    profile = s3d.poly(
        [
            (-length / 2, bottom),
            (length / 2, bottom),
            (length / 2, deck),
            (spacing, deck),
            s3d.arc(center=(spacing, relief_z), r=relief_d / 2, start=270, end=180 - angle),
            s3d.arc(center=(0, center), r=outer_d / 2, start=-angle, end=180 + angle),
            s3d.arc(center=(-spacing, relief_z), r=relief_d / 2, start=angle, end=-90),
            (-length / 2, deck),
        ]
    )
    block = s3d.transform(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)
    bearing_bore(block, bore_d, width, center)
    mounting_bores(block, mounting_d, mounting_pitch, height)
    return block


def bearing_bore(block, diameter, width, center):
    return s3d.hole(block, diameter, on=s3d.Frame(origin=(width / 2, 0, center), normal=(1, 0, 0)))


def mounting_bores(block, diameter, pitch, height):
    return s3d.hole(
        block, diameter, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame(origin=(0, 0, height / 2)))
    )
