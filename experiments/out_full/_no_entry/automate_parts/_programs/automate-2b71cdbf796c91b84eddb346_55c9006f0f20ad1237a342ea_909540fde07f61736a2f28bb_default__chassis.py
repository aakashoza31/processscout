import math

import sand3d as s3d


def chassis_alone():
    b0 = chassis_body()
    return s3d.assembly("chassis_alone", b0)


def chassis_body():
    return s3d.group(
        "chassis_body",
        s3d.transform(chassis("chassis"), x=0, y=0, z=22.21, rx=0, ry=0, rz=0),
    )


def chassis(name, w=101.3, d=77.37, h=41.56, floor=-21.31, deck=-2.26, wall=3.17, recess=12.7):
    base = chassis_pan(name, w, d, floor, deck)
    s3d.join(base, dorsal_fin(w, d, h, deck, floor))
    s3d.join(base, rear_wing(w, d, h, floor, deck, wall))
    front_recesses(base, w, d, floor, deck, recess, wall)
    return base


def chassis_pan(name, w, d, floor, deck):
    thick = deck - floor
    pan = s3d.loft(
        name,
        s3d.station(-w / 2, thick, d * 0.40, n=6),
        s3d.station(-w * 0.42, thick, d * 0.48, n=6),
        s3d.station(-w * 0.25, thick, d * 0.42, n=6),
        s3d.station(0, thick, d * 0.66, n=6),
        s3d.station(w * 0.26, thick, d * 0.98, n=6),
        s3d.station(w / 2, thick, d * 0.97, n=6),
    )
    return s3d.at(pan, ry=90, z=(floor + deck) / 2)


def dorsal_fin(w, d, h, deck, floor):
    fin = s3d.body(
        "fin",
        s3d.spline(
            [(-w * 0.48, d * 0.04), (-w * 0.25, d * 0.11), (0, d * 0.22), (w * 0.315, d * 0.26)]
        ),
        s3d.spline([(-w * 0.48, deck), (-w * 0.25, h * 0.24), (0, h * 0.46), (w * 0.315, h / 2)]),
        floor,
        n=1.5,
    )
    return s3d.at(fin, rz=-90)


def rear_wing(w, d, h, floor, deck, wall):
    top = h * 0.40
    post = s3d.at(
        s3d.box("post", wall, wall, top - floor - wall), x=-w / 2 + wall / 2, z=floor, y=d * 0.18
    )
    twin = s3d.transform(s3d.copy(post), mirror="y")
    bar = s3d.at(
        s3d.extrude("wing", s3d.rect(wall * 2, wall * 2, r=wall / 2), d * 0.44, both=True),
        rx=90,
        x=-w / 2 + wall,
        z=top - wall,
    )
    return s3d.join(post, twin, bar)


def front_recesses(base, w, d, floor, deck, recess, wall):
    face = s3d.Frame((w / 2, 0, (floor + deck) / 2), normal=(1, 0, 0))
    s3d.pocket(
        base,
        s3d.rect(recess, recess + wall, r=wall),
        on=s3d.grid(2, 1, d * 0.78, on=face),
        depth=recess,
    )
    s3d.pocket(base, s3d.rect(wall * 3, wall * 2), depth=recess / 2, on=face)
    s3d.hole(base, wall, on=s3d.Frame((-w * 0.30, -d / 2, floor + wall), normal=(0, -1, 0)))
