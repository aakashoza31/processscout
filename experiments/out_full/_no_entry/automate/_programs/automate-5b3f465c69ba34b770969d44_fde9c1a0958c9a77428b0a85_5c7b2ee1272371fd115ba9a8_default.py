import math
import sand3d as s3d


def rotary_access_enclosure():
    part_h = part_h_body()
    annular_cover_carriage = annular_hatch(part_h, "annular_cover_carriage", x=-68.79, y=225.45, z=355.57, ry=-90)
    round_cover = inspection_hatch(annular_cover_carriage, "round_cover", x=26, y=-26, z=0.98, rz=90)
    return s3d.assembly("rotary_access_enclosure", part_h, annular_cover_carriage, round_cover)


def annular_hatch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    annular_cover_carriage = s3d.at(annular_cover_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", annular_cover_carriage, frame, kind="continuous")
    return annular_cover_carriage


def inspection_hatch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    round_cover = s3d.at(round_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", round_cover, frame, kind="continuous")
    return round_cover


def part_h_body():
    pieces = []
    pieces.append(s3d.transform(mounting_hook("mounting_hook_1_piece"), x=269.19, y=161.28, z=47.82, rx=-90, rz=90))
    pieces.append(s3d.transform(support_pin("support_pin_1_piece"), x=-78.49, y=-211.6, z=411.43, rx=90))
    pieces.append(s3d.transform(mounting_hook("mounting_hook_2_piece"), x=-68.96, y=-147.58, z=411.43))
    pieces.append(s3d.transform(block("side_panel_1_piece", 12.7, 431.8, 342.9), x=-233.89, y=73.05, z=177.77))
    pieces.append(s3d.transform(support_pin("support_pin_2_piece"), x=232.18, y=139.32, z=125.24))
    pieces.append(s3d.transform(mounting_hook("mounting_hook_3_piece"), x=278.72, y=151.75, z=175.87, rx=90))
    pieces.append(s3d.transform(mounting_hook("mounting_hook_4_piece"), x=-78.49, y=-275.63, z=401.9, ry=90, rz=180))
    pieces.append(s3d.transform(block("cross_brace", 317.5, 12.7, 76.2), x=-68.79, y=282.6, z=44.42))
    pieces.append(
        s3d.transform(upper_mounting_bracket("upper_mounting_bracket"), x=-68.79, y=219.1, z=355.57, rx=180, rz=180)
    )
    pieces.append(s3d.transform(enclosure_shell("enclosure_shell"), x=-68.79, y=219.1, z=219.04))
    pieces.append(s3d.transform(aperture_panel("aperture_panel"), x=-68.79, y=34.95, z=355.57, rx=180, rz=180))
    pieces.append(s3d.transform(lower_mounting_bracket("lower_mounting_bracket"), x=-68.79, y=219.1, z=88.87))
    pieces.append(s3d.transform(handle_panel("handle_panel"), x=-68.79, y=-135.67, z=177.77))
    pieces.append(s3d.transform(support_pin("support_pin_3_piece"), x=269.19, y=151.75, z=111.84))
    pieces.append(s3d.transform(internal_partition("internal_partition"), x=-68.79, y=178.53, z=177.77, rx=180))
    pieces.append(s3d.transform(support_pin("support_pin_4_piece"), x=232.18, y=139.32, z=125.24))
    pieces.append(s3d.transform(block("side_panel_2_piece", 12.7, 431.8, 342.9), x=96.31, y=73.05, z=177.77))
    pieces.append(s3d.transform(base_panel("base_panel"), x=-68.79, y=66.7, z=6.32, rz=180))
    return s3d.group("part_h_body", *pieces)


def annular_cover_carriage_body(name):
    piece = s3d.transform(rotating_annular_cover(f"{name}_piece"), x=3.6, y=-208.59, z=2.84, ry=90)
    return s3d.group(name, piece)


def round_cover_body(name):
    piece = s3d.transform(rotating_round_cover(f"{name}_piece"), x=-193.35, y=-12.3, z=2.2, ry=90, rz=-90)
    return s3d.group(name, piece)


def rotating_annular_cover(
    name,
    width=390,
    depth=420,
    height=44.8,
    crown=26.8,
    radius=26,
    bore=220,
    flat=200,
    axis_y=-16.4,
    boss_pitch=255.42,
    boss_y=-117.21,
    boss_d=30,
    boss_tip=25.69,
):
    r = width / 2
    top = depth - r + axis_y
    plan = s3d.poly(
        [
            (r, axis_y),
            s3d.arc(through=(r * 0.89, top / 2), to=(flat / 2, top)),
            (-flat / 2, top),
            s3d.arc(through=(-r * 0.89, top / 2), to=(-r, axis_y)),
            s3d.arc(center=(0, axis_y), r=r, start=180, end=360),
        ]
    )
    cover = s3d.at(s3d.extrude(name, plan, crown), z=height / 2 - crown)
    cover = rounded_opening(cover, bore, radius)
    return underside_bosses(cover, boss_pitch, boss_y, boss_d, boss_tip, height, crown)


def rounded_opening(cover, bore, radius):
    cover = s3d.hole(cover, bore)
    return s3d.fillet(cover, radius, edges="top")


def underside_bosses(cover, pitch, y, diameter, tip, height, crown):
    tool = s3d.cone("boss", tip, height - crown, d2=diameter)
    tools = s3d.at(tool, on=s3d.grid(2, 1, pitch), y=y, z=-height / 2)
    return s3d.join(cover, tools)


def rotating_round_cover(
    name, w=358.9, d=388.8, h=48.6, thickness=20.2, rim=26, hinge_span=191.09, hinge_y=168.01, tab_d=8, bore=3
):
    radius = w / 2
    cy = -d / 2 + radius
    flat = hinge_span / 2
    profile = s3d.poly(
        [
            (flat, d / 2),
            (-flat, d / 2),
            s3d.arc(through=(-radius + rim / 2, d / 4), to=(-radius, cy)),
            s3d.arc(center=(0, cy), r=radius, start=180, end=360),
            s3d.arc(through=(radius - rim / 2, d / 4), to=(flat, d / 2)),
        ]
    )
    plate = s3d.extrude(name, profile, rim + 1)
    s3d.fillet(plate, rim, edges="top")
    clip = s3d.at(s3d.box("trim", w * 2, d * 2, thickness), z=rim + 1 - thickness)
    plate = s3d.intersect(plate, clip)
    plate = s3d.at(plate, z=-h / 2 + (h - thickness) / 2 - (rim + 1 - thickness))
    return cover_details(plate, hinge_span, hinge_y, h, thickness, tab_d, bore)


def cover_details(plate, span, y, h, thickness, tab_d, bore):
    bottom = -thickness / 2
    peg_h = (h - thickness) / 2
    peg = s3d.cylinder("hinge", tab_d * 2, peg_h)
    pegs = s3d.at(peg, on=s3d.grid(2, 1, span), y=y, z=bottom - peg_h)
    s3d.join(plate, pegs)
    tab = s3d.at(s3d.cylinder("tab", tab_d, peg_h), y=-y, z=thickness / 2)
    s3d.join(plate, tab)
    s3d.hole(plate, bore, on=(0, -y))
    return plate


def mounting_hook(
    name, w=27.49, d=26.45, t=6.35, rod_r=3.81, leg=12.7, bend_r=9.52, inner_ring=17.78, outer_ring=19.33
):
    cy = -d / 2 + leg
    offset = rod_r - t / 2
    stem = s3d.extrude(name, lens_section(rod_r, offset, offset), leg)
    stem = s3d.at(stem, rx=90, x=-bend_r, y=cy)
    mid = (inner_ring + outer_ring) / 4
    half = (outer_ring - inner_ring) / 4
    bend = s3d.revolve("bend", lens_section(rod_r, half, offset, x=mid), angle=180)
    bend = s3d.at(bend, x=mid - bend_r, y=cy)
    return s3d.join(stem, bend)


def lens_section(r, cx, cy, x=0):
    a = math.degrees(math.asin(cy / r))
    b = math.degrees(math.acos(cx / r))
    return s3d.poly(
        [
            s3d.arc(center=(x - cx, -cy), r=r, start=a, end=b),
            s3d.arc(center=(x + cx, -cy), r=r, start=180 - b, end=180 - a),
            s3d.arc(center=(x + cx, cy), r=r, start=180 + a, end=180 + b),
            s3d.arc(center=(x - cx, cy), r=r, start=360 - b, end=360 - a),
        ]
    )


def support_pin(name):
    return s3d.extrude(name, s3d.circle(6.35), 101.6, both=True)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def upper_mounting_bracket(
    name,
    w=342.9,
    d=139.7,
    t=25.4,
    inset=3.175,
    end_inset=15.875,
    neck=133.35,
    notch=7.4083,
    peg_d=19.05,
    peg_length=12.7,
    peg_y=-19.05,
    peg_pitch=317.5,
    fillet_r=2.54,
):
    flange = s3d.extrude(name, bracket_outline(w, d, neck, notch, t / 2), t / 4)
    upper = s3d.extrude("upper", bracket_outline(w, d, neck, notch, t / 2), t / 4)
    clip = s3d.at(s3d.box("inset", w - 2 * end_inset, d - 2 * inset, t / 4), z=0)
    upper = s3d.intersect(upper, clip)
    upper = s3d.at(upper, z=t / 4)
    flange = s3d.join(flange, upper)
    return add_pegs(flange, peg_d, peg_length, peg_pitch, peg_y, fillet_r)


def bracket_outline(w, d, neck, notch, tip):
    return s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + tip, -d / 2),
            (-neck / 2, notch),
            (neck / 2, notch),
            (w / 2 - tip, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )


def add_pegs(ob, diameter, length, pitch, y, radius):
    peg = s3d.at(s3d.cylinder("peg", diameter, length), z=-length)
    peg = s3d.fillet(peg, radius, edges="bottom")
    pegs = s3d.at(peg, on=s3d.grid(2, 1, pitch).move(y=y))
    return s3d.join(ob, pegs)


def enclosure_shell(
    name,
    w=317.5,
    d=139.7,
    h=260.35,
    t=3.175,
    inset_width=139.7,
    panel_y=7.408,
    bore_d=69.85,
    bolt_d=5.08,
    bolt_pitch=63.5,
):
    outline = s3d.poly(
        [
            (-w / 2, d / 2),
            (-w / 2, -d / 2),
            (-inset_width / 2, panel_y),
            (inset_width / 2, panel_y),
            (w / 2, -d / 2),
            (w / 2, d / 2),
        ]
    )
    wall = s3d.extrude(name, outline, h, both=True)
    wall = s3d.shell(wall, t, open="top bottom")
    return panel_holes(wall, d / 2, t, bore_d, bolt_d, bolt_pitch)


def panel_holes(wall, y, t, bore_d, bolt_d, bolt_pitch):
    face = s3d.Frame((0, y, 0), normal=(0, 1, 0))
    wall = s3d.hole(wall, bore_d, depth=t, on=face)
    return s3d.hole(wall, bolt_d, depth=t, on=s3d.grid(2, 2, bolt_pitch, bolt_pitch, on=face))


def aperture_panel(
    name, w=342.9, h=381, t=25.4, bore_d=260.35, rim=12.7, top_half=66.675, shoulder=114.3, pin_d=19.05, pin_y=-152.4
):
    x = w / 2 - rim
    dx = x - top_half
    dy = h / 2 - shoulder
    diagonal = math.hypot(dx, dy)
    upper_x = top_half + rim * (dx - diagonal) / dy
    upper_y = shoulder + rim * (dy - diagonal) / dx
    flange = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, shoulder),
            (x, shoulder),
            (top_half, h / 2),
            (-top_half, h / 2),
            (-x, shoulder),
            (-w / 2, shoulder),
        ]
    )
    panel = s3d.extrude(name, flange, rim / 2)
    crown = s3d.poly(
        [
            (-x, -h / 2 + rim),
            (x, -h / 2 + rim),
            (x, upper_y),
            (upper_x, h / 2 - rim),
            (-upper_x, h / 2 - rim),
            (-x, upper_y),
        ]
    )
    raised = s3d.at(s3d.extrude("raised", crown, rim / 2), z=rim / 2)
    s3d.join(panel, raised)
    aperture(panel, bore_d, t, rim)
    locating_pins(panel, x, pin_y, pin_d, t / 2)
    return panel


def aperture(panel, diameter, separation, height):
    s3d.pocket(
        panel, s3d.slot(diameter + 2 * separation, diameter), depth=height, on=s3d.Frame((0, 0, height)).turn(rz=90)
    )


def locating_pins(panel, x, y, diameter, length):
    pin = s3d.at(s3d.cylinder("pin", diameter, length), x=x, y=y, z=-length)
    s3d.chamfer(pin, length / 5, edges="bottom")
    other = s3d.transform(s3d.copy(pin), mirror="x")
    s3d.join(panel, pin, other)


def lower_mounting_bracket(name, w=317.5, d=139.7, t=12.7):
    half_w = w / 2
    half_d = d / 2
    inner_x = 70
    shoulder_y = 7.41
    outline = s3d.poly(
        [
            (-half_w, -half_d),
            (-inner_x, shoulder_y),
            (inner_x, shoulder_y),
            (half_w, -half_d),
            (half_w, half_d),
            (-half_w, half_d),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    return plate


def handle_panel(
    name,
    width=342.9,
    thickness=39.77,
    height=342.9,
    panel_t=12.7,
    opening_w=101.6,
    opening_h=38.1,
    wall=6.35,
    inner_radius=19.05,
):
    back = -thickness / 2
    front = back + panel_t
    bottom = height / 2 - opening_w
    aperture_bottom = bottom + wall
    aperture_top = aperture_bottom + opening_h
    roof = aperture_top + panel_t
    panel = s3d.at(s3d.extrude(name, s3d.rect(width, height), panel_t, both=True), rx=90, y=back + panel_t / 2)
    s3d.pocket(
        panel, s3d.rect(opening_w, opening_h), on=s3d.bbox(panel, "+Y").move(y=(aperture_bottom + aperture_top) / 2)
    )
    scoop = scoop_shell(opening_w, front, bottom, roof, wall, inner_radius)
    return s3d.join(panel, scoop)


def scoop_shell(opening_w, front, bottom, roof, wall, radius):
    outer_r = radius + wall / 5
    outer_y = front + wall - wall / 5
    outer_z = bottom + outer_r
    outer = s3d.poly(
        [
            (front, bottom),
            (outer_y, bottom),
            s3d.arc(center=(outer_y, outer_z), r=outer_r, start=270, end=360),
            (outer_y + outer_r, roof),
            (front, roof),
        ]
    )
    frame = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    scoop = s3d.extrude("scoop", outer, opening_w + 2 * wall, both=True, on=frame)
    inner_bottom = bottom + wall
    inner = s3d.poly(
        [
            (front - wall, inner_bottom),
            (front, inner_bottom),
            s3d.arc(center=(front, inner_bottom + radius), r=radius, start=270, end=360),
            (front + radius, roof - wall),
            (front - wall, roof - wall),
        ]
    )
    tool = s3d.extrude("cavity", inner, opening_w, both=True, on=frame)
    return s3d.cut(scoop, tool)


def internal_partition(name, width=317.5, depth=93.84, height=342.9, thickness=12.7, wing_angle=40):
    half = width / 2
    low = -depth / 2
    slope = math.tan(math.radians(wing_angle))
    end_drop = thickness / math.cos(math.radians(wing_angle))
    shoulder = half - (depth - end_drop) / slope
    inner_shoulder = shoulder + (thickness - end_drop) / slope
    profile = s3d.poly(
        [
            (-half, depth / 2 - end_drop),
            (-shoulder, low),
            (shoulder, low),
            (half, depth / 2 - end_drop),
            (half, depth / 2),
            (inner_shoulder, low + thickness),
            (-inner_shoulder, low + thickness),
            (-half, depth / 2),
        ]
    )
    return s3d.extrude(name, profile, height, both=True)


def base_panel(name, width=342.9, length=444.5, thickness=12.7):
    plate = s3d.extrude(name, s3d.rect(width, length), thickness, both=True)
    groove_width = thickness / 4
    groove_depth = thickness / 2
    inner_x = width / 3
    inner_y = -length / 2 + length / 4
    outer_y = -length / 2
    channel = s3d.extrude(
        "channel",
        s3d.poly(
            [
                (-width / 2, outer_y),
                (-inner_x, inner_y),
                (inner_x, inner_y),
                (width / 2, outer_y),
                (width / 2 + groove_width, outer_y),
                (inner_x + groove_width, inner_y + groove_width),
                (-inner_x - groove_width, inner_y + groove_width),
                (-width / 2 - groove_width, outer_y),
            ]
        ),
        groove_depth,
    )
    channel = s3d.at(channel, z=thickness / 2 - groove_depth)
    s3d.cut(plate, channel)
    return plate
