import math
import sand3d as s3d


def front_steering_assembly():
    chassis = chassis_body()
    left_steering_knuckle = knuckle(
        chassis, "left_steering_knuckle", x=-62.2, y=-5.84, z=83.46, rx=-177.69, ry=0.06, rz=0.66
    )
    rack_carriage = steering_rack_assembly(
        chassis, "rack_carriage", x=2.69, y=31.01, z=56.83, rx=89.94, ry=2.31, rz=-89.34
    )
    pinion_carrier = pinion_drive(chassis, "pinion_carrier", x=2.21, y=26.84, z=83.18, rx=-92.31, ry=-3.19, rz=-179.21)
    right_steering_knuckle = sliding_knuckle(
        chassis, "right_steering_knuckle", x=67.73, y=-2.69, z=42.36, rx=-177.69, ry=0.06, rz=0.66
    )
    wheel_bearing_carrier = wheel_bearing_unit(
        left_steering_knuckle, "wheel_bearing_carrier", x=-36, z=15, rx=-90, ry=88.79, rz=90
    )
    steering_wheel_hub = steering_wheel_unit(wheel_bearing_carrier, "steering_wheel_hub", z=-10, rx=-180, rz=-55.99)
    return s3d.assembly(
        "front_steering_assembly",
        chassis,
        left_steering_knuckle,
        rack_carriage,
        pinion_carrier,
        right_steering_knuckle,
        wheel_bearing_carrier,
        steering_wheel_hub,
    )


def knuckle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_steering_knuckle = s3d.at(left_steering_knuckle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", left_steering_knuckle, frame, kind="continuous")
    return left_steering_knuckle


def steering_rack_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rack_carriage = s3d.at(rack_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", rack_carriage, frame, kind="prismatic", range=(-1.7, 2.4))
    return rack_carriage


def pinion_drive(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pinion_carrier = s3d.at(pinion_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pinion_carrier, frame, kind="continuous")
    return pinion_carrier


def sliding_knuckle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_steering_knuckle = s3d.at(right_steering_knuckle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", right_steering_knuckle, frame, kind="prismatic", range=(-6.5, 6.5))
    return right_steering_knuckle


def wheel_bearing_unit(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_bearing_carrier = s3d.at(wheel_bearing_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", wheel_bearing_carrier, frame, kind="continuous")
    return wheel_bearing_carrier


def steering_wheel_unit(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    steering_wheel_hub = s3d.at(steering_wheel_hub_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", steering_wheel_hub, frame, kind="continuous")
    return steering_wheel_hub


def chassis_body():
    yoke = s3d.transform(steering_yoke("chassis_steering_yoke"), x=2.64, y=8.36, z=82.43, rx=-177.69, ry=0.06, rz=0.66)
    rod = s3d.transform(tie_rod("chassis_tie_rod"), x=2.82, y=-6.71, z=86.33, rx=2.31, ry=0.06, rz=0.66)
    bracket = s3d.transform(
        steering_bracket("chassis_steering_bracket"), x=2.08, y=6.04, z=65.33, rx=2.31, ry=0.06, rz=0.66
    )
    front = s3d.transform(front_chassis("chassis_front_chassis"), x=2.73, y=-2.81, z=50.46, rx=2.31, ry=0.06, rz=0.66)
    return s3d.group("chassis", yoke, rod, bracket, front)


def left_steering_knuckle_body(name):
    piece = s3d.transform(left_steering_arm(f"{name}_piece"), x=-15, y=-25, z=22.5, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def rack_carriage_body(name):
    piece = s3d.transform(steering_rack(f"{name}_piece"), x=-15.98, y=1.2, z=0, rx=0, ry=-90, rz=-90)
    return s3d.group(name, piece)


def pinion_carrier_body(name):
    piece = s3d.transform(pinion_gear(f"{name}_piece"), x=0, y=0, z=3, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def right_steering_knuckle_body(name):
    piece = s3d.transform(right_steering_arm(f"{name}_piece"), x=15, y=-25, z=-17.5, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def wheel_bearing_carrier_body(name):
    piece = s3d.transform(wheel_bearing(f"{name}_piece"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def steering_wheel_hub_body(name):
    piece = s3d.transform(steering_wheel(f"{name}_piece"), x=0, y=0, z=-5, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def left_steering_arm(
    name,
    w=52,
    d=70,
    h=65,
    thickness=10,
    pin_d=10,
    boss_d=20,
    root_x=15,
    tip_x=21,
    root_y=-25,
    tip_y=25,
    web_x=25,
    inset=20,
    plate_z=7.5,
    bend_y=19.36,
    cross_d=5,
    bore_d=3,
):
    r = boss_d / 2
    cx = tip_x - pin_d / 2
    top_angle = math.degrees(math.acos((root_x - cx) / r))
    low_angle = -math.degrees(math.acos((web_x - cx) / r))
    profile = s3d.poly(
        [
            (-inset, -d / 2),
            (root_x, -d / 2),
            s3d.arc(center=(root_x, root_y), r=r, start=270, end=360),
            (web_x, bend_y + r * math.sin(math.radians(low_angle))),
            s3d.arc(center=(cx, bend_y), r=r, start=low_angle, end=0),
            (cx + r, tip_y),
            s3d.arc(center=(cx, tip_y), r=r, start=0, end=top_angle),
            (root_x, -thickness / 4),
            (thickness / 4, root_y + r),
            (-inset, root_y + r),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, thickness, both=True), z=plate_z)
    arm = add_pin(arm, "root", pin_d, h / 2 - (plate_z + thickness / 2), root_x, root_y, plate_z + thickness / 2)
    arm = add_pin(arm, "root_lower", pin_d, inset, root_x, root_y, plate_z - thickness / 2 - inset)
    arm = add_pin(arm, "tip", pin_d, h / 2 + plate_z - thickness / 2, tip_x, tip_y, -h / 2)
    return cross_fitting(arm, inset, root_y, plate_z, cross_d, bore_d, w)


def add_pin(arm, name, diameter, length, x, y, z):
    return s3d.join(arm, s3d.at(s3d.cylinder(name, diameter, length), x=x, y=y, z=z))


def cross_fitting(arm, inset, y, z, diameter, bore_d, width):
    length = width / 2 - inset
    boss = s3d.at(s3d.cylinder("cross", diameter, length - 1), x=-width / 2, y=y, z=z, ry=90)
    bevel = s3d.at(s3d.cone("cross_bevel", diameter, 1, d2=diameter + 2), x=-inset - 1, y=y, z=z, ry=90)
    arm = s3d.join(arm, boss, bevel)
    return s3d.hole(arm, bore_d, on=s3d.Frame((-width / 2, y, z), normal=(-1, 0, 0)), depth=length)


def steering_rack(
    name,
    length=145.02,
    depth=51.95,
    height=26.4,
    eye_width=25,
    eye_wall=5,
    rack_span=80,
    rack_depth=10,
    eye_height=17,
    root_height=10,
    tooth_pitch=5,
    eye_offset=1,
):
    eye_x = (length - eye_width) / 2
    rack_y = depth / 2 - rack_depth / 2
    eye_top = -height / 2 + eye_height
    root_bottom = eye_top - tooth_pitch
    root_top = root_bottom + root_height
    bar = s3d.at(s3d.extrude(name, s3d.rect(rack_span, rack_depth), root_height), y=rack_y, z=root_bottom)
    bar = add_teeth(bar, rack_span, rack_depth, tooth_pitch, rack_y, root_top, height / 2 - root_top)
    eye = s3d.at(
        s3d.extrude("eye", s3d.ellipse(eye_width, depth - 2 * eye_offset), eye_height),
        x=eye_x,
        y=-eye_offset,
        z=-height / 2,
    )
    web = s3d.at(
        s3d.extrude(
            "web",
            s3d.poly(
                [
                    (rack_span / 2, depth / 2),
                    (eye_x, depth / 2 - 2 * eye_offset),
                    (eye_x - eye_width / 2, 0),
                    (rack_span / 2, rack_y - rack_depth / 2),
                ]
            ),
            eye_height,
        ),
        z=-height / 2,
    )
    eye = s3d.join(eye, web)
    eye = s3d.pocket(
        eye,
        s3d.ellipse(eye_width - 2 * eye_wall, depth - 2 * (eye_wall + eye_offset)),
        on=s3d.Frame((eye_x, -eye_offset, eye_top)),
    )
    other = s3d.transform(s3d.copy(eye), mirror="x")
    return s3d.join(bar, eye, other)


def add_teeth(ob, span, depth, pitch, y, z, h):
    tooth = s3d.extrude(
        "tooth", s3d.poly([(-pitch / 2, 0), (-pitch / 8, h), (pitch / 8, h), (pitch / 2, 0)]), depth, both=True
    )
    tooth = s3d.at(tooth, rx=90)
    teeth = s3d.at(tooth, on=s3d.grid(int(span / pitch), 1, pitch), y=y, z=z)
    return s3d.join(ob, teeth)


def pinion_gear(name, d=28.63, width=6, bore=2.1):
    teeth = 14
    module = d / (teeth + 2)
    gear = s3d.gear(name, teeth, module, width, bore=bore, angle=45)
    return s3d.at(gear, z=-width / 2, rz=90)


def steering_yoke(name, width=20, length=37, height=15, shaft_d=19.57):
    body_length = length - 12
    body_center = 3
    round_body = s3d.at(s3d.extrude("round_body", s3d.circle(shaft_d), body_length, both=True), rx=90, y=body_center)
    limit = s3d.at(s3d.extrude("limit", s3d.rect(width, height), body_length, both=True), rx=90, y=body_center)
    body = s3d.intersect(round_body, limit)
    end_pin = s3d.at(s3d.extrude("end_pin", s3d.circle(10), 3, both=True), rx=90, y=17)
    mid_pin = s3d.at(s3d.extrude("mid_pin", s3d.circle(6), 2, both=True), rx=90, y=-10.5)
    small_pin = s3d.at(s3d.extrude("small_pin", s3d.circle(2), 7, both=True), rx=90, y=-15)
    s3d.join(body, end_pin, mid_pin, small_pin)
    return body


def tie_rod(
    name,
    length=144.2,
    width=17.2,
    thickness=6,
    eye_d=14.2,
    bore_d=10.2,
    pin_d=3.1,
    tab_outer=15.5,
    tab_inner=6,
    pin_pitch=22,
    notch_y=-4.52,
    bar_bottom=-3.6,
    step_y=-0.6,
    shoulder=22.5,
):
    eye_x = (length - eye_d) / 2
    eye_y = (width - eye_d) / 2
    low = -width / 2
    outline = s3d.poly(
        [
            (0, low),
            (shoulder, low),
            (shoulder + bar_bottom - low, bar_bottom),
            (eye_x, bar_bottom),
            (eye_x, eye_y),
            (tab_outer, eye_y),
            (tab_outer, step_y),
            (tab_inner, step_y),
            (tab_inner, notch_y),
            (0, notch_y),
        ]
    )
    half = s3d.extrude(name, outline, thickness, both=True)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), thickness, both=True), x=eye_x, y=eye_y)
    half = s3d.join(half, eye)
    rod = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    rod = eye_bores(rod, bore_d, eye_x, eye_y)
    return pin_bores(rod, pin_d, pin_pitch, step_y, step_y - low)


def eye_bores(rod, diameter, spacing, y):
    return s3d.hole(rod, diameter, on=s3d.grid(2, 1, 2 * spacing).move(y=y))


def pin_bores(rod, diameter, pitch, y, depth):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, 0), normal=(0, 1, 0)))
    return s3d.hole(rod, diameter, on=frames, depth=depth)


def steering_wheel(name, diameter=100, thickness=30, rim_bore=60, hub_d=26.1, bore=16.1, web_thickness=10, spokes=5):
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(wheel, bore)
    s3d.hole(wheel, rim_bore, on=wheel.face("top"), depth=thickness - web_thickness)
    sector_openings(wheel, rim_bore / 2, hub_d / 2, thickness, spokes)
    return s3d.at(wheel, rx=90)


def sector_openings(wheel, outer_r, inner_r, depth, count):
    angle = 180 / count
    a = math.radians(angle)
    profile = s3d.poly(
        [
            (inner_r, 0),
            (outer_r, 0),
            s3d.arc(center=(0, 0), r=outer_r, start=0, end=angle),
            (inner_r * math.cos(a), inner_r * math.sin(a)),
            s3d.arc(center=(0, 0), r=inner_r, start=angle, end=0),
        ]
    )
    tool = s3d.extrude("opening", profile, depth, both=True)
    tools = s3d.at(tool, on=s3d.ring(count, 0, start=angle / 2))
    s3d.cut(wheel, tools)


def wheel_bearing(name):
    ob = s3d.extrude(name, s3d.circle(16.0), 5.0, both=True)
    s3d.hole(ob, 8.0)
    return s3d.at(ob)


def steering_bracket(
    name,
    w=50,
    d=25,
    h=49,
    bore=3,
    saddle=19.57,
    neck=30,
    neck_offset=0.56,
    neck_h=15,
    saddle_z=17,
    arc_spacing=0.43,
    upper_pitch=22,
    lower_z=-14.5,
    foot_pitch=25,
    foot_offset=-11.94,
    foot_depth=10,
):
    top = h / 2
    bottom = -top
    shoulder = top - neck_h
    radius = saddle / 2
    angle = math.degrees(math.asin((top - saddle_z) / radius))
    reach = math.sqrt(radius**2 - (top - saddle_z) ** 2)
    left_c = neck_offset + arc_spacing / 2
    right_c = neck_offset - arc_spacing / 2
    outline = s3d.poly(
        [
            (-w / 2, bottom),
            (w / 2, bottom),
            (neck_offset + neck / 2, shoulder),
            (neck_offset + neck / 2, top),
            (right_c + reach, top),
            s3d.arc(center=(right_c, saddle_z), r=radius, start=angle, end=-angle),
            (left_c - reach, shoulder),
            s3d.arc(center=(left_c, saddle_z), r=radius, start=180 + angle, end=180 - angle),
            (neck_offset - neck / 2, top),
            (neck_offset - neck / 2, shoulder),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    cross_bores(body, bore, neck_offset, upper_pitch, top - bore, lower_z)
    foot_bores(body, bore, bottom, foot_offset + foot_pitch / 2, foot_pitch, foot_depth)
    return body


def cross_bores(body, diameter, x, pitch, upper_z, lower_z):
    frame = s3d.Frame((x, 0, upper_z), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, on=frame))
    s3d.hole(body, diameter, on=s3d.Frame((x, 0, lower_z), normal=(0, 1, 0)))


def foot_bores(body, diameter, z, x, pitch, depth):
    frame = s3d.Frame((x, 0, z), normal=(0, 0, -1))
    s3d.hole(body, diameter, depth=depth, on=s3d.grid(2, 1, pitch, on=frame))


def right_steering_arm(
    name,
    w=52,
    d=70,
    h=65,
    t=10,
    shaft_d=10,
    root_x=-15,
    root_y=-25,
    tip_x=-21,
    tip_y=25,
    plate_z=7.5,
    pin_d=5,
    bore_d=3,
    pin_root_d=7,
):
    left = -w / 2
    hub_x = left + t
    neck = left + 1
    pin_x = w / 2 - (pin_d + 1)
    upper_angle = math.degrees(math.acos((root_x - hub_x) / t))
    blend_y = tip_y - t + math.sqrt(t * t - (neck - hub_x) ** 2)
    inset = t / 4
    outline = s3d.poly(
        [
            (pin_x, -d / 2),
            (pin_x, root_y + t),
            (-inset, root_y + t),
            (root_x, -inset),
            (root_x, tip_y + math.sqrt(t * t - (root_x - hub_x) ** 2)),
            s3d.arc(center=(hub_x, tip_y), r=t, start=upper_angle, end=180),
            (left, blend_y),
            s3d.arc(
                center=(hub_x, blend_y),
                r=t,
                start=180,
                end=180 + math.degrees(math.acos((hub_x - neck) / t)),
            ),
            (neck, root_y),
            s3d.arc(center=(root_x, root_y), r=t, start=180, end=270),
        ]
    )
    arm = s3d.at(s3d.extrude(name, outline, t), z=plate_z - t / 2)
    arm = s3d.shell(arm, t / 100, open="bottom")
    main = s3d.at(s3d.cylinder("main_shaft", shaft_d, h - t * 1.5), x=root_x, y=root_y, z=-h / 2 + t * 1.5)
    end = s3d.at(s3d.cylinder("end_shaft", shaft_d, h / 2 + plate_z - t / 2), x=tip_x, y=tip_y, z=-h / 2)
    arm = s3d.join(arm, main, end)
    return right_steering_arm_add_pin(arm, pin_x, root_y, plate_z, pin_d, pin_root_d, bore_d, w / 2 - pin_x)


def right_steering_arm_add_pin(arm, x, y, z, d, root_d, bore, length):
    bevel = (root_d - d) / 2
    pin = s3d.at(s3d.cylinder("pin", d, length), x=x, y=y, z=z, ry=90)
    collar = s3d.at(s3d.cone("pin_bevel", root_d, bevel, d2=d), x=x, y=y, z=z, ry=90)
    arm = s3d.join(arm, pin, collar)
    s3d.hole(arm, bore, on=s3d.Frame((x + length, y, z), (1, 0, 0)), depth=length)
    return arm


def front_chassis(
    name,
    w=149.12,
    d=71.9,
    h=30,
    t=5,
    boss_x=65,
    boss_y=-0.95,
    boss_d=15,
    bore_d=11,
    channel_w=40,
    channel_d=14,
    wall=1.9,
    end_radius=10,
):
    end = w / 2 - 3.11
    center = end - end_radius
    arc_x = center + end_radius * math.cos(math.radians(20))
    arc_y = end_radius * math.sin(math.radians(20))
    outline = s3d.poly(
        [
            (-channel_w, -d / 2),
            (channel_w, -d / 2),
            (end - 3, -d / 4),
            (arc_x, boss_y - arc_y),
            s3d.arc(center=(center, boss_y), r=end_radius, start=-20, end=20),
            (end - 3, d / 4),
            (channel_w, d / 2 - wall),
            (-channel_w, d / 2 - wall),
            (-end + 3, d / 4),
            (-arc_x, boss_y + arc_y),
            s3d.arc(center=(-center, boss_y), r=end_radius, start=160, end=200),
            (-end + 3, -d / 4),
        ]
    )
    base = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    bosses = s3d.at(
        s3d.cone("foot", boss_d + 2 * t, t, d2=boss_d), on=s3d.grid(2, 1, 2 * boss_x).move(y=boss_y, z=-h / 2 + t)
    )
    necks = s3d.at(s3d.cylinder("neck", boss_d, h / 2 - t + 3), on=s3d.grid(2, 1, 2 * boss_x).move(y=boss_y, z=-t))
    s3d.join(base, bosses, necks)
    limit = s3d.at(s3d.extrude("outline_limit", outline, h), z=-h / 2)
    s3d.intersect(base, limit)
    s3d.hole(base, bore_d, on=s3d.grid(2, 1, 2 * boss_x, on=s3d.Frame((0, boss_y, 8))), depth=16)
    base = rear_channel(base, channel_w, channel_d, wall, d, h, t)
    return mounting_holes(base, 25, 30, 3, boss_y - t)


def rear_channel(base, w, depth, wall, d, h, t):
    rear = s3d.at(s3d.extrude("channel", s3d.rect(w, depth), h - t), y=d / 2 - depth / 2, z=-h / 2 + t)
    s3d.pocket(rear, s3d.rect(w + 2 * wall, depth - 2 * wall), depth=h / 2 - t, on=s3d.bbox(rear, "+Z"))
    s3d.hole(rear, 3, on=s3d.Frame((0, d / 2, 0), normal=(0, 1, 0)), depth=depth)
    return s3d.join(base, rear)


def mounting_holes(base, px, py, diam, y):
    return s3d.hole(base, diam, on=s3d.grid(2, 2, px, py).move(y=y))
