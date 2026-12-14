import math
import sand3d as s3d


def four_arm_support_assembly():
    support_chassis = support_chassis_body()
    cover_carriage = carriage(support_chassis, "cover_carriage", x=0.2, y=-56.6, z=20)
    lower_frame_b_body = support_carriage(support_chassis, "lower_frame_b_body", x=22.8, z=23.62)
    return s3d.assembly("four_arm_support_assembly", support_chassis, cover_carriage, lower_frame_b_body)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover_carriage = s3d.at(cover_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cover_carriage, frame, kind="prismatic", range=(-47.5, 0))
    return cover_carriage


def support_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_frame_b_body = s3d.at(lower_frame_b_body_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", lower_frame_b_body, frame, kind="prismatic", range=(-21.6, 9.1))
    return lower_frame_b_body


def support_chassis_body():
    pieces = [
        pivot_bracket("pivot_bracket_1"),
        lower_support_plate("lower_support_plate"),
        carbon_fiber_plate("carbon_fiber_plate"),
        mounting_bracket("mounting_bracket"),
        reinforcement_plate("reinforcement_plate"),
        pivot_bracket("pivot_bracket_2"),
        spacer_block("spacer_block"),
    ]
    placements = [
        (-13.05, 51, 25.75, 0, 0, 0),
        (0.2, 0, 19.5, 0, 0, 0),
        (0.2, 0, 16.5, 0, 0, 0),
        (0.13, 35.92, 26.88, 0, 0, 0),
        (0.2, 0, 16.5, 0, 0, 0),
        (13.45, 51, 25.75, 0, 0, 180),
        (0.2, 0, 8, 0, 90, 0),
    ]
    for piece, p in zip(pieces, placements):
        s3d.transform(piece, *p)
    return s3d.group("support_chassis", *pieces)


def cover_carriage_body(name):
    piece = top_cover(f"{name}_piece")
    s3d.transform(piece, y=56.6, z=33.16)
    return s3d.group(name, piece)


def lower_frame_b_body_body(name):
    piece = sliding_support_plate(f"{name}_piece")
    s3d.transform(piece, x=-22.76, z=0.04)
    return s3d.group(name, piece)


def pivot_bracket(
    name, width=7.5, depth=6, height=13.5, thickness=2, corner=1.5, upright_bore=2.3, foot_bore=2.7, bevel=0.2
):
    x_back = width / 2 - thickness
    foot_x = -width / 2 + depth / 2
    bottom = -height / 2
    top = height / 2
    outline = s3d.poly(
        [
            (-depth / 2, bottom),
            (depth / 2, bottom),
            (depth / 2, top - corner),
            s3d.arc(center=(depth / 2 - corner, top - corner), r=corner, start=0, end=90),
            (-depth / 2 + corner, top),
            s3d.arc(center=(-depth / 2 + corner, top - corner), r=corner, start=90, end=180),
        ]
    )
    plate = s3d.extrude(name, outline, thickness)
    plate = s3d.chamfer(plate, bevel, edges="top")
    plate = s3d.at(plate, rx=90, rz=90, x=x_back)
    foot_profile = s3d.poly(
        [
            (width / 2, -depth / 2),
            (width / 2, depth / 2),
            (foot_x, depth / 2),
            s3d.arc(center=(foot_x, 0), r=depth / 2, start=90, end=270),
        ]
    )
    foot = s3d.at(s3d.extrude("foot", foot_profile, thickness), z=bottom)
    plate = s3d.join(plate, foot)
    return mounting_bores(plate, upright_bore, foot_bore, width / 2, foot_x, top - thickness, bottom + thickness, bevel)


def mounting_bores(part, upright_d, foot_d, front, foot_x, pivot_z, base_top, bevel):
    part = s3d.hole(
        part, upright_d, on=s3d.Frame((front, 0, pivot_z), normal=(1, 0, 0)), csk=(upright_d + 2 * bevel, 90)
    )
    return s3d.hole(part, foot_d, on=s3d.Frame((foot_x, 0, base_top)))


def lower_support_plate(
    name,
    w=121.2,
    d=113.2,
    t=5,
    spine=39.2,
    hub_d=23.2,
    radius=65.82,
    web=2,
    lip=1.6,
    window=28,
    pitch=36,
    screw=2.6,
    pad_d=20,
    arm=9,
):
    hub_x = w / 2 - pad_d / 2
    hy = math.sqrt(radius**2 - hub_x**2)
    outline = support_outline(spine / 2, d / 2, hub_x, hy, arm)
    plate = s3d.at(s3d.extrude(name, outline, web), z=-t / 2)
    hub = s3d.at(s3d.extrude("pad", s3d.circle(pad_d), web), x=hub_x, y=hy, z=-t / 2)
    s3d.join(plate, symmetric_copies(hub))
    rim = s3d.at(s3d.extrude("edge_lip", outline, t - web), z=-t / 2 + web)
    s3d.pocket(rim, s3d.offset(outline, -lip), depth=t - web, on=rim.face("top"))
    tool = s3d.at(s3d.extrude("lip_ends", s3d.circle(pad_d), t), x=hub_x, y=hy, z=-t / 2)
    s3d.cut(rim, symmetric_copies(tool))
    s3d.join(plate, rim)
    add_pad_lips(plate, hub_x, hy, hub_d, lip, web, t)
    add_windows(plate, window, pitch, screw)
    mounting_holes(plate, hub_x, hy, pad_d, screw)
    add_ears(plate, spine, d, web, t, screw)
    return plate


def symmetric_copies(ob):
    other = s3d.transform(s3d.copy(ob), mirror="x")
    return [ob, other, s3d.transform(s3d.copy(ob), mirror="y"), s3d.transform(s3d.copy(other), mirror="y")]


def support_outline(a, b, x, y, arm):
    reach = 2 * arm
    return s3d.poly(
        [
            (a, b),
            (-a, b),
            (-a, y - reach),
            (-x + arm, y + arm / 2),
            (-x - arm / 2, y - arm),
            (-a, arm),
            (-a, -arm),
            (-x - arm / 2, -y + arm),
            (-x + arm, -y - arm / 2),
            (-a, -y + reach),
            (-a, -b),
            (a, -b),
            (a, -y + reach),
            (x - arm, -y - arm / 2),
            (x + arm / 2, -y + arm),
            (a, -arm),
            (a, arm),
            (x + arm / 2, y - arm),
            (x - arm, y + arm / 2),
            (a, y - reach),
        ],
        fillet=2,
    )


def add_pad_lips(ob, x, y, dia, lip, web, t):
    path = s3d.arc(r=dia / 2 - lip / 2, start=180, end=240)
    rib = s3d.at(s3d.extrude("pad_lip", s3d.stroke(path, lip), t - web), x=x, y=y, z=web - t / 2)
    s3d.join(ob, symmetric_copies(rib))
    path2 = s3d.arc(r=dia / 2 - lip / 2, start=0, end=60)
    rib2 = s3d.at(s3d.extrude("pad_lip", s3d.stroke(path2, lip), t - web), x=x, y=y, z=web - t / 2)
    s3d.join(ob, symmetric_copies(rib2))


def add_windows(ob, size, pitch, dia):
    half = size / 2
    inset = 6
    profile = s3d.poly(
        [
            (-half + inset, half),
            (half - inset, half),
            (half - inset, half - inset),
            (half, half - inset),
            (half, -half + inset),
            (half - inset, -half + inset),
            (half - inset, -half),
            (-half + inset, -half),
            (-half + inset, -half + inset),
            (-half, -half + inset),
            (-half, half - inset),
            (-half + inset, half - inset),
        ],
        fillet=1,
    )
    s3d.pocket(ob, profile, on=s3d.grid(1, 3, 0, pitch))
    s3d.hole(ob, dia, on=s3d.grid(2, 2, size - inset, size - inset))
    s3d.hole(ob, dia, on=s3d.grid(2, 2, size - inset, size - inset, on=s3d.Frame((0, pitch, 0))))
    s3d.hole(ob, dia, on=s3d.grid(2, 2, size - inset, size - inset, on=s3d.Frame((0, -pitch, 0))))


def mounting_holes(ob, x, y, diameter, screw):
    frames = s3d.grid(2, 2, 2 * x, 2 * y)
    s3d.hole(ob, 5.2, on=frames)
    for frame in frames:
        s3d.hole(ob, screw, on=s3d.ring(4, diameter / 3, on=frame))


def add_ears(ob, spine, depth, web, t, dia):
    ear_d = 6
    ear = s3d.at(s3d.extrude("ear", s3d.circle(ear_d), web), x=spine / 2 + ear_d / 2, z=-t / 2)
    s3d.join(ob, ear, s3d.transform(s3d.copy(ear), mirror="x"))
    s3d.hole(ob, dia, on=s3d.grid(2, 1, spine + ear_d))
    s3d.hole(ob, dia, on=s3d.grid(2, 2, spine - ear_d, depth - 2 * ear_d))


def carbon_fiber_plate(
    name,
    w=121.2,
    d=113.2,
    t=1,
    spine_w=39,
    hub_d=20,
    hub_radius=65.82,
    arm_w=12,
    window_size=27,
    window_neck=14.5,
    window_pitch=36,
    small_hole=2.1,
):
    plate = s3d.extrude(name, s3d.rect(spine_w, d, r=5), t, both=True)
    hx = (w - hub_d) / 2
    hy = math.sqrt(hub_radius**2 - hx**2)
    angle = math.degrees(math.atan2(hy, hx))
    arm = s3d.extrude("arm", s3d.rect(hub_radius, arm_w), t, both=True)
    arm = s3d.at(arm, x=hx / 2, y=hy / 2, rz=angle)
    hub = s3d.at(s3d.extrude("motor_pad", s3d.circle(hub_d), t, both=True), x=hx, y=hy)
    quarter = s3d.join(arm, hub)
    half = s3d.join(quarter, s3d.transform(s3d.copy(quarter), mirror="x"))
    s3d.join(plate, half, s3d.transform(s3d.copy(half), mirror="y"))
    tabs = s3d.at(s3d.extrude("tab", s3d.slot(9, 6), t, both=True), on=s3d.grid(2, 1, 42))
    s3d.join(plate, tabs)
    s3d.hole(plate, 3, on=s3d.grid(2, 1, 45))
    cut_windows(plate, window_size, window_neck, window_pitch, t)
    s3d.hole(plate, small_hole, on=s3d.grid(2, 3, 20, window_pitch).move(y=10))
    s3d.hole(plate, small_hole, on=s3d.grid(2, 3, 20, window_pitch).move(y=-10))
    s3d.hole(plate, 3, on=s3d.grid(2, 2, 30, 30))
    s3d.hole(plate, 2.5, on=s3d.grid(2, 2, 28, d - 11))
    motor_holes(plate, hx, hy, small_hole)
    return plate


def cut_windows(plate, size, neck, pitch, t):
    a = size / 2
    b = neck / 2
    outline = s3d.poly(
        [(-b, -a), (b, -a), (b, -b), (a, -b), (a, b), (b, b), (b, a), (-b, a), (-b, b), (-a, b), (-a, -b), (-b, -b)]
    )
    s3d.pocket(plate, outline, depth=t * 2, on=s3d.grid(1, 3, 0, pitch).move(z=t / 2))


def motor_holes(plate, hx, hy, hole_d):
    centers = s3d.grid(2, 2, hx * 2, hy * 2)
    s3d.hole(plate, 4.5, on=centers)
    for frame in centers:
        s3d.hole(plate, hole_d, on=s3d.ring(4, 6, start=5, on=frame))


def top_cover(name, w=93.92, d=113.2, t=11.0, neck=19.6, end_radius=5.6, bevel=3.0):
    a = w / 2
    h = d / 2
    inner = 7.7
    outer = 27.4
    tip_x = 38.5
    tip_y = 40.6
    end_y = 30.5
    profile = s3d.poly(
        [
            (-neck, h),
            (neck, h),
            (neck, outer),
            (tip_x, tip_y),
            (a, end_y),
            (neck, inner),
            (neck, -inner),
            (a, -end_y),
            (tip_x, -tip_y),
            (neck, -outer),
            (neck, -h),
            (-neck, -h),
            (-neck, -outer),
            (-tip_x, -tip_y),
            (-a, -end_y),
            (-neck, -inner),
            (-neck, inner),
            (-a, end_y),
            (-tip_x, tip_y),
            (-neck, outer),
        ],
        fillet=2,
    )
    return upper_bevel(s3d.extrude(name, profile, t, both=True), bevel)


def upper_bevel(cover, width):
    return s3d.chamfer(cover, width, d2=width * 3**0.5, edges="top")


def mounting_bracket(
    name,
    w=27.21,
    t=0.8,
    bore=16.12,
    small=2.22,
    radius=14.25,
    web=2.52,
    height=15.77,
    wall_x=9.62,
    heel=7.56,
    notch_y=8.05,
    notch_r=1.1,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, w, r=1.6), t), z=-height / 2)
    s3d.hole(plate, bore)
    s3d.hole(plate, small, on=s3d.ring(4, radius, start=45))
    s3d.hole(plate, 9.07, on=(0, -16.62))
    rib = upright(web, height, t, wall_x, heel, notch_y, notch_r)
    s3d.join(plate, rib, s3d.transform(s3d.copy(rib), mirror="x"))
    return plate


def upright(web, height, t, wall_x, heel, notch_y, notch_r):
    bottom = -height / 2 + t
    top = height / 2
    outline = s3d.poly(
        [
            (-heel, bottom),
            (2.8, 3.4),
            (5.7, top - 0.1),
            (6.2, top),
            (notch_y - notch_r, top - 1),
            (notch_y - notch_r, top - 2),
            s3d.arc(center=(notch_y, top - 2), r=notch_r, start=180, end=360),
            (notch_y + notch_r, top - 1),
            (10.2, top),
            s3d.spline([(10.2, top), (11, top - 1.6), (10.4, top - 3.4), (8.3, 0.5), (heel, -2)]),
            (heel, bottom),
        ]
    )
    return s3d.extrude("upright", outline, web, on=s3d.Frame((wall_x, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))


def sliding_support_plate(
    name,
    w=122.07,
    d=114,
    t=4.1,
    pad_d=20.6,
    reach=66.28,
    spine_w=40,
    arm_w=12,
    floor=1,
    rim=1,
    window=29,
    pitch=36.5,
    tab=6,
    drill=2.2,
):
    plate = outline(name, spine_w, d, arm_w, pad_d, reach, t)
    inset = outline("recess", spine_w - 2 * rim, d - 2 * rim, arm_w - 2 * rim, pad_d - 2 * rim, reach, t)
    s3d.cut(plate, s3d.at(inset, z=floor))
    ear = s3d.at(s3d.extrude("ear", s3d.slot(9, tab), floor), x=spine_w / 2)
    s3d.join(plate, ear, s3d.transform(s3d.copy(ear), mirror="x"))
    sliding_support_plate_cut_windows(plate, window, pitch, tab, t, drill)
    s3d.hole(plate, drill, on=s3d.grid(2, 1, spine_w + tab))
    pad_holes(plate, reach, 5.2, drill, tab)
    s3d.hole(plate, drill + 1, on=s3d.grid(2, 2, window + 1, window + 1))
    s3d.hole(plate, drill + 0.5, on=s3d.grid(2, 2, window - 1, d - 10))
    return s3d.at(plate, z=-t / 2)


def outline(name, width, length, arm_width, pad_d, reach, height):
    ob = s3d.extrude(name, s3d.rect(width, length, r=5), height)
    arm = s3d.at(s3d.extrude("arm", s3d.rect(reach, arm_width, r=2), height), x=reach / 2)
    s3d.join(ob, s3d.at(arm, on=s3d.ring(2, 0, start=40, angle=180)))
    pad = s3d.at(s3d.cylinder("pad", pad_d, height), x=reach)
    s3d.join(ob, s3d.at(pad, on=s3d.ring(2, 0, start=40, angle=180)))
    s3d.join(ob, s3d.transform(s3d.copy(ob), mirror="x"))
    return ob


def sliding_support_plate_cut_windows(ob, size, pitch, tab, height, drill):
    a = size / 2
    b = a - tab
    profile = s3d.poly(
        [(-b, -a), (b, -a), (b, -b), (a, -b), (a, b), (b, b), (b, a), (-b, a), (-b, b), (-a, b), (-a, -b), (-b, -b)]
    )
    s3d.pocket(ob, profile, on=s3d.grid(1, 3, 0, pitch, on=s3d.Frame((0, 0, height))), depth=height * 2)
    for frame in s3d.grid(1, 3, 0, pitch):
        s3d.hole(ob, drill, on=s3d.grid(2, 2, size - tab, size - tab, on=frame))
    return ob


def pad_holes(ob, reach, bore, drill, pitch):
    for angle in (40, 140):
        for frame in s3d.ring(2, reach, start=angle, angle=180):
            s3d.hole(ob, bore, on=frame)
            s3d.hole(ob, drill, on=s3d.ring(4, pitch, on=frame))
    return ob


def reinforcement_plate(name, w=47.2, d=44, t=1, hole_d=5.2, lug_d=8):
    x = (w - lug_d) / 2
    y = (d - lug_d) / 2
    radius = (x * x + y * y) ** 0.5
    angle = math.degrees(math.atan2(y, x))
    plate = s3d.extrude(name, s3d.rect(2 * x, 2 * y), t, both=True)
    lugs = s3d.at(s3d.cylinder("lug", lug_d, t), on=s3d.ring(4, radius, start=angle), z=-t / 2)
    s3d.join(plate, lugs)
    s3d.hole(plate, hole_d, on=s3d.ring(4, 14.14, start=45))
    return plate


def spacer_block(name):
    return s3d.extrude(name, s3d.rect(16.0, 65.0), 21.0, both=True)
