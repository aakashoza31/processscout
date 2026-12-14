import math

import sand3d as s3d


def linear_guide_rail_alone():
    b0 = linear_guide_rail_body()
    return s3d.assembly("linear_guide_rail_alone", b0)


def linear_guide_rail_body():
    return s3d.group(
        "linear_guide_rail_body",
        s3d.transform(linear_guide_rail("linear_guide_rail"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def linear_guide_rail(
    name,
    length=180,
    width=20,
    height=30,
    bore_d=5,
    foot_h=5,
    lip_h=2,
    slot_h=6,
    end_wall=5,
    bore_inset=5.5,
):
    rail = s3d.extrude(name, s3d.rect(length, width), height / 2)
    foot = s3d.at(
        s3d.extrude("foot", s3d.rect(length, width / 2), foot_h), y=width / 4, z=-height / 2
    )
    web_h = slot_h + 2 * lip_h
    web = s3d.at(s3d.extrude("web", s3d.rect(length, width / 4), web_h), y=width / 8, z=-web_h)
    rail = s3d.join(rail, foot, web)
    rail = guide_slot(rail, length - 2 * end_wall, slot_h, width, -web_h / 2)
    rail = mounting_bores(rail, bore_d, length - 2 * bore_inset, width, height / 4)
    return rail


def guide_slot(rail, length, height, width, z):
    return s3d.pocket(
        rail,
        s3d.rect(length, height),
        depth=width,
        on=s3d.Frame((0, width / 2, z), normal=(0, 1, 0)),
    )


def mounting_bores(rail, diameter, pitch, width, z):
    return s3d.hole(
        rail, diameter, depth=width, on=s3d.grid(2, 1, pitch).move(y=width / 2, z=z).turn(rx=90)
    )
