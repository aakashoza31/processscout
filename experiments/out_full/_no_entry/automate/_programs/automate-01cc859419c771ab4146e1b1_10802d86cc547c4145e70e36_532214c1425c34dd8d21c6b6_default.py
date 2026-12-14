import math
import sand3d as s3d


def floral_nameplate():
    part_k = part_k_body()
    part_i = pin(part_k, "part_i_body", x=31.23, y=-9.87)
    return s3d.assembly("floral_nameplate", part_k, part_i)


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_i_body_fn(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 10.6))
    return body


def part_k_body():
    straight = s3d.transform(block("part_k_body_straight", 2.54, 12.7, 5.08), x=-23.66, y=-9.48, z=11.19)
    branching = s3d.transform(branching_nameplate_letter("part_k_body_branching"), x=12.04, y=-16.37, z=11.19)
    angular = s3d.transform(angular_nameplate_letter("part_k_body_angular"), x=-15.49, y=-4.4, z=11.19)
    small = s3d.transform(small_flanged_bushing("part_k_body_small"), x=-4.12, y=-9.54, z=11.19)
    forked = s3d.transform(forked_nameplate_letter("part_k_body_forked"), x=-36.12, y=-2.33, z=11.19)
    bar = s3d.transform(block("part_k_body_bar", 2.54, 26.99, 5.08), x=21.45, y=-2.33, z=11.19)
    plate = s3d.transform(letter_mounting_plate("part_k_body_plate"), x=-0.25, y=-1.54, z=10.36)
    spacer = s3d.transform(rod("part_k_body_spacer", 7.02, 3.18), x=-4.67, y=-9.29, z=10.24)
    large = s3d.transform(large_flanged_bushing("part_k_body_large"), x=31.81, y=-9.93, z=11.19)
    flower = s3d.transform(flower_ornament("part_k_body_flower"), x=0.03, y=0.01, z=7.06)
    return s3d.group("part_k_body", straight, branching, angular, small, forked, bar, plate, spacer, large, flower)


def part_i_body_fn(name):
    piece = s3d.transform(rod(name + "_piece", 6.59, 3.18), z=1.59)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def branching_nameplate_letter(
    name,
    w=14.91,
    h=23.25,
    t=5.08,
    branch_inner=3.33,
    notch_x=0.34,
    notch_y=3.66,
    tip_drop=0.40,
    shoulder_x=2.18,
    shoulder_y=0.52,
    stem_y=-7.68,
):
    outline = s3d.poly(
        [
            (-w / 2, h / 2),
            (-branch_inner, h / 2),
            (notch_x, notch_y),
            (branch_inner, h / 2 - tip_drop),
            (w / 2, h / 2 - tip_drop),
            (shoulder_x, shoulder_y),
            s3d.spline(
                [
                    (shoulder_x, shoulder_y),
                    (0.80, -3.44),
                    (-2.29, -8.77),
                    (-5.91, -h / 2),
                    (-6.82, -11.51),
                    (-7.22, -10.61),
                    (-7.22, -9.57),
                    (-6.88, stem_y),
                ]
            ),
            (-5.22, stem_y),
            s3d.spline([(-5.22, stem_y), (-2.92, -5.50), (-1.43, -2.75), (-1.09, -1.15), (-1.38, 0)]),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)


def angular_nameplate_letter(
    name,
    width=8.584,
    length=22.85,
    thickness=5.08,
    stem=2.54,
    upper_stem=2.62,
    shoulder_y=5.07,
    upper_root_y=2.90,
    upper_inner_x=0.48,
    upper_tip_x=3.65,
    junction_x=-0.75,
    junction_y=-1.34,
    lower_root_y=-5.15,
    lower_tip_x=1.66,
):
    left = -width / 2
    bottom = -length / 2
    outline = s3d.poly(
        [
            (left, bottom),
            (left, length / 2),
            (left + upper_stem, length / 2),
            (left + upper_stem, upper_root_y),
            (upper_inner_x, shoulder_y),
            (upper_tip_x, shoulder_y),
            (junction_x, junction_y),
            (width / 2, bottom),
            (lower_tip_x, bottom),
            (left + stem, lower_root_y),
            (left + stem, bottom),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)


def small_flanged_bushing(
    name, width=13.19, height=12.58, outer_d=12.1, bore_d=7.02, thickness=5.08, arc_sweep=320, inner_angle=5
):
    radius = outer_d / 2
    cx = radius - width / 2
    cy = height / 2 - radius
    angle = math.radians(arc_sweep)
    end_x = cx + radius * math.cos(angle)
    end_y = cy + radius * math.sin(angle)
    bottom = -height / 2
    inner_x = end_x + (end_y - bottom) * math.tan(math.radians(inner_angle))
    outline = s3d.poly(
        [
            (cx + radius, cy),
            s3d.arc(center=(cx, cy), r=radius, start=0, end=arc_sweep),
            (inner_x, bottom),
            (width / 2, bottom),
        ]
    )
    body = s3d.extrude(name, outline, thickness, both=True)
    return bushing_bore(body, bore_d, cx, cy)


def bushing_bore(body, diameter, cx, cy):
    return s3d.hole(body, diameter, on=s3d.Frame((cx, cy, 0)))


def forked_nameplate_letter(
    name,
    width=17.04,
    height=26.99,
    thickness=5.08,
    rail=2.54,
    left_shoulder=5.75,
    right_shoulder=4.55,
    notch_x=0.65,
    notch_y=-0.05,
    web_y=-3.33,
    web_left=-0.72,
    web_right=2.52,
    inner_top=8.42,
):
    half = width / 2
    top = height / 2
    inner = half - rail
    outline = s3d.poly(
        [
            (-half, -top),
            (-half, top),
            (-left_shoulder, top),
            (notch_x, notch_y),
            (right_shoulder, top),
            (half, top),
            (half, -top),
            (inner, -top),
            (inner, inner_top),
            (web_right, web_y),
            (web_left, web_y),
            (-inner, inner_top),
            (-inner, -top),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)


def letter_mounting_plate(name, width=91.95, depth=31.75, thickness=3.43, sheet=3.17, tab_d=3.67, main_width=88.9):
    left = -width / 2
    tab_x = (width - tab_d) / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(main_width, depth), sheet, both=True),
        x=left + main_width / 2,
        z=(sheet - thickness) / 2,
    )
    tab = s3d.at(s3d.extrude("mounting ear", s3d.circle(tab_d), thickness, both=True), x=tab_x)
    s3d.join(plate, tab)
    s3d.hole(plate, 2.54, on=(tab_x, 0))
    stencil(plate, thickness)
    return plate


def stencil(plate, thickness):
    letter_outlines = [
        [
            (-44.38, -14.3),
            (-41.85, -14.3),
            (-41.85, 7.6),
            (-36.3, -6.0),
            (-33.25, -6.0),
            (-29.89, 7.6),
            (-29.89, -14.3),
            (-27.35, -14.3),
            (-27.35, 12.7),
            (-31.4, 12.7),
            (-35.8, -1.1),
            (-41.85, 12.7),
            (-44.38, 12.7),
        ],
        [(-24.68, -14.3), (-22.14, -14.3), (-22.14, -1.68), (-24.68, -1.68)],
        [
            (-19.68, -14.3),
            (-17.14, -14.3),
            (-17.14, -7.4),
            (-13.65, -14.3),
            (-10.9, -14.3),
            (-15.35, -0.75),
            (-11.0, 5.55),
            (-13.8, 5.55),
            (-17.14, 1.7),
            (-17.14, 11.1),
            (-19.68, 11.1),
        ],
        [(4.4, -3.21), (8.5, -3.21), (12.0, -11.1), (15.5, -3.21), (19.5, -3.21), (13.4, -15.88), (10.8, -15.88)],
        [(20.5, -14.3), (23.04, -14.3), (23.04, 12.7), (20.5, 12.7)],
    ]
    for outline in letter_outlines:
        tool = s3d.extrude("stencil", s3d.poly(outline), thickness * 2, both=True)
        s3d.cut(plate, tool)
    s3d.hole(plate, 2.54, on=(-23.52, 1.27))
    s3d.hole(plate, 12.1, on=(-4.41, -7.76))
    s3d.hole(plate, 11.67, on=(31.48, -8.34))


def rod(name, d, length):
    return s3d.extrude(name, s3d.circle(d), length, both=True)


def large_flanged_bushing(
    name,
    bore_d=6.59,
    flange_d=11.67,
    length=5.08,
    width=12.82,
    height=11.79,
    cx=-0.58,
    cy=0.06,
    lug_width=2.27,
    slope=0.18,
):
    radius = flange_d / 2
    bottom = -height / 2
    right = width / 2
    upper_y = cy + radius * slope / math.sqrt(1 + slope * slope)
    upper_x = cx + radius / math.sqrt(1 + slope * slope)
    inner_bottom = right - lug_width
    upper_inner = inner_bottom - slope * (upper_y - bottom)
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), length, both=True), x=cx, y=cy)
    flange = bore(flange, bore_d, cx, cy)
    lug = s3d.extrude(
        "lug",
        s3d.poly([(inner_bottom, bottom), (right, bottom), (upper_x, upper_y), (upper_inner, upper_y)]),
        length,
        both=True,
    )
    return s3d.join(flange, lug)


def bore(part, diameter, x, y):
    return s3d.hole(part, diameter, on=(x, y))


def flower_ornament(name, w=110.95, d=64.73, t=3.18, ring_w=62.5, ring_d=39, opening_w=50, opening_d=26, leaf_t=1.52):
    rim = s3d.extrude(name, s3d.ellipse(ring_w, ring_d), t, both=True)
    s3d.pocket(rim, s3d.ellipse(opening_w, opening_d), on=rim.face("top"))
    end = flower_end(w, d, leaf_t, t)
    return s3d.join(rim, end, s3d.transform(s3d.copy(end), mirror="x"))


def flower_end(w, d, leaf_t, t):
    root = (24, 10)
    tip = (42, d / 2)
    notch = (38, 11)
    side_tip = (w / 2, 10.4)
    valley = (41, 0)
    outline = s3d.poly(
        [
            root,
            round_run(root, tip, 21.4),
            round_run(tip, notch, 17.64),
            round_run(notch, side_tip, 14.825),
            round_run(side_tip, valley, 24.45),
            (24, 0),
        ]
    )
    leaf = s3d.at(s3d.extrude("petals", outline, leaf_t), z=-t / 2)
    return s3d.join(leaf, s3d.transform(s3d.copy(leaf), mirror="y"))


def round_run(a, b, radius):
    dx, dy = b[0] - a[0], b[1] - a[1]
    chord = math.hypot(dx, dy)
    rise = math.sqrt(radius * radius - chord * chord / 4)
    cx = (a[0] + b[0]) / 2 + dy * rise / chord
    cy = (a[1] + b[1]) / 2 - dx * rise / chord
    start = math.degrees(math.atan2(a[1] - cy, a[0] - cx))
    finish = math.degrees(math.atan2(b[1] - cy, b[0] - cx))
    while finish > start:
        finish -= 360
    return s3d.arc(center=(cx, cy), r=radius, start=start, end=finish)
