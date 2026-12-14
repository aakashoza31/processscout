import math
import sand3d as s3d


def raspberry_pi_case():
    part_c = part_c_body()
    rpi3_bottom_2020_body = spinning_body(part_c, "rpi3_bottom_2020_body", x=34.99, y=43.56, z=15.78)
    return s3d.assembly("raspberry_pi_case", part_c, rpi3_bottom_2020_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(rpi3_bottom_2020_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_c_body():
    controller_board = s3d.transform(
        controller_board_part("part_c_body_controller_board"), x=-4.05, y=4.3, z=49.65, rx=40, ry=0, rz=-90
    )
    backing_plate = s3d.transform(
        backing_plate_part("part_c_body_backing_plate"), x=-5.97, y=6.29, z=51.94, rx=40, ry=0, rz=-90
    )
    enclosure_cover = s3d.transform(
        enclosure_cover_part("part_c_body_enclosure_cover"), x=-0.01, y=-0.01, z=44.53, rx=0, ry=0, rz=-90
    )
    return s3d.group("part_c_body", controller_board, backing_plate, enclosure_cover)


def rpi3_bottom_2020_body(name):
    piece = s3d.transform(raspberry_pi_base(f"{name}_piece"), x=-33, y=-42.45, z=-7.9, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def raspberry_pi_base(
    name,
    w=73.8,
    d=96.25,
    h=15.8,
    floor_t=4.5,
    wall=2,
    inner_w=58,
    back_y=46.125,
    front_y=-42.475,
    post_pitch=49,
    post_y=-6.625,
    post_span=58,
    ear_d=7.8,
):
    bottom = -h / 2
    floor_top = bottom + floor_t
    length = back_y - front_y
    middle = (back_y + front_y) / 2
    base = s3d.at(s3d.extrude(name, s3d.rect(inner_w + 2 * wall, length + wall, r=wall), floor_t), y=middle, z=bottom)
    rail = s3d.at(s3d.extrude("side", s3d.rect(wall, length), h), x=-(inner_w + wall) / 2, y=middle, z=bottom)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    end = s3d.at(s3d.extrude("back", s3d.rect(inner_w + 2 * wall, wall), h - wall), y=back_y + wall / 2, z=bottom)
    front = s3d.at(s3d.extrude("front", s3d.rect(inner_w, wall), h), y=front_y + wall / 2, z=bottom)
    s3d.join(base, rail, twin, end, front)
    add_ears(base, pitch=w - ear_d, y=back_y - 3.675, diameter=ear_d, height=h, bottom=bottom)
    add_ears(base, pitch=post_pitch + 1, y=front_y - 1.75, diameter=ear_d, height=h, bottom=bottom)
    pads = s3d.at(s3d.cylinder("pad", 12, 2.25), on=s3d.grid(2, 2, post_pitch, post_span).move(y=post_y), z=floor_top)
    s3d.join(base, pads)
    posts = s3d.at(s3d.cylinder("post", 5.8, 7), on=s3d.grid(2, 2, post_pitch, post_span).move(y=post_y), z=floor_top)
    s3d.join(base, posts)
    s3d.hole(base, 2.3, depth=7, on=s3d.grid(2, 2, post_pitch, post_span).move(y=post_y, z=floor_top + 7))
    s3d.hole(base, 5.5, on=s3d.grid(2, 1, 40).move(y=2.83))
    s3d.hole(base, 5.5, on=s3d.grid(2, 2, 20, 40).move(y=2.83))
    vents(base, length=24, width=6, y=2.83, spacing=30, cross_pitch=14)
    notch(base, x=0, y=front_y, width=44, depth=wall * 2, bottom=h / 2 - 2.5, height=h)
    notch(base, x=0, y=front_y, width=17, depth=wall * 2, bottom=floor_top + 1, height=h)
    notch(base, x=(inner_w + wall) / 2, y=-28, width=wall * 2, depth=12, bottom=h / 2 - 5, height=h)
    notch(base, x=(inner_w + wall) / 2, y=-6.5, width=wall * 2, depth=21, bottom=h / 2 - 5, height=h)
    return base


def notch(base, x, y, width, depth, bottom, height):
    tool = s3d.at(s3d.extrude("connector", s3d.rect(width, depth), height), x=x, y=y, z=bottom)
    s3d.cut(base, tool)


def add_ears(base, pitch, y, diameter, height, bottom):
    ears = s3d.at(s3d.cylinder("ear", diameter, height), on=s3d.grid(2, 1, pitch).move(y=y), z=bottom)
    s3d.join(base, ears)
    s3d.hole(base, 2.8, depth=10, on=s3d.grid(2, 1, pitch).move(y=y, z=bottom + height))


def vents(base, length, width, y, spacing, cross_pitch):
    s3d.pocket(base, s3d.ellipse(length, width), on=s3d.grid(1, 2, 0, 2 * spacing).move(y=y))
    s3d.pocket(base, s3d.ellipse(width, length), on=s3d.grid(2, 1, cross_pitch).move(y=y))


def controller_board_part(name, w=86, d=50, t=1.67, hole_d=3.2, inset=3):
    board = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(board, hole_d, on=s3d.grid(2, 2, w - 2 * inset, d - 2 * inset))
    return board


def backing_plate_part(name):
    return s3d.extrude(name, s3d.rect(69.2, 50.0), 4.3, both=True)


def enclosure_cover_part(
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
        [(-body_d / 2, low), (body_d / 2, low), (body_d / 2, high), (crest_vertex, high), (-body_d / 2, lower_vertex)]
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
    cover = display_opening(cover, cx, crest_vertex, body_d, lower_vertex, high, aperture_w, aperture_l, wall)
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
    tool = s3d.at(s3d.box("skirt_clearance", wall * 2, depth - 2 * wall, relief), x=x + wall / 2, z=bottom)
    ob = s3d.cut(ob, tool)
    tabs = s3d.at(
        s3d.box("connector_rib", wall * 4, rib, relief), on=s3d.grid(1, 2, 0, pitch), x=x + wall * 2, z=bottom
    )
    return s3d.join(ob, tabs)


def mounting_ears(ob, width, bottom, diameter, bore, height, left_x):
    right = s3d.at(
        s3d.extrude("right_ear", s3d.slot(diameter * 2, diameter), height),
        x=width / 2 - diameter,
        z=bottom,
        on=s3d.grid(1, 2, 0, 50),
    )
    left = s3d.at(s3d.extrude("left_ear", s3d.circle(diameter), height), x=left_x, z=bottom, on=s3d.grid(1, 2, 0, 70))
    ob = s3d.join(ob, right, left)
    ob = s3d.hole(ob, bore, depth=height, on=s3d.grid(1, 2, 0, 50).move(x=width / 2 - diameter / 2, z=bottom + height))
    ob = s3d.hole(ob, bore, depth=height, on=s3d.grid(1, 2, 0, 70).move(x=left_x, z=bottom + height))
    return ob
