import math

import sand3d as s3d


def pivot_bearing_alone():
    b0 = pivot_bearing_body()
    return s3d.assembly("pivot_bearing_alone", b0)


def pivot_bearing_body():
    return s3d.group(
        "pivot_bearing_body",
        s3d.transform(pivot_bearing("pivot_bearing"), x=0, y=0, z=8.24, rx=0, ry=0, rz=0),
    )


def pivot_bearing(
    name,
    width=12,
    depth=12,
    height=16,
    foot_thickness=3,
    bore_d=4.5,
    edge_radius=2,
    bore_height=1.75,
):
    top = bore_height + width / 2
    bottom = top - height
    outline = s3d.poly(
        [
            (-width / 2, bottom - edge_radius),
            (width / 2, bottom - edge_radius),
            (width / 2, bore_height),
            s3d.arc(center=(0, bore_height), r=width / 2, start=0, end=180),
        ]
    )
    upright = s3d.extrude(name, outline, depth / 2)
    upright = round_front(upright, edge_radius)
    upright = s3d.at(upright, rx=90, y=depth / 2)
    limit = s3d.at(
        s3d.extrude("trim", s3d.rect(width, depth), height, both=True), z=(bottom + top) / 2
    )
    upright = s3d.intersect(upright, limit)
    foot = s3d.at(
        s3d.extrude("foot", s3d.rect(width, depth, r=edge_radius), foot_thickness), z=bottom
    )
    part = s3d.join(upright, foot)
    return bearing_bore(part, bore_d, depth / 2, bore_height)


def round_front(ob, radius):
    return s3d.fillet(ob, radius, edges="bottom")


def bearing_bore(ob, diameter, front, height):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, front, height), normal=(0, 1, 0)))
