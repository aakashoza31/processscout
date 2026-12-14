import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def guide_rail(
    name,
    w=80,
    length=200,
    h=35,
    chamfer=5,
    trough_d=45,
    trough_z=22.5,
    bore_d=8,
    side_depth=15,
    bottom_depth=10,
    slot_w=11,
    slot_l=21,
    slot_pitch=40,
    recess_d=30,
    recess_depth=12,
    end_pitch=150,
    side_pitch=30,
    recess_radius=32,
):
    rail = s3d.extrude(
        name,
        s3d.rect(w, h, chamfer=chamfer),
        length,
        both=True,
        on=s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1)),
    )
    s3d.hole(rail, trough_d, on=s3d.Frame((0, 0, trough_z), normal=(0, 1, 0)))
    s3d.pocket(
        rail,
        s3d.rect(slot_w, slot_l),
        depth=h - bottom_depth,
        on=s3d.grid(1, 3, 0, slot_pitch).move(z=h / 2),
    )
    quadrant_holes(
        rail,
        w,
        h,
        bore_d,
        side_depth,
        bottom_depth,
        side_pitch,
        end_pitch,
        length,
        trough_z - h / 2 - chamfer,
    )
    diagonal_recess(rail, recess_d, recess_depth, trough_z, -end_pitch / 2, recess_radius)
    quarter = s3d.at(s3d.box("quarter", w / 2, length / 2, h), x=-w / 4, y=-length / 4, z=-h / 2)
    rail = s3d.intersect(rail, quarter)
    rail = s3d.join(rail, s3d.transform(s3d.copy(rail), mirror="x"))
    rail = s3d.join(rail, s3d.transform(s3d.copy(rail), mirror="y"))
    return rail


def quadrant_holes(rail, width, height, diameter, depth, base_depth, pitch, end_pitch, length, z):
    s3d.hole(
        rail, diameter, depth=depth, on=s3d.Frame((-width / 2, -pitch / 2, z), normal=(-1, 0, 0))
    )
    s3d.hole(
        rail, diameter, depth=depth, on=s3d.Frame((-width / 2, -pitch * 1.5, z), normal=(-1, 0, 0))
    )
    s3d.hole(
        rail,
        diameter,
        depth=base_depth,
        on=s3d.Frame((-(length - end_pitch) / 2, -pitch, -height / 2), normal=(0, 0, -1)),
    )
    s3d.hole(
        rail,
        diameter,
        depth=base_depth,
        on=s3d.Frame((0, -end_pitch / 2 - pitch / 2, -height / 2), normal=(0, 0, -1)),
    )
    s3d.hole(
        rail,
        diameter,
        depth=base_depth,
        on=s3d.Frame((0, -end_pitch / 2 + pitch / 2, -height / 2), normal=(0, 0, -1)),
    )


def diagonal_recess(rail, diameter, depth, trough_z, y, radius):
    x = (radius + depth / 2) / math.sqrt(2)
    z = trough_z - radius / math.sqrt(2) + depth / (2 * math.sqrt(2))
    s3d.hole(rail, diameter, depth=depth, on=s3d.Frame((-x, y, z), normal=(-1, 0, 1)))
