import math

import sand3d as s3d


def sliding_cover_alone():
    b0 = sliding_cover_body()
    return s3d.assembly("sliding_cover_alone", b0)


def sliding_cover_body():
    return s3d.group(
        "sliding_cover_body",
        s3d.transform(sliding_cover("sliding_cover"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def sliding_cover(
    name,
    width=169,
    depth=99,
    height=16,
    base_t=3,
    end_margin=9.4,
    side_margin=4.7,
    gap=18,
    corner=4,
    bevel=5,
):
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth, r=base_t), base_t), z=-height / 2)
    pad_w = (width - gap) / 2 - end_margin
    pad_d = depth - 2 * side_margin
    pad = raised_pad(pad_w, pad_d, height - base_t, corner, bevel)
    pad = s3d.at(pad, x=-(gap + pad_w) / 2, z=base_t - height / 2)
    twin = s3d.transform(s3d.copy(pad), mirror="x")
    return s3d.join(base, pad, twin)


def raised_pad(width, depth, height, corner, bevel):
    pad = s3d.extrude("pad", s3d.rect(width, depth, r=corner), height)
    return s3d.chamfer(pad, bevel, edges="top")
