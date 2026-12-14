import math

import sand3d as s3d


def outer_guide_rail_alone():
    b0 = outer_guide_rail_body()
    return s3d.assembly("outer_guide_rail_alone", b0)


def outer_guide_rail_body():
    return s3d.group(
        "outer_guide_rail_body",
        s3d.transform(outer_guide_rail("outer_guide_rail"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def outer_guide_rail(
    name,
    length=200,
    depth=41,
    height=40,
    wall=10,
    recess=5,
    slot_width=9.5,
    small_bore=2.5,
    bore=4,
    pin_d=3,
    track_start=20.5,
    pocket_start=-60.5,
    upper_start=-49,
    lower_start=-4.5,
):
    face_y = depth / 2 - wall
    rail = s3d.at(
        s3d.extrude(name, s3d.rect(length, wall), height, both=True), y=(depth - wall) / 2
    )
    rail = guide_tracks(rail, length, face_y, track_start)
    rail = face_recess(rail, pocket_start, slot_width, height - 2 * recess, 0, face_y, recess)
    rail = face_recess(
        rail, upper_start, slot_width, recess, height / 2 - recess / 2, face_y, recess
    )
    rail = face_recess(
        rail, lower_start, slot_width, recess, -height / 2 + recess / 2, face_y, recess
    )
    rail = mounting_bores(rail, length, depth, height, wall, bore, small_bore)
    pin = s3d.at(
        s3d.extrude("pin", s3d.circle(pin_d), depth - wall, both=True),
        rx=90,
        x=-length / 2 + wall,
        y=-recess,
        z=-height / 4,
    )
    return s3d.join(rail, pin)


def face_recess(rail, x, width, height, z, y, depth):
    return s3d.pocket(
        rail, s3d.rect(width, height), depth=depth, on=s3d.Frame((x + width / 2, y, z), (0, -1, 0))
    )


def mounting_bores(rail, length, depth, height, wall, bore, small_bore):
    front = s3d.Frame((0, depth / 2, 0), (0, 1, 0))
    rail = s3d.hole(rail, bore, on=s3d.grid(2, 1, length - 2 * wall, on=front))
    return s3d.hole(
        rail, small_bore, on=s3d.grid(2, 2, length - 2 * wall, height - 2 * bore, on=front)
    )


def guide_tracks(rail, length, y, start, reach=6, low=3.5, high=10.8):
    profile = s3d.poly(
        [
            (y - 1, low - 1),
            (y + reach, low + reach / 2),
            (y + reach * 2 / 3, high),
            (y - 1, high - reach / 3),
        ]
    )
    tool = s3d.extrude("angled_track", profile, length / 2 - start)
    tool = s3d.at(tool, rx=90, rz=90, x=start)
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(rail, tool, twin)
