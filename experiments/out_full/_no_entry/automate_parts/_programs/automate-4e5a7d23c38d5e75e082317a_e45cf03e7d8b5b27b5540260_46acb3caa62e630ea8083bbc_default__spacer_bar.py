import math

import sand3d as s3d


def spacer_bar_alone():
    b0 = spacer_bar_body()
    return s3d.assembly("spacer_bar_alone", b0)


def spacer_bar_body():
    return s3d.group(
        "spacer_bar_body",
        s3d.transform(spacer_bar("spacer_bar"), x=0, y=0, z=1.6, rx=0, ry=0, rz=0),
    )


def spacer_bar(
    name,
    length=31.2,
    width=7.8,
    height=3.2,
    bore_d=1.2,
    boss_d=2.8,
    pitch=7.8,
    wall=1.4,
    recess=0.2,
    lip_height=0.4,
    cavity_depth=1.8,
):
    body = s3d.at(
        s3d.extrude(name, s3d.rect(length, width), height - lip_height, both=True), z=lip_height / 2
    )
    rim = s3d.at(
        s3d.extrude("lower_rim", s3d.rect(length - 2 * recess, width - 2 * recess), lip_height),
        z=-height / 2,
    )
    s3d.join(body, rim)
    underside_cavity(body, length - 2 * wall, width - 2 * wall, height, cavity_depth)
    blind_bosses(body, boss_d, bore_d, pitch, height, cavity_depth)
    return body


def underside_cavity(body, length, width, height, depth):
    return s3d.pocket(body, s3d.rect(length, width), depth=depth, on=s3d.bbox(body, "-Z"))


def blind_bosses(body, diameter, bore, pitch, height, depth):
    bosses = s3d.at(s3d.cylinder("boss", diameter, depth), on=s3d.grid(3, 1, pitch), z=-height / 2)
    s3d.join(body, bosses)
    s3d.hole(body, bore, depth=depth, on=s3d.grid(3, 1, pitch, on=s3d.bbox(body, "-Z")))
    return body
