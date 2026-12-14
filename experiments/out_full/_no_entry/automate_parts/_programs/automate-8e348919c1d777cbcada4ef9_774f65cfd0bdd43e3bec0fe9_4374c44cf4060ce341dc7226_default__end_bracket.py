import math

import sand3d as s3d


def end_bracket_alone():
    b0 = end_bracket_body()
    return s3d.assembly("end_bracket_alone", b0)


def end_bracket_body():
    return s3d.group(
        "end_bracket_body",
        s3d.transform(end_bracket("end_bracket"), x=0, y=0, z=14, rx=0, ry=0, rz=0),
    )


def end_bracket(
    name,
    width=21.76,
    depth=37.6,
    height=28,
    wall=1.9,
    radius=6,
    web_width=10,
    notch_y=0.65,
    lip=3,
    tail_width=9.75,
):
    y = depth / 2 - radius
    z = height / 2 - radius
    xmin = width / 2 - web_width
    inner = radius - wall
    outline = s3d.poly(
        [
            (-depth / 2, -height / 2),
            (y, -height / 2),
            s3d.arc(center=(y, -z), r=radius, start=-90, end=0),
            (depth / 2, z),
            s3d.arc(center=(y, z), r=radius, start=0, end=90),
            (-depth / 2, height / 2),
            (-depth / 2, height / 2 - wall),
            (y, height / 2 - wall),
            s3d.arc(center=(y, z), r=inner, start=90, end=0),
            (depth / 2 - wall, -z),
            s3d.arc(center=(y, -z), r=inner, start=0, end=-90),
            (-depth / 2, -height / 2 + wall),
        ]
    )
    ob = s3d.at(s3d.extrude(name, outline, width, both=True), rx=90, rz=90)
    slope = (width - web_width) / depth
    tip_right = -width / 2 + tail_width
    step_right = tip_right + (notch_y + depth / 2) * slope
    plan = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (tip_right, -depth / 2),
            (step_right, notch_y),
            (width / 2, notch_y),
            (width / 2, depth / 2),
            (xmin, depth / 2),
        ]
    )
    mask = s3d.extrude("flange trim", plan, height, both=True)
    ob = s3d.intersect(ob, mask)
    trim = s3d.at(
        s3d.box("lower trim", width, depth, height / 2), x=xmin - width / 2, z=-height / 2
    )
    ob = s3d.cut(ob, trim)
    ob = add_lips(ob, web_width, xmin, y - wall / 2, height, wall, lip)
    return ob


def add_lips(ob, width, xmin, y, height, wall, lip):
    profile = s3d.poly(
        [
            (y - lip, height / 2 - wall),
            (y, height / 2 - wall),
            (y + wall / 4, height / 2 - wall - lip),
            (y - lip - wall / 4, height / 2 - wall - lip),
        ]
    )
    rib = s3d.at(
        s3d.extrude("retaining lip", profile, width, both=True), rx=90, rz=90, x=xmin + width / 2
    )
    other = s3d.transform(s3d.copy(rib), mirror="z")
    return s3d.join(ob, rib, other)
