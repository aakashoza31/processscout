import math

import sand3d as s3d


def sliding_carriage_alone():
    b0 = sliding_carriage_body()
    return s3d.assembly("sliding_carriage_alone", b0)


def sliding_carriage_body():
    return s3d.group(
        "sliding_carriage_body",
        s3d.transform(sliding_carriage("sliding_carriage"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def sliding_carriage(
    name,
    width=77,
    depth=17,
    height=20,
    leg=9,
    bar_depth=7,
    corner=7,
    toe=3,
    edge=1,
    y_shift=-0.16,
    hole_d=5,
    bore=23,
    pitch=40,
):
    x = width / 2
    y = depth / 2 + y_shift
    inner = x - leg
    back = y - bar_depth
    bottom = y - depth
    outline = s3d.poly(
        [
            (-x + corner, y),
            (x - corner, y),
            s3d.arc(center=(x - corner, back), r=corner, start=90, end=0),
            (x, bottom + toe),
            s3d.arc(center=(x - toe, bottom + toe), r=toe, start=0, end=-90),
            (inner + toe, bottom),
            s3d.arc(center=(inner + toe, bottom + toe), r=toe, start=270, end=180),
            (inner, back),
            (-inner, back),
            (-inner, bottom + toe),
            s3d.arc(center=(-inner - toe, bottom + toe), r=toe, start=0, end=-90),
            (-x + toe, bottom),
            s3d.arc(center=(-x + toe, bottom + toe), r=toe, start=270, end=180),
            (-x, back),
            s3d.arc(center=(-x + corner, back), r=corner, start=180, end=90),
        ]
    )
    part = s3d.extrude(name, outline, height, both=True)
    carriage_bores(part, pitch, bore, hole_d, back, y, depth - bar_depth - edge)
    return s3d.fillet(part, edge, edges="top bottom")


def carriage_bores(part, pitch, bore, hole_d, back, front, relief_depth):
    s3d.hole(part, hole_d, on=s3d.grid(2, 1, pitch).move(y=front).turn(rx=90))
    s3d.hole(part, bore, depth=relief_depth, on=s3d.grid(2, 1, pitch).move(y=back).turn(rx=-90))
    return part
