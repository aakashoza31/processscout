import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=16.25, rx=0, ry=0, rz=0),
    )


def bearing_block(
    name,
    w=36.41,
    d=36.83,
    h=32.51,
    radius=7.62,
    small_d=7.62,
    large_d=13.97,
    small_x=10.59,
    small_z=8.64,
    large_x=-8.05,
    large_z=-3.56,
    back_wall=5.08,
    bevel=1.59,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2 - radius, -h / 2),
            s3d.arc(center=(w / 2 - radius, -h / 2 + radius), r=radius, start=270, end=360),
            (w / 2, h / 2 - radius),
            s3d.arc(center=(w / 2 - radius, h / 2 - radius), r=radius, start=0, end=90),
            (-w / 2 + radius, h / 2),
            s3d.arc(center=(-w / 2 + radius, h / 2 - radius), r=radius, start=90, end=180),
        ]
    )
    block = s3d.extrude(name, outline, d, both=True)
    drill_bores(block, small_d, large_d, small_x, small_z, large_x, large_z, d - back_wall, bevel)
    return s3d.at(block, rx=90)


def drill_bores(block, small_d, large_d, small_x, small_z, large_x, large_z, depth, bevel):
    s3d.hole(
        block,
        small_d,
        on=block.face("top").move(x=small_x, y=small_z),
        csk=(small_d + 2 * bevel, 90),
    )
    s3d.hole(
        block,
        small_d,
        on=block.face("bottom").move(x=small_x, y=-small_z),
        depth=bevel,
        csk=(small_d + 2 * bevel, 90),
    )
    s3d.hole(
        block,
        large_d,
        on=block.face("top").move(x=large_x, y=large_z),
        depth=depth,
        csk=(large_d + 2 * bevel, 90),
    )
