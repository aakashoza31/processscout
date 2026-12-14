import math

import sand3d as s3d


def enclosure_cover_alone():
    b0 = enclosure_cover_body()
    return s3d.assembly("enclosure_cover_alone", b0)


def enclosure_cover_body():
    return s3d.group(
        "enclosure_cover_body",
        s3d.transform(enclosure_cover("enclosure_cover"), x=0, y=0, z=28.75, rx=0, ry=0, rz=0),
    )


def enclosure_cover(
    name,
    w=98.5,
    d=77.8,
    h=57.5,
    wall=2,
    radius=3,
    body_w=90.6,
    body_d=62,
    crest=16.05,
    slope_low=-11.22,
    aperture_w=70,
    aperture_l=44,
    ear_d=7.8,
    bore=3.8,
    ear_h=6,
    skirt_relief=13.5,
    rib_pitch=18,
    rib_width=3.5,
    slope_angle=40,
    left_bore_x=-43.57,
):
    cx = (body_w - w) / 2
    low = -h / 2
    high = h / 2
    crest_vertex = crest - radius * math.tan(math.radians(slope_angle / 2))
    lower_vertex = slope_low + radius * math.tan(math.radians((90 - slope_angle) / 2))
    outline = s3d.poly(
        [
            (-body_d / 2, low),
            (body_d / 2, low),
            (body_d / 2, high),
            (crest_vertex, high),
            (-body_d / 2, lower_vertex),
        ]
    )
    cover = s3d.extrude(name, outline, body_w, both=True)
    cover = s3d.fillet(cover, radius, edges="all")
    slope_drop = wall / math.cos(math.radians(slope_angle))
    inner_crest = crest_vertex + (slope_drop - wall) / math.tan(math.radians(slope_angle))
    inner_low = lower_vertex + wall * math.tan(math.radians(slope_angle)) - slope_drop
    inner = s3d.poly(
        [
            (-body_d / 2 + wall, low - wall),
            (body_d / 2 - wall, low - wall),
            (body_d / 2 - wall, high - wall),
            (inner_crest, high - wall),
            (-body_d / 2 + wall, inner_low),
        ]
    )
    cavity = s3d.extrude("inside", inner, body_w - 2 * wall, both=True)
    cover = s3d.cut(cover, cavity)
    cover = s3d.at(cover, rx=90, rz=90, x=cx)
    cover = display_opening(
        cover, cx, crest_vertex, body_d, lower_vertex, high, aperture_w, aperture_l, wall
    )
    cover = connector_skirt(cover, -w / 2, body_d, wall, low, skirt_relief, rib_pitch, rib_width)
    cover = mounting_ears(cover, w, low, ear_d, bore, ear_h, left_bore_x)
    return cover


def display_opening(ob, cx, crest, depth, lower, upper, width, length, wall):
    frame = s3d.Frame(
        (cx, (crest - depth / 2) / 2, (upper + lower) / 2),
        normal=(0, -(upper - lower), crest + depth / 2),
        up=(0, 0, 1),
    )
    return s3d.pocket(ob, s3d.rect(width, length), depth=wall * 2, on=frame)


def connector_skirt(ob, x, depth, wall, bottom, relief, pitch, rib):
    tool = s3d.at(
        s3d.box("skirt_clearance", wall * 2, depth - 2 * wall, relief), x=x + wall / 2, z=bottom
    )
    ob = s3d.cut(ob, tool)
    tabs = s3d.at(
        s3d.box("connector_rib", wall * 4, rib, relief),
        on=s3d.grid(1, 2, 0, pitch),
        x=x + wall * 2,
        z=bottom,
    )
    return s3d.join(ob, tabs)


def mounting_ears(ob, width, bottom, diameter, bore, height, left_x):
    right = s3d.at(
        s3d.extrude("right_ear", s3d.slot(diameter * 2, diameter), height),
        x=width / 2 - diameter,
        z=bottom,
        on=s3d.grid(1, 2, 0, 50),
    )
    left = s3d.at(
        s3d.extrude("left_ear", s3d.circle(diameter), height),
        x=left_x,
        z=bottom,
        on=s3d.grid(1, 2, 0, 70),
    )
    ob = s3d.join(ob, right, left)
    ob = s3d.hole(
        ob,
        bore,
        depth=height,
        on=s3d.grid(1, 2, 0, 50).move(x=width / 2 - diameter / 2, z=bottom + height),
    )
    ob = s3d.hole(
        ob, bore, depth=height, on=s3d.grid(1, 2, 0, 70).move(x=left_x, z=bottom + height)
    )
    return ob
