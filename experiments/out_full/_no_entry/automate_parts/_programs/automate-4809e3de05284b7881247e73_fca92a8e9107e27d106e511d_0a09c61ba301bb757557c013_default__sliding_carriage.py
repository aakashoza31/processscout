import math

import sand3d as s3d


def sliding_carriage_alone():
    b0 = sliding_carriage_body()
    return s3d.assembly("sliding_carriage_alone", b0)


def sliding_carriage_body():
    return s3d.group(
        "sliding_carriage_body",
        s3d.transform(sliding_carriage("sliding_carriage"), x=0, y=0, z=71.19, rx=0, ry=0, rz=0),
    )


def sliding_carriage(
    name,
    w=70.1,
    h=140.7,
    t=1.27,
    corner=10.16,
    plate_y=15,
    rim_depth=7.62,
    collar_d=31.2,
    bore_d=25.4,
    collar_length=21,
    collar_y=-7,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=corner), t), rx=90, y=plate_y + t)
    rim = edge_returns(w, h, t, corner, rim_depth)
    rim = s3d.at(rim, rx=90, y=plate_y + t + rim_depth)
    plate = s3d.join(plate, rim)
    slot_frame = s3d.Frame((-w / 4, plate_y, -h / 2 + corner), (0, -1, 0), (0, 0, 1))
    plate = s3d.pocket(plate, s3d.slot(22, 8), on=slot_frame)
    collar = split_collar(collar_d, bore_d, collar_length, collar_y, t)
    web = s3d.at(
        s3d.extrude("web", s3d.rect(24, 20), plate_y - collar_y - collar_d / 4), rx=90, y=plate_y
    )
    plate = s3d.join(plate, web, collar)
    return plate


def edge_returns(w, h, t, r, depth):
    rim = s3d.extrude("returns", s3d.rect(w, h, r=r), depth)
    rim = s3d.pocket(rim, s3d.rect(w - 4 * t, h - 4 * t, r=r - 2 * t))
    top = s3d.at(s3d.box("top opening", w - 2 * r, depth * 2, depth * 2), y=h / 2, z=-depth / 2)
    # The opening tools lie in the outline's XY plane.
    s3d.delete(top)
    opening = s3d.at(
        s3d.extrude("top opening", s3d.rect(w - 2 * r, 4 * t), depth * 2), y=h / 2, z=-depth / 2
    )
    rim = s3d.cut(rim, opening)
    right = s3d.at(
        s3d.extrude("right relief", s3d.rect(4 * t, 32), depth * 2), x=w / 2, y=-40, z=-depth / 2
    )
    left = s3d.at(
        s3d.extrude("left relief", s3d.rect(4 * t, 20), depth * 2), x=-w / 2, y=-40, z=-depth / 2
    )
    return s3d.cut(rim, right, left)


def split_collar(d, bore, length, y, t):
    collar = s3d.extrude("collar", s3d.circle(d), length, both=True)
    collar = s3d.hole(collar, bore)
    collar = s3d.at(collar, ry=90, y=y)
    slit = s3d.at(s3d.box("split", length + 2 * t, 2 * t, d / 2), y=y, z=0)
    collar = s3d.cut(collar, slit)
    ear = s3d.at(s3d.box("ear", length + 2 * t, 2 * t, 2 * t), y=y - 2 * t, z=d / 2 + 3 * t)
    other = s3d.transform(s3d.copy(ear), y=4 * t)
    return s3d.join(collar, ear, other)
