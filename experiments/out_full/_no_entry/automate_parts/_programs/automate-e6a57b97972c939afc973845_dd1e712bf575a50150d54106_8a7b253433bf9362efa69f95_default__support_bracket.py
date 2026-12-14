import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    length=150,
    width=85,
    height=100,
    base_t=30,
    wall=5,
    web_t=30,
    web_x=-20,
    bore_d=22,
    recess_d=60,
    bore_z=17.5,
    drill_depth=21,
):
    floor = -height / 2 + base_t
    part = s3d.at(s3d.box(name, length, width, base_t), z=-height / 2)
    web = s3d.at(s3d.box("web", web_t, width, height - base_t), x=web_x, z=floor)
    part = s3d.join(part, web)
    part = add_ribs(part, length, width, height, wall, web_x, web_t, floor, bore_z)
    part = central_bore(part, web_x, web_t, bore_d, recess_d, bore_z)
    part = top_drillings(part, width, height, wall, web_x, drill_depth)
    return cross_drillings(part, web_x, web_t, wall, bore_z)


def add_ribs(part, length, width, height, wall, web_x, web_t, floor, bore_z):
    rear = web_x - web_t / 2
    front = web_x + web_t / 2
    profile = s3d.poly(
        [(-length / 2, floor), (rear, height / 2), (front, height / 2), (front, floor)]
    )
    rib = s3d.at(s3d.extrude("rear_rib", profile, wall, both=True), rx=90, y=(width - wall) / 2)
    part = s3d.join(part, rib, s3d.transform(s3d.copy(rib), mirror="y"))
    high_profile = s3d.poly(
        [
            (front, floor),
            (front, height / 2 - wall * 2),
            (wall * 5, height * 0.28),
            (wall * 7, floor),
        ],
        fillet=wall,
    )
    high = s3d.at(
        s3d.extrude("high_rib", high_profile, wall, both=True), rx=90, y=-(width - wall) / 2
    )
    low_profile = s3d.poly([(front, floor), (front, wall * 4), (wall * 7, floor)], fillet=wall / 2)
    low = s3d.at(s3d.extrude("low_rib", low_profile, wall, both=True), rx=90, y=(width - wall) / 2)
    part = s3d.join(part, high, low)
    return s3d.hole(
        part, wall * 2, on=s3d.Frame((wall * 2, -width / 2, bore_z), normal=(0, -1, 0)), depth=wall
    )


def central_bore(part, web_x, web_t, bore_d, recess_d, bore_z):
    part = s3d.hole(
        part, bore_d, on=s3d.Frame((web_x + web_t / 2, 0, bore_z), normal=(1, 0, 0)), depth=web_t
    )
    return s3d.hole(
        part,
        recess_d,
        on=s3d.Frame((web_x - web_t / 2, 0, bore_z), normal=(-1, 0, 0)),
        depth=web_t / 3,
    )


def top_drillings(part, width, height, wall, web_x, depth):
    small = s3d.Frame((web_x + wall * 1.4, 0, height / 2))
    part = s3d.hole(part, wall, on=s3d.grid(1, 2, 0, width - wall * 4, on=small), depth=depth)
    large = s3d.Frame((web_x - wall * 1.4, 0, height / 2))
    return s3d.hole(part, wall + 1, on=s3d.grid(1, 2, 0, width - wall * 3.2, on=large), depth=depth)


def cross_drillings(part, web_x, web_t, wall, bore_z):
    start = web_x - web_t / 2 + web_t / 3
    frame = s3d.Frame((start, 0, bore_z), normal=(-1, 0, 0))
    part = s3d.hole(part, wall, on=s3d.grid(2, 1, wall * 8, on=frame), depth=web_t / 2 - wall / 2)
    return s3d.hole(
        part,
        wall + 1,
        on=s3d.Frame((start, 0, bore_z + wall * 4), normal=(-1, 0, 0)),
        depth=web_t / 2 - wall / 2,
    )
