import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=23.41, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=50,
    d=40,
    h=46,
    t=5,
    wall=6,
    rib=10,
    lip=3,
    corner=2,
    bore=4.5,
    scallop=13,
    pitch=18.38,
    datum=0.3296,
):
    yc = -datum
    front = yc - d / 2
    back = yc + d / 2
    inner = back - wall
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner), t), y=yc)
    upright = upright_profile("upright", w, back, inner, h, lip)
    base = s3d.join(base, upright)
    brace = s3d.poly([(front, t), (inner, t), (inner, h - 2 * (wall + lip) + corner)])
    brace = s3d.at(s3d.extrude("rib", brace, rib, both=True), rx=90, rz=90)
    base = s3d.join(base, brace)
    base = mounting_holes(base, bore, pitch, yc)
    base = lower_reliefs(base, scallop, inner - 1, t, h - 2 * scallop)
    return s3d.transform(base, z=-h / 2 - datum)


def upright_profile(name, w, back, inner, h, lip):
    radius = back - inner + 2
    profile = s3d.poly(
        [
            (inner, 0),
            (back, 0),
            (back, h - radius),
            s3d.arc(center=(back - radius, h - radius), r=radius, start=0, end=90),
            (inner - lip, h),
            s3d.arc(center=(inner - lip, h - lip), r=lip, start=90, end=270),
            (inner - lip, h - 2 * lip),
            s3d.arc(center=(inner - lip, h - 3 * lip), r=lip, start=90, end=0),
            (inner, 0),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, w, both=True), rx=90, rz=90)


def mounting_holes(ob, d, pitch, y):
    return s3d.hole(ob, d, on=s3d.ring(4, pitch, start=45, on=s3d.Frame((0, y, 0))))


def lower_reliefs(ob, d, y, z, depth):
    return s3d.hole(ob, d, depth=depth, on=s3d.grid(2, 1, d * 2, on=s3d.Frame((0, y, z + depth))))
