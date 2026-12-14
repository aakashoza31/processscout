import math

import sand3d as s3d


def eraser_casing_alone():
    b0 = eraser_casing_body()
    return s3d.assembly("eraser_casing_alone", b0)


def eraser_casing_body():
    return s3d.group(
        "eraser_casing_body",
        s3d.transform(eraser_casing("eraser_casing"), x=0, y=0, z=29.65, rx=0, ry=0, rz=0),
    )


def eraser_casing(
    name, width=27.6, depth=15.6, length=59.3, wall=2, side_wall=1, slot=3.8, lip=1.2
):
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth), wall), z=-length / 2)
    rail = retaining_channel(width, depth, length - wall, wall, side_wall, slot, lip)
    rail = s3d.at(rail, z=-length / 2 + wall)
    opposite = s3d.transform(s3d.copy(rail), mirror="y")
    return s3d.join(base, rail, opposite)


def retaining_channel(width, depth, height, wall, side_wall, slot, lip):
    x = width / 2
    y = depth / 2
    inner = x - side_wall
    tip = inner - side_wall
    gap = slot / 2
    outline = s3d.poly(
        [
            (-x, y),
            (x, y),
            (x, gap),
            (tip, gap),
            (tip, gap + lip),
            (inner, gap + lip),
            (inner, y - wall),
            (-inner, y - wall),
            (-inner, gap + lip),
            (-tip, gap + lip),
            (-tip, gap),
            (-x, gap),
        ]
    )
    return s3d.extrude("retaining_channel", outline, height)
