import math

import sand3d as s3d


def raspberry_pi_base_alone():
    b0 = raspberry_pi_base_body()
    return s3d.assembly("raspberry_pi_base_alone", b0)


def raspberry_pi_base_body():
    return s3d.group(
        "raspberry_pi_base_body",
        s3d.transform(raspberry_pi_base("raspberry_pi_base"), x=0, y=0, z=7.9, rx=0, ry=0, rz=0),
    )


def raspberry_pi_base(
    name,
    w=73.8,
    d=96.25,
    h=15.8,
    floor_t=4.5,
    wall=2,
    inner_w=58,
    back_y=46.125,
    front_y=-42.475,
    post_pitch=49,
    post_y=-6.625,
    post_span=58,
    ear_d=7.8,
):
    bottom = -h / 2
    floor_top = bottom + floor_t
    length = back_y - front_y
    middle = (back_y + front_y) / 2
    base = s3d.at(
        s3d.extrude(name, s3d.rect(inner_w + 2 * wall, length + wall, r=wall), floor_t),
        y=middle,
        z=bottom,
    )
    rail = s3d.at(
        s3d.extrude("side", s3d.rect(wall, length), h), x=-(inner_w + wall) / 2, y=middle, z=bottom
    )
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    end = s3d.at(
        s3d.extrude("back", s3d.rect(inner_w + 2 * wall, wall), h - wall),
        y=back_y + wall / 2,
        z=bottom,
    )
    front = s3d.at(s3d.extrude("front", s3d.rect(inner_w, wall), h), y=front_y + wall / 2, z=bottom)
    s3d.join(base, rail, twin, end, front)
    add_ears(base, pitch=w - ear_d, y=back_y - 3.675, diameter=ear_d, height=h, bottom=bottom)
    add_ears(base, pitch=post_pitch + 1, y=front_y - 1.75, diameter=ear_d, height=h, bottom=bottom)
    pads = s3d.at(
        s3d.cylinder("pad", 12, 2.25),
        on=s3d.grid(2, 2, post_pitch, post_span).move(y=post_y),
        z=floor_top,
    )
    s3d.join(base, pads)
    posts = s3d.at(
        s3d.cylinder("post", 5.8, 7),
        on=s3d.grid(2, 2, post_pitch, post_span).move(y=post_y),
        z=floor_top,
    )
    s3d.join(base, posts)
    s3d.hole(
        base, 2.3, depth=7, on=s3d.grid(2, 2, post_pitch, post_span).move(y=post_y, z=floor_top + 7)
    )
    s3d.hole(base, 5.5, on=s3d.grid(2, 1, 40).move(y=2.83))
    s3d.hole(base, 5.5, on=s3d.grid(2, 2, 20, 40).move(y=2.83))
    vents(base, length=24, width=6, y=2.83, spacing=30, cross_pitch=14)
    notch(base, x=0, y=front_y, width=44, depth=wall * 2, bottom=h / 2 - 2.5, height=h)
    notch(base, x=0, y=front_y, width=17, depth=wall * 2, bottom=floor_top + 1, height=h)
    notch(base, x=(inner_w + wall) / 2, y=-28, width=wall * 2, depth=12, bottom=h / 2 - 5, height=h)
    notch(
        base, x=(inner_w + wall) / 2, y=-6.5, width=wall * 2, depth=21, bottom=h / 2 - 5, height=h
    )
    return base


def notch(base, x, y, width, depth, bottom, height):
    tool = s3d.at(s3d.extrude("connector", s3d.rect(width, depth), height), x=x, y=y, z=bottom)
    s3d.cut(base, tool)


def add_ears(base, pitch, y, diameter, height, bottom):
    ears = s3d.at(
        s3d.cylinder("ear", diameter, height), on=s3d.grid(2, 1, pitch).move(y=y), z=bottom
    )
    s3d.join(base, ears)
    s3d.hole(base, 2.8, depth=10, on=s3d.grid(2, 1, pitch).move(y=y, z=bottom + height))


def vents(base, length, width, y, spacing, cross_pitch):
    s3d.pocket(base, s3d.ellipse(length, width), on=s3d.grid(1, 2, 0, 2 * spacing).move(y=y))
    s3d.pocket(base, s3d.ellipse(width, length), on=s3d.grid(2, 1, cross_pitch).move(y=y))
