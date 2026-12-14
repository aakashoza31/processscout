import sand3d as s3d


def clothes_rack():
    part_b = part_b_body()
    lower_left_rod = clothes_rod(part_b, "lower_left_rod", x=-257.13, y=-45.17, z=1117.64, ry=90)
    lower_right_rod = clothes_rod(part_b, "lower_right_rod", x=257.22, y=-45.17, z=1117.64, ry=-90)
    upper_left_rod = clothes_rod(part_b, "upper_left_rod", x=-257.13, y=-45.17, z=2108.24, ry=90)
    upper_right_carriage = clothes_rod(part_b, "upper_right_carriage", x=257.22, y=-45.17, z=2108.24, ry=-90)
    sliding_bracket = sliding_hanger(upper_right_carriage, "sliding_bracket", z=-247.65, rx=180, rz=90)
    return s3d.assembly(
        "clothes_rack", part_b, lower_left_rod, lower_right_rod, upper_left_rod, upper_right_carriage, sliding_bracket
    )


def clothes_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(support_rod_body(name), on=frame)
    s3d.joint(f"{name}_slide", role, frame, kind="prismatic", range=(-9.5, 1019.2))
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def sliding_hanger(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(sliding_bracket_body(name), on=frame)
    s3d.joint(f"{name}_slide", role, frame, kind="prismatic", range=(-237.6, 237.6))
    return role


def part_b_body():
    wardrobe_panel_1 = s3d.transform(wardrobe_panel("wardrobe_panel_1"), x=247.7, y=119.93, z=1079.54)
    top_shelf_piece = s3d.transform(top_shelf("top_shelf"), x=0.05, y=119.93, z=2168.56)
    wardrobe_panel_2 = s3d.transform(wardrobe_panel("wardrobe_panel_2"), x=-247.6, y=119.93, z=1079.54)
    return s3d.group("part_b_body", wardrobe_panel_1, top_shelf_piece, wardrobe_panel_2)


def support_rod_body(name):
    piece = s3d.transform(support_rod(f"{name}_piece"), z=-247.65, ry=90)
    return s3d.group(name, piece)


def sliding_bracket_body(name):
    end = s3d.transform(end_bracket(f"{name}_end_bracket"), y=-373.61, rx=-90)
    hook = s3d.transform(hanger_hook(f"{name}_hanger_hook"), y=-45.63, rx=-90)
    return s3d.group(name, end, hook)


def end_bracket(name, w=530.55, t=20, h=619.5, wall=2, stem=344.18, neck=190, shoulder=50):
    z0 = -h / 2
    z1 = z0 + 386.14
    tip = (w / 2, z1 + shoulder)
    bend = (stem / 2 + shoulder / 2, h / 2 - shoulder / 2)
    top = (neck / 2, h / 2)
    outline = s3d.poly(
        [
            (-stem / 2, z0),
            (stem / 2, z0),
            (stem / 2, z1),
            tip,
            bend,
            top,
            s3d.arc(center=(0, h / 2 + neck), r=(neck**2 + (neck / 2) ** 2) ** 0.5, start=243.43, end=296.57),
            (-bend[0], bend[1]),
            (-tip[0], tip[1]),
            (-stem / 2, z1),
        ]
    )
    skin = s3d.extrude(name, outline, wall, both=True)
    skin = s3d.at(skin, rx=90, y=(t - wall) / 2)
    back = s3d.transform(s3d.copy(skin), mirror="y")
    panel = s3d.join(skin, back)
    side = rolled_edge("side", [(stem / 2, 0, z0), (stem / 2, 0, z1)], t, wall)
    upper = rolled_edge("shoulder", [(tip[0], 0, tip[1]), (bend[0], 0, bend[1]), (top[0], 0, top[1])], t, wall)
    return s3d.join(
        panel, side, s3d.transform(s3d.copy(side), mirror="x"), upper, s3d.transform(s3d.copy(upper), mirror="x")
    )


def rolled_edge(name, path, d, wall):
    rail = s3d.wire(name, path, d, fillet=d)
    return s3d.shell(rail, wall, open="start end")


def wardrobe_panel(name, thickness=19.05, width=381, height=2159):
    panel = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    s3d.hole(panel, 6, on=s3d.grid(1, 2, 0, height * 0.30).move(x=-thickness / 2, y=-width / 2 + 22, z=0))
    return panel


def support_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 495.3, both=True), ry=90)


def hanger_hook(name, width=296, depth=16, height=136, slope=17.5, wall_height=22, hook_radius=20, wire_d=3):
    half = width / 2
    rise = half * math.tan(math.radians(slope))
    bottom = -height / 2
    axis_top = bottom + rise + wall_height
    arm = arm_half(name, half, depth, bottom, rise, axis_top, slope)
    other = s3d.transform(s3d.copy(arm), mirror="x")
    body = s3d.join(arm, other)
    roof = axis_top + depth / (2 * math.cos(math.radians(slope)))
    hook = bent_hook(hook_radius, wire_d, height / 2, roof)
    return s3d.join(body, hook)


def arm_half(name, half, depth, bottom, rise, axis_top, slope):
    outline = s3d.poly([(0, bottom + rise), (half, bottom), (half, axis_top - rise), (0, axis_top)])
    core = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    length = half / math.cos(math.radians(slope))
    roof = s3d.at(
        s3d.extrude("round_roof", s3d.circle(depth), length + depth * 2),
        ry=90 + slope,
        x=-depth * math.cos(math.radians(slope)),
        z=axis_top + depth * math.sin(math.radians(slope)),
    )
    clip = s3d.at(s3d.extrude("end_planes", s3d.rect(half, depth * 2), length * 2, both=True), x=half / 2)
    roof = s3d.intersect(roof, clip)
    return s3d.join(core, roof)


def bent_hook(radius, diameter, top, bottom):
    bend = radius / 2
    center = top - radius - diameter / 2
    lower_center = center - math.sqrt((radius + bend) ** 2 - bend**2)
    tangent = math.degrees(math.acos(bend / (radius + bend)))
    stem = s3d.at(s3d.cylinder("stem", diameter, lower_center - bottom + diameter / 2), z=bottom - diameter / 2)
    neck_path = s3d.at(s3d.arc(center=(bend, lower_center), r=bend, start=180, end=180 - tangent), rx=90)
    neck = s3d.wire("neck", neck_path, diameter)
    hook_path = s3d.at(s3d.arc(center=(0, center), r=radius, start=-tangent, end=160), rx=90)
    hook = s3d.wire("hook", hook_path, diameter)
    return s3d.join(stem, neck, hook)


def top_shelf(name):
    return s3d.extrude(name, s3d.rect(1524.0, 381.0), 19.05, both=True)


import math
