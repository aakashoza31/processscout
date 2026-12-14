import math

import sand3d as s3d


def thick_bracket_alone():
    b0 = thick_bracket_body()
    return s3d.assembly("thick_bracket_alone", b0)


def thick_bracket_body():
    return s3d.group(
        "thick_bracket_body",
        s3d.transform(thick_bracket("thick_bracket"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def thick_bracket(
    name,
    width=90,
    depth=90,
    thickness=35,
    rail_w=15,
    tongue_w=10,
    step=5,
    web_depth=30,
    bore_d=24,
    bore_y=-23,
    pin_d=5,
    pin_pitch=23.33,
    pin_y=24.685,
    pin_z=7.88,
):
    low_h = rail_w
    bottom = -thickness / 2
    web = s3d.at(
        s3d.extrude(name, s3d.rect(width, web_depth), low_h), y=(web_depth - depth) / 2, z=bottom
    )
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(rail_w, depth), low_h), x=(width - rail_w) / 2, z=bottom
    )
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_w, depth - web_depth), step),
        x=width / 2 - rail_w - tongue_w / 2,
        y=web_depth / 2,
        z=bottom + step,
    )
    image = s3d.transform(s3d.copy(tongue), mirror="x")
    upright = s3d.at(
        s3d.extrude("upright", s3d.rect(rail_w, depth / 2), thickness),
        x=(width - rail_w) / 2,
        y=depth / 4,
        z=bottom,
    )
    s3d.join(web, rail, twin, tongue, image, upright)
    terminal_bore(web, bore_d, bore_y)
    pin_bores(web, pin_d, width / 2, pin_y, pin_z, pin_pitch, rail_w)
    return web


def terminal_bore(ob, diameter, y):
    s3d.hole(ob, diameter, on=s3d.Frame((0, y, 0)))


def pin_bores(ob, diameter, x, y, z, pitch, depth):
    frame = s3d.Frame((x, y, z), normal=(1, 0, 0), up=(0, 0, 1))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame), depth=depth)
