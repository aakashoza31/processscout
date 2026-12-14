import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=7.51, rx=0, ry=0, rz=0),
    )


def guide_rail(
    name,
    length=74.17,
    width=13.78,
    height=15.02,
    thickness=1.47,
    pin_pitch=63.5,
    pin_d=2.88,
    shoulder_d=4.03,
):
    bottom = -height / 2
    deck = 3.13
    top = deck + thickness
    part = s3d.at(s3d.extrude(name, shelf_outline(length, width), thickness), z=deck)
    drill_deck(part, 3.17, 37.94, -0.16)
    wall_t = 1.45
    back = s3d.at(
        s3d.box("back", length - 2 * 2.85, wall_t, height / 2 - top), y=-(width - wall_t) / 2, z=top
    )
    cap = s3d.at(
        s3d.box("end", wall_t, width - 2.86, height / 2 - top),
        x=(length - wall_t) / 2,
        y=2.86 / 2,
        z=top,
    )
    other = s3d.transform(s3d.copy(cap), mirror="x")
    part = s3d.join(part, back, cap, other)
    post = stepped_post(pin_d, shoulder_d, bottom, -2.97, deck)
    posts = s3d.at(post, on=s3d.grid(2, 1, pin_pitch).move(y=-2.22))
    return s3d.join(part, posts)


def shelf_outline(length, width):
    end = length / 2
    front = width / 2
    return s3d.poly(
        [
            (-end, -front),
            (end, -front),
            (end, front),
            (28.92, front),
            (28.92, 4.83),
            s3d.tangent_arc((26.38, 2.29)),
            (9.97, 2.29),
            s3d.arc(center=(7.43, 4.83), r=2.54, start=270, end=210),
            (6.0, 3.56),
            s3d.tangent_arc((4.73, 4.73)),
            (-4.73, 4.73),
            s3d.tangent_arc((-6.0, 3.56)),
            (-6.0, 2.29),
            (-9.97, 2.29),
            (-26.38, 2.29),
            s3d.arc(center=(-26.38, 4.83), r=2.54, start=270, end=180),
            (-28.92, front),
            (-end, front),
        ]
    )


def drill_deck(part, diameter, pitch, y):
    return s3d.hole(part, diameter, on=s3d.grid(2, 1, pitch).move(y=y))


def stepped_post(d, shoulder, bottom, step, deck):
    post = s3d.at(s3d.cylinder("post", d, step - bottom), z=bottom)
    boss = s3d.at(s3d.cylinder("boss", shoulder, deck - step), z=step)
    return s3d.join(post, boss)
