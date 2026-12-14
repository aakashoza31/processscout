import math

import sand3d as s3d


def part_f_alone():
    b0 = part_f_body()
    return s3d.assembly("part_f_alone", b0)


def part_f_body():
    return s3d.group(
        "part_f_body",
        s3d.transform(part_f("part_f"), x=0, y=0, z=85, rx=0, ry=0, rz=0),
    )


def part_f(
    name,
    w=242,
    d=200,
    h=170,
    t=2,
    bend=4.3,
    deck_z=36,
    side_y=76,
    rear_x=-82,
    tab_x=-44,
    hole_d=6.5,
):
    end_x = w / 2 - t / 2
    bottom = -h / 2
    top = h / 2
    deck = s3d.at(
        s3d.extrude(name, s3d.rect(end_x - tab_x, d - 2 * (d / 2 - side_y)), t, both=True),
        x=(end_x + tab_x) / 2,
        z=deck_z,
    )
    side = side_wall("side", rear_x, end_x, side_y, deck_z - t / 2, bottom, t)
    side2 = s3d.transform(s3d.copy(side), mirror="y")
    back = s3d.at(
        s3d.extrude("back", s3d.rect(t, side_y - 26), deck_z - t / 2 - bottom, both=True),
        x=rear_x,
        y=(side_y + 26) / 2,
        z=(deck_z - t / 2 + bottom) / 2,
    )
    back2 = s3d.transform(s3d.copy(back), mirror="y")
    flange = mount_flange("mount", -w / 2, rear_x, 26, bottom, deck_z - t / 2, t, hole_d)
    flange2 = s3d.transform(s3d.copy(flange), mirror="y")
    tab = upright("upright", tab_x, side_y - bend, deck_z + t / 2, top, t, hole_d)
    tab2 = upright("upright_end", end_x, side_y - bend, deck_z + t / 2, top, t, hole_d)
    foot = foot_pair("foot", rear_x + bend, end_x - bend, side_y, d / 2, bottom, t)
    foot2 = s3d.transform(s3d.copy(foot), mirror="y")
    return s3d.join(deck, side, side2, back, back2, flange, flange2, tab, tab2, foot, foot2)


def side_wall(name, x0, x1, y, z0, z1, t):
    span = x1 - x0
    profile = s3d.poly(
        [
            (x0, z0),
            (x1, z0),
            (x1, z1),
            (x1 - span / 8, z1),
            (x1 - span / 4, z0 - 25),
            (x0 + span / 4, z0 - 25),
            (x0 + span / 8, z1),
            (x0, z1),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, t, both=True), rx=90, y=y)


def mount_flange(name, x0, x1, y, z0, z1, t, hole_d):
    ob = s3d.extrude(name, s3d.rect(x1 - x0, z1 - z0, r=8), t, both=True)
    ob = s3d.at(ob, rx=90, x=(x0 + x1) / 2, y=y, z=(z0 + z1) / 2)
    return s3d.hole(
        ob,
        hole_d,
        on=s3d.grid(
            1, 2, 0, 60, on=s3d.Frame(((x0 + x1) / 2, y + t / 2, (z0 + z1) / 2), normal=(0, 1, 0))
        ),
    )


def upright(name, x, half, z0, z1, t, hole_d):
    profile = s3d.poly(
        [
            (-half, z0),
            (half, z0),
            (half, z1 - 10),
            s3d.tangent_arc((half - 10, z1)),
            (20, z1),
            (20, z1 - 20),
            s3d.arc(center=(0, z1 - 20), r=20, start=0, end=-180),
            (-20, z1),
            (-half + 10, z1),
            s3d.tangent_arc((-half, z1 - 10)),
        ]
    )
    ob = s3d.at(s3d.extrude(name, profile, t, both=True), rx=90, rz=90, x=x)
    return s3d.hole(
        ob, hole_d, on=s3d.grid(2, 1, 80, on=s3d.Frame((x + t / 2, 0, z1 - 20), normal=(1, 0, 0)))
    )


def foot_pair(name, x0, x1, y0, y1, z, t):
    length = 24
    ob = s3d.at(
        s3d.extrude(name, s3d.rect(length, y1 - y0, r=4), t),
        x=x0 + length / 2,
        y=(y0 + y1) / 2,
        z=z,
    )
    other = s3d.at(s3d.copy(ob), x=x1 - length / 2)
    return s3d.join(ob, other)
