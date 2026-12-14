import math

import sand3d as s3d


def cross_slide_carriage_alone():
    b0 = cross_slide_carriage_body()
    return s3d.assembly("cross_slide_carriage_alone", b0)


def cross_slide_carriage_body():
    return s3d.group(
        "cross_slide_carriage_body",
        s3d.transform(
            cross_slide_carriage("cross_slide_carriage"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0
        ),
    )


def cross_slide_carriage(name, w=124, length=551, h=101.6):
    rail_t = 16
    rail = s3d.at(s3d.extrude("rail", s3d.rect(w, length - 96), rail_t, both=True), y=-48)
    block_len = 96
    end_y = length / 2 - block_len / 2
    plan = s3d.poly(
        [
            (-w / 2, 0),
            (w / 2, 0),
            (w / 2, block_len - 18),
            (w / 2 - 26, block_len),
            (-w / 2 + 26, block_len),
            (-w / 2, block_len - 18),
        ]
    )
    block = s3d.at(s3d.extrude("carriage", plan, h, both=True), y=end_y - block_len / 2)
    s3d.hole(
        block,
        8,
        on=[
            s3d.local(block, x=46, y=32),
            s3d.local(block, x=0, y=80),
            s3d.local(block, x=-46, y=32),
        ],
    )
    s3d.join(rail, block)
    return rail
