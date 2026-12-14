import math

import sand3d as s3d


def lower_bearing_block_alone():
    b0 = lower_bearing_block_body()
    return s3d.assembly("lower_bearing_block_alone", b0)


def lower_bearing_block_body():
    return s3d.group(
        "lower_bearing_block_body",
        s3d.transform(lower_bearing_block("lower_bearing_block"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def lower_bearing_block(
    name,
    w=20,
    d=30,
    h=20,
    small_d=8.2,
    large_d=10.2,
    roof_run=5,
    roof_angle=35,
    relief_w=14,
    relief_depth=0.3,
    lip=2.5,
    bevel=0.5,
):
    drop = roof_run * math.tan(math.radians(roof_angle))
    profile = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - drop),
            (w / 2 - roof_run, h / 2),
            (-w / 2 + roof_run, h / 2),
            (-w / 2, h / 2 - drop),
        ]
    )
    block = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    bottom_relief(block, relief_w, d, relief_depth, h)
    bearing_bores(block, d, h, small_d, large_d, lip, bevel)
    return block


def bottom_relief(block, width, depth, amount, height):
    s3d.pocket(
        block,
        s3d.rect(width, depth),
        depth=amount,
        on=s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1)),
    )


def bearing_bores(block, depth, height, small_d, large_d, lip, bevel):
    s3d.hole(
        block, small_d, depth=depth, on=s3d.Frame((0, -depth / 2, -height / 2), normal=(0, -1, 0))
    )
    s3d.hole(
        block,
        large_d,
        depth=depth - lip,
        on=s3d.Frame((0, -depth / 2, -height / 2), normal=(0, -1, 0)),
    )
    s3d.hole(
        block,
        small_d,
        depth=lip,
        on=s3d.Frame((0, depth / 2 - lip, -height / 2), normal=(0, -1, 0)),
        csk=(small_d + 2 * bevel, 90),
    )
