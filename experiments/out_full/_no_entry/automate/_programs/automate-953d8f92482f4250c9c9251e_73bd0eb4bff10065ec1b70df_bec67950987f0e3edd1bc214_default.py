import math
import sand3d as s3d


def handheld_tool():
    part_k = part_k_body()
    sliding_grip = foregrip(part_k, "sliding_grip", x=0.02, y=287.27, z=165.06, rx=-90)
    trigger = spinning_trigger(part_k, "trigger", x=-19.98, y=-300.76, z=145.05, ry=90)
    return s3d.assembly("handheld_tool", part_k, sliding_grip, trigger)


def foregrip(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_grip = s3d.at(
        sliding_grip_body(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_slide", sliding_grip, frame, kind="prismatic", axis="normal", range=(-196.5, 172))
    return sliding_grip


def spinning_trigger(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    trigger = s3d.at(trigger_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", trigger, frame, kind="continuous", axis="normal")
    return trigger


def part_k_body():
    inner_tube_piece = s3d.transform(
        tube("inner_tube_piece", bore=35.02, d=42.16, length=500), x=0.02, y=109.24, z=165.06, rx=90
    )
    bearing_clip_1 = s3d.transform(bearing_clip("bearing_clip_1"), x=-13.19, y=319.24, z=193.99)
    outer_tube_piece = s3d.transform(
        tube("outer_tube_piece", bore=35.05, d=42.16, length=600), x=0.02, y=159.24, z=222.91, rx=90
    )
    bearing_clip_2 = s3d.transform(bearing_clip("bearing_clip_2"), x=13.24, y=319.24, z=193.99, rz=180)
    tube_end_cap_piece = s3d.transform(tube_end_cap("tube_end_cap_piece"), x=0.02, y=351.74, z=165.06, rx=-90)
    tool_housing_piece = s3d.transform(tool_housing("tool_housing_piece"), x=0.52, y=-272.49, z=195.05, rz=180)
    return s3d.group(
        "part_k_body",
        inner_tube_piece,
        bearing_clip_1,
        outer_tube_piece,
        bearing_clip_2,
        tube_end_cap_piece,
        tool_housing_piece,
    )


def sliding_grip_body(name):
    right_bearing_block_piece = s3d.transform(
        right_bearing_block(f"{name}_right_bearing_block"), x=12.25, y=-49.85, z=-495.3, rx=90
    )
    grip_shell_1 = s3d.transform(grip_shell(f"{name}_grip_shell_1"), x=-19.75, y=-10.88, z=-100, rx=90)
    guide_strip_1 = s3d.transform(guide_strip(f"{name}_guide_strip_1"), x=23.07, y=-29, z=-275, rx=90)
    grip_shell_2 = s3d.transform(grip_shell(f"{name}_grip_shell_2"), x=19.75, y=-10.88, z=-100, rx=-90, rz=180)
    roller_sleeve_piece = s3d.transform(roller_sleeve(f"{name}_roller_sleeve"), x=0, y=-57.85, z=-494.95, rx=90)
    guide_strip_2 = s3d.transform(guide_strip(f"{name}_guide_strip_2"), x=-23.07, y=-29, z=-275, rx=90)
    left_bearing_block_piece = s3d.transform(
        left_bearing_block(f"{name}_left_bearing_block"), x=-12.25, y=-49.85, z=-495.3, rx=90
    )
    return s3d.group(
        name,
        right_bearing_block_piece,
        grip_shell_1,
        guide_strip_1,
        grip_shell_2,
        roller_sleeve_piece,
        guide_strip_2,
        left_bearing_block_piece,
    )


def trigger_body(name):
    pivot_knob_piece = s3d.transform(
        pivot_knob(f"{name}_pivot_knob"), x=101.13, y=23.81, z=22.5, rx=90, ry=-16.57, rz=-86.17
    )
    trigger_lever_piece = s3d.transform(
        trigger_lever(f"{name}_trigger_lever"), x=39.68, y=33.37, z=20, ry=-90, rz=-86.17
    )
    return s3d.group(name, pivot_knob_piece, trigger_lever_piece)


def tube(name, d=42.16, length=500, bore=35.02):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def right_bearing_block(
    name,
    w=24.5,
    length=109.4,
    h=65,
    bore=38.6,
    axis_z=8,
    rear_land=6,
    front_land=10,
    front_bore=21,
    rear_bore=18.5,
    rear_flat=8.2,
    relief_depth=3.3,
    relief_bottom=5,
    relief_top=18.5,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, -h / 2 + relief_bottom),
            (w / 2 - relief_depth, -h / 2 + relief_bottom),
            (w / 2 - relief_depth, -h / 2 + relief_top),
            (w / 2, -h / 2 + relief_top),
            (w / 2, axis_z),
            s3d.arc(center=(-w / 2, axis_z), r=w, start=0, end=90),
            (-w / 2, -h / 2),
        ]
    )
    block = s3d.at(s3d.extrude(name, outline, length, both=True), rx=90)
    bearing_bore(block, bore, length - rear_land - front_land, -w / 2, length / 2 - front_land, axis_z)
    bearing_bore(block, front_bore, front_land, -w / 2, length / 2, axis_z)
    rear_recess(block, rear_bore, rear_land, rear_flat, -w / 2, -length / 2, axis_z)
    return block


def bearing_bore(block, diameter, depth, x, y, z):
    return s3d.hole(block, diameter, depth=depth, on=s3d.Frame((x, y, z), normal=(0, 1, 0)))


def rear_recess(block, diameter, depth, flat, x, y, z):
    radius = diameter / 2
    angle = math.degrees(math.acos(flat / radius))
    rise = math.sqrt(radius * radius - flat * flat)
    profile = s3d.poly(
        [
            (0, -radius),
            s3d.arc(center=(0, 0), r=radius, start=270, end=360 - angle),
            (flat, rise),
            s3d.arc(center=(0, 0), r=radius, start=angle, end=90),
            (0, -radius),
        ]
    )
    return s3d.pocket(block, profile, depth=depth, on=s3d.Frame((x, y, z), normal=(0, -1, 0)))


def bearing_clip(name, width=26.43, depth=20, height=110.7, bore_d=42.85, outer_d=52.85):
    radius = outer_d / 2
    spacing = (height - outer_d) / 2
    lip = width / 2
    web = outer_d - bore_d
    upper = half_disc(name, radius, depth, lip, spacing)
    lower = s3d.transform(s3d.copy(upper), mirror="z")
    bridge = s3d.extrude(name + "_web", s3d.rect(web, depth), spacing * 2, both=True)
    bridge = s3d.at(bridge, x=lip - web / 2)
    result = s3d.join(upper, lower, bridge)
    bore_frame = s3d.Frame((lip, -depth / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    result = s3d.hole(result, bore_d, on=s3d.grid(1, 2, 0, spacing * 2, on=bore_frame))
    return result


def half_disc(name, radius, depth, lip, spacing):
    outline = s3d.poly([(lip, spacing + radius), s3d.arc(center=(lip, spacing), r=radius, start=90, end=270)])
    return s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)


def grip_shell(
    name,
    width=39.51,
    length=200,
    height=100.76,
    outer_d=73,
    bore_d=43,
    axis_x=19.75,
    lower_z=-10.88,
    axis_pitch=30,
    upper_bore_pitch=58,
    groove_depth=1,
    groove_pitch=14.4,
    groove_count=13,
    passage_w=3.6,
    passage_h=13,
    passage_x=-3.47,
    passage_z=18.12,
):
    r = outer_d / 2
    ri = bore_d / 2
    upper_z = lower_z + axis_pitch
    top_z = lower_z + upper_bore_pitch
    profile = s3d.poly(
        [
            (axis_x, lower_z - ri),
            (axis_x, lower_z - r),
            s3d.arc(center=(axis_x, lower_z), r=r, start=270, end=180),
            (axis_x - r, upper_z),
            s3d.arc(center=(axis_x, upper_z), r=r, start=180, end=127),
            (axis_x - ri, top_z),
            s3d.arc(center=(axis_x, top_z), r=ri, start=180, end=270),
            (axis_x, lower_z + ri),
            s3d.arc(center=(axis_x, lower_z), r=ri, start=90, end=270),
        ]
    )
    shell = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    axial_passage(shell, passage_w, passage_h, passage_x, passage_z, length)
    grip_grooves(shell, axis_x, lower_z, upper_z, r, groove_depth, groove_pitch, groove_count, height)
    return shell


def axial_passage(ob, w, h, x, z, length):
    frame = s3d.Frame((x, length / 2, z), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.pocket(ob, s3d.rect(w, h), depth=length, on=frame)


def grip_grooves(ob, x, z, upper_z, r, depth, pitch, count, height):
    inner = r - depth
    profile = s3d.poly(
        [
            (x, z - inner),
            s3d.arc(center=(x, z), r=inner, start=270, end=180),
            (x - inner, upper_z),
            s3d.arc(center=(x, upper_z), r=inner, start=180, end=120),
            (x, height),
            (x - r - depth, height),
            (x - r - depth, z - r - depth),
            (x, z - r - depth),
        ]
    )
    tool = s3d.at(s3d.extrude("groove", profile, pitch / 2, both=True), rx=90)
    return s3d.cut(ob, s3d.at(tool, on=s3d.grid(1, count, 0, pitch)))


def pivot_knob(name, d=34, h=75, bore_d=12, flange_h=2.5, body_d=30, pitch_r=6.93, mouth_d=15, root_r=1):
    body = s3d.at(s3d.cylinder(name, body_d, h - flange_h), z=-h / 2)
    flange = s3d.at(s3d.cylinder("flange", d, flange_h), z=h / 2 - flange_h)
    body = s3d.join(body, flange)
    body = trefoil_bore(body, bore_d, pitch_r, root_r)
    body = s3d.hole(body, mouth_d, depth=flange_h, on=body.face("top"))
    return body


def trefoil_bore(ob, diameter, radius, fillet_r):
    r = diameter / 2
    x = radius * math.sqrt(3) / 2
    y = radius / 2
    rise = math.sqrt((r + fillet_r) ** 2 - x * x)
    q = y + rise
    a = math.degrees(math.atan2(rise, x))
    outline = s3d.poly(
        [
            s3d.arc(center=(x, y), r=r, start=180 - a, end=a - 120),
            s3d.arc(center=(q * math.sqrt(3) / 2, -q / 2), r=fillet_r, start=a + 60, end=240 - a),
            s3d.arc(center=(0, -radius), r=r, start=60 - a, end=a - 240),
            s3d.arc(center=(-q * math.sqrt(3) / 2, -q / 2), r=fillet_r, start=a - 60, end=120 - a),
            s3d.arc(center=(-x, y), r=r, start=-60 - a, end=a - 360),
            s3d.arc(center=(0, q), r=fillet_r, start=a - 180, end=-a),
        ]
    )
    return s3d.pocket(ob, outline, on=ob.face("top"))


def guide_strip(name):
    return s3d.extrude(name, s3d.rect(3.3, 550.0), 12.89, both=True)


def roller_sleeve(
    name, outer_d=38.09, body_len=93.18, bore_d=14, inner_len=88.3, neck_d=20.02, neck_len=10.07, end_d=18, end_len=5.6
):
    body = s3d.extrude(name, s3d.circle(outer_d), body_len, both=True)
    body = s3d.at(body, rx=90, y=-2.24)
    bore = s3d.extrude("bore", s3d.circle(bore_d), inner_len, both=True)
    bore = s3d.at(bore, rx=90, y=10.27)
    s3d.cut(body, bore)
    neck = s3d.extrude("neck", s3d.circle(neck_d), neck_len, both=True)
    neck = s3d.at(neck, rx=90, y=49.39)
    end = s3d.extrude("end", s3d.circle(end_d), end_len, both=True)
    end = s3d.at(end, rx=90, y=-51.63)
    mid = s3d.extrude("mid", s3d.circle(end_d), end_len, both=True)
    mid = s3d.at(mid, rx=90)
    s3d.join(body, neck, end, mid)
    return body


def tube_end_cap(name, body_d=34.92, bore_d=29.93, flange_d=42.16, body_h=25, flange_h=10, total_h=35):
    z_bottom = -total_h / 2
    z_shoulder = z_bottom + body_h
    z_top = total_h / 2
    r_body = body_d / 2
    r_bore = bore_d / 2
    r_flange = flange_d / 2
    r_top = r_body * 0.95
    profile = [
        (r_bore, z_bottom),
        (r_body, z_bottom),
        (r_body, z_shoulder),
        (r_flange, z_shoulder),
        (r_flange, z_shoulder + flange_h * 0.48),
        (r_top, z_top),
        (0, z_top),
        (0, z_shoulder),
        (r_bore, z_shoulder),
    ]
    return s3d.revolve(name, profile)


def trigger_lever(
    name,
    width=39,
    length=206.35,
    height=71.28,
    thickness=5,
    base_length=150,
    arm_width=10,
    slope=50,
    stop_y=20.67,
    pivot_y=-41.83,
):
    bottom = -height / 2
    top = bottom + thickness
    start = length / 2 - base_length
    plate = s3d.at(s3d.box(name, width, base_length, thickness), y=(start + length / 2) / 2, z=bottom)
    boss = s3d.at(s3d.box("pivot_land", width, arm_width, thickness), y=pivot_y, z=top)
    s3d.join(plate, boss)
    arm = inclined_arm("arm", arm_width, thickness, start, bottom, height / 2, slope)
    stop = cross_stop("stop", width, arm_width, thickness / 2, stop_y, top)
    s3d.join(plate, arm, stop)
    s3d.hole(plate, thickness, on=s3d.Frame((width / 2, pivot_y, top), normal=(1, 0, 0)))
    rail = edge_rail("rail", width, thickness, length / 2 - (stop_y + thickness / 2), stop_y + thickness / 2, top)
    s3d.join(plate, rail, s3d.transform(s3d.copy(rail), mirror="x"))
    return plate


def inclined_arm(name, width, thickness, start, bottom, high, angle):
    a = math.radians(angle)
    dy = thickness * math.sin(a)
    dz = thickness * math.cos(a)
    low_tip = high - dz
    tip_y = start - (low_tip - bottom) / math.tan(a)
    outline = s3d.poly([(start, bottom), (tip_y, low_tip), (tip_y + dy, high), (start + dy, bottom + dz)])
    arm = s3d.extrude(name, outline, width, both=True)
    return s3d.at(arm, rx=90, rz=90)


def cross_stop(name, width, depth, radius, center, base):
    zc = base + depth + radius * 1.584
    outline = s3d.poly(
        [
            (center - depth + radius, base),
            (center - depth + radius, zc - radius * 2),
            s3d.arc(center=(center, zc), r=radius, start=140, end=0),
            (center + radius, base),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, width, both=True), rx=90, rz=90)


def edge_rail(name, width, radius, length, start, base):
    x = width / 2 - radius
    outline = s3d.poly([(x, base), s3d.arc(center=(x, base + radius), r=radius, start=270, end=360), (width / 2, base)])
    return s3d.at(s3d.extrude(name, outline, length), y=start + length, rx=90)


def tool_housing(
    name, w=60, length=350, h=120, wall=5, rear_length=55, nose_length=85, bore_d=42.85, roof=7.13, rail_z=-13.16
):
    body = s3d.extrude(name, housing_section(w, h), length, both=True, on=s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1)))
    envelope = s3d.extrude(
        "nose envelope",
        nose_profile(length, h, nose_length, 0, wall),
        w * 2,
        both=True,
        on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)),
    )
    body = s3d.intersect(body, envelope)
    cavity = s3d.extrude(
        "open cavity",
        cavity_section(w, h, wall, roof),
        length - rear_length - wall,
        on=s3d.Frame((0, -length / 2 + rear_length, 0), normal=(0, 1, 0), up=(0, 0, 1)),
    )
    limit = s3d.extrude(
        "cavity roof",
        nose_profile(length, h, nose_length, roof, wall),
        w * 2,
        both=True,
        on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)),
    )
    body = s3d.cut(body, s3d.intersect(cavity, limit))
    body = guide_rails(body, w, length, wall, rear_length, rail_z, nose_length)
    rear_ports(body, length, h, rear_length, bore_d)
    body = socket_shoulders(body, w, length, h, wall, rear_length)
    mounting_bores(body, w, length, h, wall)
    return s3d.transform(body, x=0.5, y=-11.73)


def housing_section(w, h):
    r = w / 3
    b = w / 6
    return s3d.poly(
        [
            (-w / 2, -h / 2 + b),
            (-w / 2, h / 2 - r),
            s3d.arc(center=(-w / 2 + r, h / 2 - r), r=r, start=180, end=90),
            (w / 2 - r, h / 2),
            s3d.arc(center=(w / 2 - r, h / 2 - r), r=r, start=90, end=0),
            (w / 2, -h / 2 + b),
            s3d.arc(center=(w / 2 - b, -h / 2 + b), r=b, start=0, end=-90),
            (-w / 2 + b, -h / 2),
            s3d.arc(center=(-w / 2 + b, -h / 2 + b), r=b, start=270, end=180),
        ]
    )


def cavity_section(w, h, t, roof):
    r = w / 2 - t
    spring = h / 2 - roof - r
    return s3d.poly(
        [
            (-w / 2 + 2 * t, -h),
            (-w / 2 + 2 * t, -h / 2 + t),
            s3d.arc(center=(-w / 2 + 2 * t, -h / 2 + 2 * t), r=t, start=270, end=180),
            (-r, spring),
            s3d.arc(center=(0, spring), r=r, start=180, end=0),
            (r, -h / 2 + 2 * t),
            s3d.arc(center=(w / 2 - 2 * t, -h / 2 + 2 * t), r=t, start=0, end=-90),
            (w / 2 - 2 * t, -h),
        ]
    )


def nose_profile(length, h, nose, t, rear_drop):
    end = length / 2
    return s3d.poly(
        [
            (-end, -h / 2 + rear_drop),
            (-end + length / 7, -h / 2),
            (end, -h / 2),
            (end, h / 2 - h / 3 - t),
            s3d.spline(
                [(end, h / 2 - h / 3 - t), (end - nose / 2, h / 2 - h / 12 - t), (end - nose, h / 2 - t)],
                tangents=((-1, 1), (-1, 0)),
            ),
            (-end + length / 7, h / 2 - t),
            (-end, h / 2 - t - rear_drop),
        ]
    )


def rear_ports(body, length, h, depth, d):
    frame = s3d.Frame((0, -length / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(body, d, depth=depth, on=s3d.grid(1, 2, 0, h / 2, on=frame))


def guide_rails(body, w, length, t, rear, z, nose):
    profile = s3d.poly([(w / 2 - t, z - t * 2), (w / 2 - 2 * t, z - t), (w / 2 - 2 * t, z), (w / 2 - t, z)])
    rail = s3d.extrude(
        "guide rail",
        profile,
        length - rear - nose / 2,
        on=s3d.Frame((0, -length / 2 + rear, 0), normal=(0, 1, 0), up=(0, 0, 1)),
    )
    return s3d.join(body, rail, s3d.transform(s3d.copy(rail), mirror="x"))


def socket_shoulders(body, w, length, h, t, rear):
    y = -length / 2 + rear
    block = s3d.extrude(
        "socket shoulders", housing_section(w, h), 2 * t, on=s3d.Frame((0, y, 0), normal=(0, 1, 0), up=(0, 0, 1))
    )
    s3d.hole(block, 31, depth=2 * t, on=s3d.Frame((0, y, h / 4), normal=(0, -1, 0)))
    s3d.hole(block, 37.06, depth=2 * t, on=s3d.Frame((0, y, -h / 4), normal=(0, -1, 0)))
    return s3d.join(body, block)


def mounting_bores(body, w, length, h, t):
    frame = s3d.Frame((0, -length / 2, -h / 2 + 2 * t), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(body, 2 * t, depth=length - 10 * t, on=s3d.grid(2, 1, w - 4 * t, on=frame))
    cross = s3d.Frame((w / 2, length / 7, -h / 2 + 3 * t), normal=(1, 0, 0), up=(0, 0, 1))
    s3d.hole(body, t, on=cross)


def left_bearing_block(
    name,
    w=24.5,
    length=109.4,
    h=65,
    axis_z=8,
    seat_d=38.6,
    front_d=21,
    back_d=18.5,
    front_depth=10,
    back_depth=6,
    rebate=3.3,
    rebate_floor=5,
    rebate_top=18.5,
    back_flat=8.2,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2),
            s3d.arc(center=(w / 2, axis_z), r=w, start=90, end=180),
            (-w / 2, -h / 2),
        ]
    )
    body = s3d.extrude(name, outline, length, both=True)
    body = s3d.at(body, rx=90)
    bearing_seats(body, w, length, axis_z, seat_d, front_d, back_d, front_depth, back_depth)
    side_rebate(body, w, length, h, rebate, rebate_floor, rebate_top)
    fill = s3d.extrude("end_flat", s3d.rect(w - back_flat, back_depth), back_d, both=True)
    fill = s3d.at(fill, x=-back_flat / 2, y=-(length - back_depth) / 2, z=axis_z)
    return s3d.join(body, fill)


def bearing_seats(body, w, length, axis_z, seat_d, front_d, back_d, front_depth, back_depth):
    s3d.hole(
        body,
        seat_d,
        depth=length - front_depth - back_depth,
        on=s3d.Frame((w / 2, length / 2 - front_depth, axis_z), (0, 1, 0)),
    )
    s3d.hole(body, front_d, depth=front_depth, on=s3d.Frame((w / 2, length / 2, axis_z), (0, 1, 0)))
    s3d.hole(body, back_d, depth=back_depth, on=s3d.Frame((w / 2, -length / 2 + back_depth, axis_z), (0, 1, 0)))


def side_rebate(body, w, length, h, depth, floor, top):
    s3d.pocket(
        body,
        s3d.rect(length, top - floor),
        depth=depth,
        on=s3d.Frame((-w / 2, 0, -h / 2 + (top + floor) / 2), (-1, 0, 0)),
    )
