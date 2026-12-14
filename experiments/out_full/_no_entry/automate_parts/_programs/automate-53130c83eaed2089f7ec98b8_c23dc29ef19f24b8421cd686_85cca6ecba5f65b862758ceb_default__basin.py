import math

import sand3d as s3d


def basin_alone():
    b0 = basin_body()
    return s3d.assembly("basin_alone", b0)


def basin_body():
    return s3d.group(
        "basin_body",
        s3d.transform(basin("basin"), x=0, y=0, z=75, rx=0, ry=0, rz=0),
    )


def basin(name, w=550, d=300, h=150, wall=22, bottom=28, radius=100, corner=30):
    outer = s3d.loft(
        name,
        s3d.station(-h / 2, w - 2 * radius, d - radius, y=radius / 2, n=40),
        s3d.station(
            -h / 2 + radius / 8,
            w - radius,
            d - radius / 2 - corner / 3,
            y=(radius / 2 + corner / 3) / 2,
            n=40,
        ),
        s3d.station(-h / 2 + radius / 2, w - corner, d - corner * 2 / 3, y=corner / 3, n=40),
        s3d.station(h / 2 - corner / 2, w, d, n=40),
        s3d.station(h / 2, w - corner / 2, d, n=40),
    )
    front_outline(outer, w, d, h, corner)
    bowl_cavity(outer, w, d, h, wall, bottom)
    return outer


def front_outline(ob, w, d, h, corner):
    plan = s3d.poly(
        [
            (-w / 2, d / 2),
            (w / 2, d / 2),
            (w / 2, -d / 4),
            s3d.spline(
                [
                    (w / 2, -d / 4),
                    (w / 2 - corner / 2, -d / 3),
                    (w / 4, -d * 0.46),
                    (0, -d / 2),
                    (-w / 4, -d * 0.46),
                    (-w / 2 + corner / 2, -d / 3),
                    (-w / 2, -d / 4),
                ],
                tangents=((0, -1), (0, 1)),
            ),
        ]
    )
    tool = s3d.at(s3d.extrude("front envelope", plan, h * 2), z=-h * 1.5)
    s3d.fillet(tool, corner / 2, edges="top")
    return s3d.intersect(ob, tool)


def bowl_cavity(ob, w, d, h, wall, bottom):
    cavity = s3d.loft(
        "bowl",
        s3d.station(-h / 2 + bottom, w * 0.20, d * 0.15),
        s3d.station(-h / 2 + bottom * 1.4, w * 0.48, d * 0.34),
        s3d.station(-h / 2 + bottom * 2, w * 0.65, d * 0.52),
        s3d.station(h * 0.15, w * 0.84, d * 0.74),
        s3d.station(h / 2 - wall / 2, w - 2 * wall, d - 2 * wall),
        s3d.station(h / 2 + wall, w - 2 * wall, d - 2 * wall),
    )
    return s3d.cut(ob, cavity)
