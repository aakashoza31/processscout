import math
import sand3d as s3d


def adjustable_pad_mount():
    supportbarre = supportbarre_body()
    rail_carriage = carriage(supportbarre, "rail_carriage", x=-19.93, y=-3.49, z=85.49, rx=-178.49, ry=-2.62, rz=149.99)
    guide_rod_carriage = sliding_carriage(
        supportbarre, "guide_rod_carriage", x=3.24, y=-8.03, z=77.03, rx=178.49, ry=2.62, rz=-30.01
    )
    upper = collar_pad_mount(guide_rod_carriage, "upper", z=-43.69, rz=150.02)
    lower_collar_carriage = shaft_collar(guide_rod_carriage, "lower_collar_carriage", z=33.08, rz=151.76)
    middle = collar_pad_mount(
        guide_rod_carriage, "middle", z=16.81, rz=142.15, collar_range=(-66.8, 33.2), pad_ry=0, pad_y=-8.3
    )
    angled_pad = pad(lower_collar_carriage, "angled_pad", x=-7.7, y=-5.2, rx=-90, ry=63.61)
    return s3d.assembly(
        "adjustable_pad_mount",
        supportbarre,
        rail_carriage,
        guide_rod_carriage,
        upper,
        lower_collar_carriage,
        middle,
        angled_pad,
    )


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail_carriage = s3d.at(rail_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", rail_carriage, frame, kind="prismatic", range=(-10.5, 10.5))
    return rail_carriage


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide_rod_carriage = s3d.at(guide_rod_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", guide_rod_carriage, frame, kind="prismatic", range=(-11, 11))
    return guide_rod_carriage


def collar_pad_mount(
    parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0, collar_range=(-6.3, 93.7), pad_y=-5.2, pad_ry=18.66
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    collar = s3d.at(split_shaft_collar_body(f"{stem}_collar"), on=frame)
    s3d.joint(f"{stem}_collar_slide", collar, frame, kind="prismatic", range=collar_range)
    s3d.joint(f"{stem}_collar_spin", collar, frame, kind="continuous")
    pad_frame = s3d.local(collar, -7.7, pad_y, 0, -90, pad_ry, 0)
    pad = s3d.at(pad_body(f"{stem}_pad"), on=pad_frame)
    s3d.joint(f"{stem}_pad_spin", pad, pad_frame, kind="continuous")
    return s3d.assembly(stem, collar, pad, collar=collar, pad=pad)


def shaft_collar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    collar = s3d.at(split_shaft_collar_body(name), on=frame)
    s3d.joint(f"{name}_slide", collar, frame, kind="prismatic", range=(-83.1, 16.9))
    s3d.joint(f"{name}_spin", collar, frame, kind="continuous")
    return collar


def pad(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ob = s3d.at(angled_pad_body(name), on=frame)
    s3d.joint(f"{name}_spin", ob, frame, kind="continuous")
    return ob


def supportbarre_body():
    bracket = s3d.transform(
        mounting_bracket("supportbarre_mounting_bracket"), x=-18.39, y=-5.21, z=85.41, rx=-178.49, ry=-2.62, rz=149.99
    )
    support = s3d.transform(
        support_bracket("supportbarre_support_bracket"), x=-4.03, y=-0.31, z=84.65, rx=-178.49, ry=-2.62, rz=149.99
    )
    return s3d.group("supportbarre_body", bracket, support)


def rail_carriage_body(name):
    piece = s3d.transform(mounting_rail(f"{name}_piece"), x=6, y=8.5, z=0.85, rz=180)
    return s3d.group(name, piece)


def guide_rod_carriage_body(name):
    piece = guide_rod(f"{name}_piece")
    return s3d.group(name, piece)


def split_shaft_collar_body(name):
    piece = s3d.transform(split_shaft_collar(f"{name}_piece"), x=0.97)
    return s3d.group(name, piece)


def pad_body(name):
    piece = s3d.transform(mounting_pad(f"{name}_piece"), x=-1.4, y=15, z=6.75, rz=-90)
    return s3d.group(name, piece)


def angled_pad_body(name):
    piece = s3d.transform(angled_pad_arm(f"{name}_piece"), x=-20, y=1.4, z=5.5, rx=180)
    return s3d.group(name, piece)


def split_shaft_collar(
    name,
    length=24.33,
    width=12.4,
    height=10,
    bore_d=8.4,
    bore_x=-0.97,
    screw_d=3.3,
    split=1.5,
    end_pitch=16.34,
    end_x=7.67,
    end_radius=4,
    recess_d=12.21,
    end_recess=10,
    cheek=3,
):
    left = end_x - end_pitch
    round_x = -length / 2 + end_radius
    shoulder = length / 2 - height / 2
    tip_z = height / 2 - (length / 2 - shoulder) * math.tan(math.radians(30))
    profile = s3d.poly(
        [
            (round_x, -height / 2),
            (shoulder, -height / 2),
            (length / 2, -tip_z),
            (length / 2, tip_z),
            (shoulder, height / 2),
            (round_x, height / 2),
            s3d.arc(center=(round_x, height / 2 - end_radius), r=end_radius, start=90, end=180),
            (-length / 2, -height / 2 + end_radius),
            s3d.arc(center=(round_x, -height / 2 + end_radius), r=end_radius, start=180, end=270),
        ]
    )
    body = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    body = trim_plan(body, length, width, height, shoulder, bore_x)
    s3d.hole(body, bore_d, on=s3d.Frame((bore_x, 0, height / 2)))
    slot = s3d.at(
        s3d.extrude("split", s3d.rect(length / 2 - bore_x, split), height, both=True), x=(length / 2 + bore_x) / 2
    )
    s3d.cut(body, slot)
    s3d.hole(body, screw_d, on=s3d.Frame((left, width / 2, 0), (0, 1, 0)))
    s3d.hole(body, screw_d, on=s3d.Frame((end_x, width / 2, 0), (0, 1, 0)))
    counterbores(body, left, recess_d, width / 2, (width - 2) / 2)
    counterbores(body, end_x, end_recess, width / 2, split / 2 + cheek)
    return body


def counterbores(body, x, diameter, outer, inner):
    s3d.hole(body, diameter, depth=outer - inner, on=s3d.Frame((x, outer, 0), (0, 1, 0)))
    s3d.hole(body, diameter, depth=outer - inner, on=s3d.Frame((x, -outer, 0), (0, -1, 0)))


def trim_plan(body, length, width, height, shoulder, bore_x):
    cutter = s3d.extrude(
        "taper",
        s3d.poly(
            [
                (-bore_x, width / 2),
                (shoulder, width / 2 - 1),
                (length / 2, width / 2 - 1),
                (length / 2, width),
                (-bore_x, width),
            ]
        ),
        height,
        both=True,
    )
    other = s3d.transform(s3d.copy(cutter), mirror="y")
    return s3d.cut(body, cutter, other)


def mounting_bracket(name, width=15, depth=5.68, height=30, bore_d=3.2):
    top = depth / 2 - 0.38
    bottom = -depth / 2
    profile = s3d.poly(
        [
            (-width / 2, top),
            (2.2, top),
            (2.2, 0.9),
            (width / 2, depth / 2),
            (width / 2, bottom),
            (-6.5, bottom),
            (-width / 2, -0.3),
        ]
    )
    body = s3d.extrude(name, profile, height, both=True)
    bores = [s3d.local(body, -2.5, -0.19, z, rx=90) for z in (-7.84, 7.84)]
    s3d.hole(body, bore_d, depth=5.3, on=bores)
    return body


def angled_pad_arm(
    name,
    length=50,
    depth=14,
    height=21,
    web_t=4,
    pad_t=3,
    lip=2,
    small_bore=3.2,
    pad_d=10,
    tip_flat=3.82,
    blend_r=20,
    blend_x=7.3,
    relief_x=11.24,
    relief_y=6.82,
):
    side = arm_side(length, height, tip_flat, blend_r, blend_x, web_t)
    web = s3d.at(s3d.extrude(name, side, web_t, both=True), rx=90, y=-depth / 2 + web_t / 2)
    outline = pad_outline(length, depth, pad_d, relief_x, relief_y)
    upper = s3d.at(s3d.extrude("pad", outline, pad_t), z=height / 2 - lip - pad_t)
    lower = s3d.transform(s3d.copy(upper), mirror="z")
    arm = s3d.join(web, upper, lower)
    envelope = s3d.at(s3d.extrude("envelope", side, depth * 2, both=True), rx=90)
    arm = s3d.intersect(arm, envelope)
    s3d.hole(arm, small_bore, on=(length / 2 - pad_d / 2, depth / 10))
    return arm


def arm_side(length, height, tip_flat, blend_r, blend_x, end_r):
    left_r = end_r / 2
    cx = -length / 2 + left_r
    cz = tip_flat / 2
    dx = blend_x - cx
    dz = -height / 2 + 1 - cz
    radius_delta = blend_r - left_r
    theta = math.atan2(dz, dx) + math.acos(-radius_delta / math.hypot(dx, dz))
    a = math.degrees(theta)
    return s3d.poly(
        [
            (cx - left_r, -cz),
            (cx - left_r, cz),
            s3d.arc((cx, cz), left_r, 180, a),
            (blend_x + blend_r * math.cos(theta), -height / 2 + 1 + blend_r * math.sin(theta)),
            s3d.arc((blend_x, -height / 2 + 1), blend_r, a, 90),
            (length / 2 - end_r, height / 2),
            s3d.arc((length / 2 - end_r, height / 2 - end_r), end_r, 90, 0),
            (length / 2, -height / 2 + end_r),
            s3d.arc((length / 2 - end_r, -height / 2 + end_r), end_r, 0, -90),
            (blend_x, -height / 2),
            s3d.arc((blend_x, height / 2 - 1), blend_r, -90, -a),
            (cx + left_r * math.cos(theta), -cz - left_r * math.sin(theta)),
            s3d.arc((cx, -cz), left_r, -a, -180),
        ]
    )


def pad_outline(length, depth, pad_d, relief_x, relief_y):
    r = pad_d / 2
    center_x = length / 2 - r
    center_y = depth / 2 - r
    join_angle = math.degrees(math.atan2(relief_y - center_y, relief_x - center_x))
    slope_angle = 80
    return s3d.poly(
        [
            (-length / 2, -depth / 2),
            (length / 2, -depth / 2),
            (length / 2, center_y),
            s3d.arc((center_x, center_y), r, 0, join_angle),
            s3d.arc((relief_x, relief_y), r, join_angle - 180, -100),
            (-length / 2, -depth / 2),
        ]
    )


def mounting_rail(
    name,
    width=12,
    depth=25,
    length=105,
    back=7,
    corner=5,
    throat=13,
    flare=17,
    bore=5.2,
    counterbore=10.2,
    spacing=6,
    end_margin=6,
):
    shoulder = back - width / 2
    plate = s3d.extrude(name, s3d.rect(length, depth, r=corner), back, both=True)
    plate = s3d.at(plate, ry=90, x=(back - width) / 2)
    tail = s3d.extrude(
        "dovetail",
        s3d.poly([(shoulder, -throat / 2), (width / 2, -flare / 2), (width / 2, flare / 2), (shoulder, throat / 2)]),
        length,
        both=True,
    )
    plate = s3d.join(plate, tail)
    mounting_slots(plate, width, length, back, bore, counterbore, spacing, end_margin)
    return plate


def mounting_slots(plate, width, length, back, bore, counterbore, spacing, end_margin):
    pitch = length - 2 * end_margin - spacing
    face = s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0), up=(0, 1, 0))
    frames = s3d.grid(2, 1, pitch, on=face)
    s3d.pocket(plate, s3d.slot(counterbore + spacing, counterbore), depth=back, on=frames)
    rear = s3d.Frame((-width / 2, 0, 0), normal=(-1, 0, 0), up=(0, 1, 0))
    s3d.pocket(plate, s3d.slot(bore + spacing, bore), depth=width - back, on=s3d.grid(2, 1, pitch, on=rear))
    return plate


def support_bracket(
    name,
    w=35.01,
    d=19.71,
    h=30.01,
    boss_r=7,
    bore_d=8.4,
    slot_w=3,
    corner_r=2,
    bolt_d=4.2,
    small_d=3.2,
    pitch=15.68,
    step=2.5,
    lip_width=5.25,
):
    bx = -w / 2 + boss_r
    by = -d / 2 + boss_r
    lip = w / 2 - lip_width
    upper = by + boss_r + 0.4
    outline = s3d.poly(
        [
            (bx, -d / 2),
            (step, -d / 2),
            (step, -d / 2 + 0.7),
            (lip, -d / 2 + 0.7),
            (lip, 6.35),
            (w / 2, 4.15),
            (w / 2, d / 2),
            (step + corner_r, d / 2),
            s3d.arc(center=(step + corner_r, d / 2 - corner_r), r=corner_r, start=90, end=180),
            (step, upper),
            (bx, upper),
            s3d.arc(center=(bx, by + 0.4), r=boss_r, start=90, end=180),
            (bx - boss_r, by),
            s3d.arc(center=(bx, by), r=boss_r, start=180, end=270),
        ]
    )
    ob = s3d.extrude(name, outline, h, both=True)
    ob = clamp_slot(ob, bx + 0.2, by + 0.2, bore_d, slot_w, 1.25, h)
    ob = cross_bores(ob, bolt_d, small_d, pitch, -2.35, 7.5, d)
    nut_traps(ob, -2.35, -d / 2, pitch, 7.2, 3.5, -1)
    nut_traps(ob, 7.5, d / 2, pitch, 5.7, 4, 1)
    return ob


def clamp_slot(ob, x, y, bore_d, width, end, height):
    s3d.hole(ob, bore_d, on=(x, y))
    tool = s3d.extrude("split", s3d.rect(end - x, width), height * 2, both=True)
    return s3d.cut(ob, s3d.at(tool, x=(x + end) / 2, y=y))


def cross_bores(ob, large, small, pitch, xlarge, xsmall, depth):
    plane = s3d.Frame((xlarge, -depth / 2, 0), normal=(0, -1, 0))
    s3d.hole(ob, large, on=s3d.grid(1, 2, 0, pitch, on=plane))
    plane = s3d.Frame((xsmall, -depth / 2, 0), normal=(0, -1, 0))
    s3d.hole(ob, small, on=s3d.grid(1, 2, 0, pitch, on=plane))
    return ob


def nut_traps(ob, x, y, pitch, flats, depth, side):
    frame = s3d.Frame((x, y, 0), normal=(0, side, 0))
    frames = s3d.grid(1, 2, 0, pitch, on=frame).turn(rz=90)
    return s3d.pocket(ob, s3d.polygon(6, flats * 2 / math.sqrt(3)), depth=depth, on=frames)


def mounting_pad(
    name,
    w=40,
    d=14,
    h=23,
    web_t=4,
    corner=4,
    ear_t=2.75,
    ear_z=8.125,
    ear_r=5,
    ear_x=15,
    ear_y=2,
    blend_x=6.24,
    blend_y=6.82,
    bore=3.2,
    hole_offset=0.6,
    recess=3,
    recess_depth=1,
    pitch_x=4.8,
    pitch_z=5.5,
):
    web = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=corner), web_t, both=True), rx=90, y=-d / 2 + web_t / 2)
    upper = s3d.at(mounting_ear("ear", w, d, web_t, ear_t, ear_r, ear_x, ear_y, blend_x, blend_y), z=ear_z)
    trim = s3d.at(s3d.extrude("outline", s3d.rect(w, h, r=corner), d * 2, both=True), rx=90)
    upper = s3d.intersect(upper, trim)
    web = s3d.join(web, upper, s3d.transform(s3d.copy(upper), mirror="z"))
    s3d.hole(web, bore, on=(ear_x, ear_y - hole_offset))
    rear_recesses(web, recess, recess_depth, pitch_x, pitch_z, d)
    return web


def mounting_ear(name, w, d, web_t, t, r, x, y, bx, by):
    tangent = math.degrees(math.atan2(by - y, bx - x))
    slope = math.degrees(math.atan(0.18)) - 90
    outline = s3d.poly(
        [
            (-w / 2, -d / 2 + web_t / 2),
            (w / 2, -d / 2 + web_t / 2),
            (w / 2, y),
            s3d.arc(center=(x, y), r=r, start=0, end=tangent),
            s3d.arc(center=(bx, by), r=r, start=tangent - 180, end=slope),
            (-w / 2, -d / 2 + web_t),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)


def rear_recesses(ob, diameter, depth, px, pz, d):
    frame = s3d.Frame((0.05, -d / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(ob, diameter, depth=depth, on=s3d.grid(8, 4, px, pz, on=frame))


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 110.0, both=True))
