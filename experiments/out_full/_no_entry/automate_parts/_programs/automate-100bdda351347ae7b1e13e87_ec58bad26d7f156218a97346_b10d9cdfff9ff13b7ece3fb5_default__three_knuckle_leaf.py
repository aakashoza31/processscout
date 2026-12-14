import math

import sand3d as s3d


def three_knuckle_leaf_alone():
    b0 = three_knuckle_leaf_body()
    return s3d.assembly("three_knuckle_leaf_alone", b0)


def three_knuckle_leaf_body():
    return s3d.group(
        "three_knuckle_leaf_body",
        s3d.transform(three_knuckle_leaf("three_knuckle_leaf"), x=0, y=0, z=2.4, rx=0, ry=0, rz=0),
    )


def three_knuckle_leaf(
    name,
    w=17.49,
    length=50.8,
    h=4.81,
    pin_d=2.78,
    root_x=-3.94,
    axis_x=-6.34,
    knuckle_pitch=21.01,
    hole_d=4.19,
    hole_pitch=18.26,
    hole_x=1.6,
    sink_d=5.38,
):
    t = (h - pin_d) / 2
    right = w / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(right - root_x, length), t), x=(right + root_x) / 2, z=pin_d / 2
    )
    leaf = s3d.join(leaf, curled_knuckles(h, pin_d, length, knuckle_pitch, axis_x, root_x))
    return mounting_holes(leaf, hole_d, sink_d, hole_pitch, hole_x)


def curled_knuckles(d, bore, length, pitch, axis_x, root_x):
    gap = 60
    end = 90 + 360 - gap
    profile = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=d / 2, start=90, end=end),
            (bore / 2 * math.cos(math.radians(end)), bore / 2 * math.sin(math.radians(end))),
            s3d.arc(center=(0, 0), r=bore / 2, start=end, end=90),
        ]
    )
    span = length - 2 * pitch
    curl = s3d.at(s3d.extrude("curl", profile, span, both=True), rx=90, x=axis_x)
    tab = s3d.at(
        s3d.extrude("neck", s3d.rect(root_x - axis_x, span), (d - bore) / 2),
        x=(axis_x + root_x) / 2,
        z=bore / 2,
    )
    curl = s3d.join(curl, tab)
    return s3d.at(curl, on=s3d.grid(1, 3, 0, pitch))


def mounting_holes(leaf, d, sink_d, pitch, x):
    return s3d.hole(
        leaf, d, csk=(sink_d, 82), on=s3d.grid(1, 3, 0, pitch, on=s3d.bbox(leaf, "-Z")).move(x=x)
    )
