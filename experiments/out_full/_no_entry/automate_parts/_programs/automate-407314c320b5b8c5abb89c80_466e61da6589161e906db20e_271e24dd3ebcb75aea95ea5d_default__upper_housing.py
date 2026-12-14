import math

import sand3d as s3d


def upper_housing_alone():
    b0 = upper_housing_body()
    return s3d.assembly("upper_housing_alone", b0)


def upper_housing_body():
    return s3d.group(
        "upper_housing_body",
        s3d.transform(upper_housing("upper_housing"), x=0, y=0, z=12.12, rx=0, ry=0, rz=0),
    )


def upper_housing(
    name,
    w=162,
    d=129.9,
    h=21,
    wall=3,
    corner=9,
    slope_start=45,
    slope_drop=10,
    dial_d=50,
    dial_pitch=90,
    dial_y=9.66,
    aux_d=32.2,
    aux_x=54.83,
    aux_y=-38.46,
):
    body = s3d.extrude(name, housing_outline(w, d, corner), h, both=True)
    s3d.fillet(body, wall, edges="top")
    roof_cut(body, w, d, h / 2, slope_start, slope_drop)
    cavity = s3d.at(
        s3d.extrude("inside", housing_outline(w - 2 * wall, d - 2 * wall, corner - wall), h - wall),
        z=-h / 2,
    )
    roof_cut(cavity, w, d, h / 2 - wall, slope_start, slope_drop)
    body = s3d.cut(body, cavity)
    s3d.hole(body, dial_d, on=s3d.grid(2, 1, dial_pitch).move(y=dial_y, z=h / 2))
    s3d.hole(body, aux_d, on=(aux_x, aux_y))
    s3d.pocket(body, s3d.rect(56, 34), on=s3d.Frame((0, -45, h / 2)))
    s3d.hole(body, 8, on=s3d.grid(1, 2, 0, 14).move(x=-52, y=-40, z=h / 2))
    s3d.pocket(body, s3d.rect(8, 18), on=s3d.Frame((0, 22, h / 2)))
    cross_openings(body, 18, 8, 22, -3, h / 2)
    s3d.hole(body, 2.9, on=s3d.grid(2, 2, 136, 45).move(y=dial_y, z=h / 2))
    s3d.hole(body, 2.9, on=s3d.grid(2, 2, 46, 45).move(y=dial_y, z=h / 2))
    s3d.hole(body, 6, on=s3d.grid(2, 1, 126).move(y=49, z=h / 2))
    s3d.hole(body, 6, on=s3d.grid(2, 1, 90).move(y=53, z=h / 2))
    s3d.pocket(body, s3d.rect(21, 1), on=s3d.grid(1, 4, 0, 2).move(y=43, z=h / 2))
    return s3d.transform(body, z=-0.76)


def cross_openings(ob, size, stem, pitch, y, z):
    frames = s3d.grid(2, 1, pitch).move(y=y, z=z)
    s3d.pocket(ob, s3d.rect(size, stem), on=frames)
    s3d.pocket(ob, s3d.rect(stem, size), on=frames)
    return ob


def housing_outline(w, d, r):
    return s3d.poly(
        [
            (-w / 2, -d / 2 + r),
            (-w / 2 + r, -d / 2 + 2),
            (-w / 4, -d / 2),
            (w / 4, -d / 2),
            (w / 2 - r, -d / 2 + 2),
            (w / 2, -d / 2 + r),
            (w / 2, d / 2 - 20),
            (w / 2 - r, d / 2 - 11),
            (w / 6, d / 2),
            (-w / 6, d / 2),
            (-w / 2 + r, d / 2 - 11),
            (-w / 2, d / 2 - 20),
        ],
        fillet=r,
    )


def roof_cut(ob, w, d, top, start, drop):
    tool = s3d.extrude(
        "roof slope",
        s3d.poly(
            [
                (start, top),
                (d / 2 + 1, top - drop),
                (d, top - drop * 2),
                (d, top + d),
                (start, top + d),
            ]
        ),
        w * 2,
        both=True,
    )
    s3d.cut(ob, s3d.at(tool, rx=90, rz=90))
    side = s3d.extrude(
        "side facet",
        s3d.poly(
            [
                (start + 5, top),
                (d / 2 + 6, top - drop),
                (d, top - drop * 2),
                (d, top + d),
                (start + 5, top + d),
            ]
        ),
        w * 2,
        both=True,
    )
    side = s3d.at(side, rx=90, rz=77)
    twin = s3d.transform(s3d.copy(side), mirror="x")
    return s3d.cut(ob, side, twin)
