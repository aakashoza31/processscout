import sand3d as s3d
import math


def firearm_trigger_mechanism():
    receiver_group = receiver_group_body()
    trigger_linkage = linkage(receiver_group, "trigger_linkage", y=-64.6, z=37, ry=-90)
    sear_carrier = carrier(receiver_group, "sear_carrier", y=-45.6, z=68, ry=-90)
    left_bearing_carrier = spinning_carrier(trigger_linkage, "left_bearing_carrier", x=14.5, z=3, rx=180, rz=-52.36)
    right_bearing_carrier = spinning_carrier_(trigger_linkage, "right_bearing_carrier", x=14.5, z=-3.2, rz=80.33)
    return s3d.assembly(
        "firearm_trigger_mechanism",
        receiver_group,
        trigger_linkage,
        sear_carrier,
        left_bearing_carrier,
        right_bearing_carrier,
    )


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage_body = s3d.at(trigger_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage_body, frame, kind="continuous")
    return linkage_body


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carrier_body = s3d.at(sear_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", carrier_body, frame, kind="continuous")
    return carrier_body


def spinning_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing_body = s3d.at(left_bearing_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", bearing_body, frame, kind="continuous")
    return bearing_body


def spinning_carrier_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing_body = s3d.at(right_bearing_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", bearing_body, frame, kind="continuous")
    return bearing_body


def receiver_group_body():
    trigger_buffer_piece = s3d.transform(trigger_buffer("trigger_buffer_piece"), x=-0.05, y=-53.6, z=48)
    trigger_pin_piece = s3d.transform(rod_x("trigger_pin_piece", d=3, length=22), y=-64.6, z=37)
    sear_pin_piece = s3d.transform(rod_x("sear_pin_piece", d=3, length=22), y=-45.6, z=68)
    sear_spring_piece = s3d.transform(sear_spring("sear_spring_piece"), y=-21.51, z=72.15)
    receiver_piece = s3d.transform(receiver("receiver_piece"), y=0.03, z=36)
    return s3d.group(
        "receiver_group", trigger_buffer_piece, trigger_pin_piece, sear_pin_piece, sear_spring_piece, receiver_piece
    )


def trigger_linkage_body(name):
    trigger_piece = s3d.transform(rod_z(f"{name}_trigger", d=3, length=28), x=-11, y=18, z=-0.1, ry=90)
    set_screw_piece = s3d.transform(rod_z(f"{name}_set_screw", d=3, length=8), x=1, y=13, z=-0.1, ry=90)
    lever_piece = s3d.transform(trigger_lever(f"{name}_trigger_lever"), x=7, y=9.5, z=-0.1, ry=90)
    pin_piece = s3d.transform(rod_x(f"{name}_bearing_pin", d=3, length=10), x=14.5, z=-0.2, ry=90)
    return s3d.group(name, trigger_piece, set_screw_piece, lever_piece, pin_piece)


def sear_carrier_body(name):
    piece = s3d.transform(sear(f"{name}_piece"), x=-4.5, y=-7, ry=90)
    return s3d.group(name, piece)


def left_bearing_carrier_body(name):
    piece = s3d.transform(tube(f"{name}_piece", bore=3, d=7, length=3), z=1.5, ry=90)
    return s3d.group(name, piece)


def right_bearing_carrier_body(name):
    piece = s3d.transform(tube(f"{name}_piece", bore=3, d=7, length=3), z=1.5, ry=90)
    return s3d.group(name, piece)


def rod_z(name, d=3, length=28):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def trigger_buffer(name):
    return s3d.extrude(name, s3d.rect(10.0, 1.0), 12.0, both=True)


def trigger_lever(
    name,
    width=9.8,
    length=25,
    height=20,
    foot_width=5.8,
    thickness=6,
    fork_wall=1.8,
    fork_bottom=-0.1,
    slot_floor=2.9,
    bore=3,
    pin_height=7.5,
    hole_pitch=5,
    end_margin=4,
):
    low = -height / 2
    rear = -(length - thickness) / 2
    foot_top = low + thickness
    foot = s3d.at(s3d.extrude(name, s3d.rect(foot_width, length), thickness), z=low)
    stem = s3d.at(s3d.extrude("stem", s3d.rect(foot_width, thickness), fork_bottom - foot_top), y=rear, z=foot_top)
    head = s3d.at(s3d.extrude("fork", s3d.rect(width, thickness), height / 2 - fork_bottom), y=rear, z=fork_bottom)
    part = s3d.join(foot, stem, head)
    part = fork_opening(part, width - 2 * fork_wall, thickness, rear, slot_floor, height / 2)
    part = drill_pins(part, bore, width, rear, low + thickness / 2, pin_height)
    frames = s3d.grid(
        2, 1, hole_pitch, on=s3d.Frame((0, length / 2 - end_margin - hole_pitch / 2, foot_top)).turn(rz=90)
    )
    s3d.hole(part, bore, on=frames, depth=thickness)
    return part


def fork_opening(part, gap, depth, y, floor, top):
    tool = s3d.at(s3d.extrude("fork opening", s3d.rect(gap, depth), top - floor), y=y, z=floor)
    return s3d.cut(part, tool)


def drill_pins(part, diameter, width, y, lower, upper):
    s3d.hole(part, diameter, on=s3d.Frame((width / 2, y, lower), normal=(1, 0, 0)))
    s3d.hole(part, diameter, on=s3d.Frame((width / 2, y, upper), normal=(1, 0, 0)))
    return part


def rod_x(name, d=3, length=22):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def tube(name, d=7, length=3, bore=3):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, ry=90)


def sear_spring(
    name,
    width=22,
    length=100.19,
    height=12.3,
    thickness=1,
    fork_inner=6,
    stem=6,
    fork_end=-11.5,
    shoulder=-5.5,
    neck=2.5,
    ramp_start=-30.095,
    bend=34.5,
    heel=46.5,
    hole_d=3,
    hole_pitch=17,
    hole_inset=10,
    flat_top=0.85,
):
    end = length / 2
    plan = s3d.poly(
        [
            (-width / 2, -end),
            (-fork_inner, -end),
            (-fork_inner, fork_end),
            (0, shoulder),
            (fork_inner, fork_end),
            (fork_inner, -end),
            (width / 2, -end),
            (width / 2, shoulder),
            (stem / 2, neck),
            (stem / 2, end),
            (-stem / 2, end),
            (-stem / 2, neck),
            (-width / 2, shoulder),
        ]
    )
    blank = s3d.extrude(name, plan, height * 2, both=True)
    top = height / 2
    low = -height / 2
    side = s3d.poly(
        [
            (-end, flat_top),
            (ramp_start, flat_top),
            (fork_end, top),
            (bend, 1.85),
            (heel, low + thickness),
            (end, low + 2 * thickness),
            (end, low + thickness),
            (heel, low),
            (bend, 1.85 - thickness),
            (fork_end, top - thickness),
            (ramp_start, flat_top - thickness),
            (-end, flat_top - thickness),
        ]
    )
    tool = s3d.extrude("bend profile", side, width, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    blank = s3d.intersect(blank, tool)
    return mounting_bores(blank, hole_d, hole_pitch, -end + hole_inset)


def mounting_bores(part, diameter, pitch, y):
    return s3d.hole(part, diameter, on=s3d.grid(2, 1, pitch).move(y=y))


def receiver(
    name,
    width=22.11,
    length=230.43,
    height=72.09,
    wall=5,
    floor_z=10,
    bottom_z=-4,
    rail_top=26,
    rear_end=-42,
    rail_end=80,
    rear_slot=-75,
    support_y=-67.63,
    guard_end=-20,
    guard_t=4,
    slot_w=6.2,
    window_end=-53,
    window_top=22,
    support_d=12,
):
    rear_y = -length / 2
    front_y = length / 2
    top = height / 2
    low = -height / 2
    part = s3d.at(s3d.box(name, width, front_y - rear_end, floor_z - bottom_z), y=(front_y + rear_end) / 2, z=bottom_z)
    side = s3d.at(
        s3d.box("rail wall", wall, rail_end - rear_end, rail_top - floor_z),
        x=(width - wall) / 2,
        y=(rail_end + rear_end) / 2,
        z=floor_z,
    )
    s3d.join(part, side, s3d.transform(s3d.copy(side), mirror="x"))
    rear = side_prism(
        "rear",
        [
            (rear_y, top),
            (rear_end, top),
            (rear_end, bottom_z),
            (rear_slot, bottom_z),
            (rear_slot - wall * 3, -22),
            (rear_y + wall * 3, -14),
            (rear_y + wall, -14),
            (rear_y + wall, -10),
            (rear_y, -6),
        ],
        width,
    )
    s3d.join(part, rear)
    slot = s3d.at(
        s3d.box("rear slot", slot_w, rear_end - rear_slot, top - bottom_z + wall),
        y=(rear_end + rear_slot) / 2,
        z=bottom_z,
    )
    window = s3d.at(
        s3d.box("window", width / 2, window_end - rear_slot, window_top - bottom_z),
        x=width / 4,
        y=(window_end + rear_slot) / 2,
        z=bottom_z,
    )
    mouth_end = rear_end + slot_w
    mouth = s3d.at(
        s3d.box("lower mouth", (width + slot_w) / 2, mouth_end - rear_slot, floor_z - bottom_z),
        x=(width - slot_w) / 4,
        y=(mouth_end + rear_slot) / 2,
        z=bottom_z,
    )
    s3d.cut(part, slot, window, mouth)
    support = s3d.at(s3d.extrude("support", s3d.slot(width, support_d), bottom_z - low), y=support_y, z=low)
    s3d.join(part, support)
    end = s3d.at(s3d.box("front lip", width, wall * 2, wall), y=front_y - wall, z=floor_z)
    s3d.join(part, end)
    guard = side_prism(
        "trigger guard",
        [
            (support_y, low),
            (guard_end, low),
            (wall, bottom_z),
            (wall - guard_t, bottom_z),
            (guard_end - guard_t, low + guard_t),
            (support_y, low + guard_t),
        ],
        wall * 2,
    )
    s3d.join(part, guard)
    drill_details(part, 92.67, -79.83, -35.83, rear_y, rear_end, top, wall)
    return part


def side_prism(name, outline, thickness):
    ob = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    return s3d.at(ob, rx=90, rz=90)


def drill_details(ob, front, rear, forward, rear_y, rear_end, top, wall):
    pin = 3.2
    s3d.hole(ob, 6, on=(0, front))
    s3d.hole(ob, pin, on=s3d.Frame((0, rear, 1), normal=(1, 0, 0)))
    s3d.hole(ob, pin, on=s3d.Frame((0, forward, 1), normal=(1, 0, 0)))
    s3d.hole(ob, pin, on=s3d.Frame((0, rear, 14), normal=(1, 0, 0)))
    s3d.hole(ob, pin, on=s3d.Frame((0, rear_end - pin, top - wall), normal=(1, 0, 0)))
    s3d.hole(ob, wall * 2 + 6, on=s3d.Frame((0, rear_y, -4), normal=(1, 0, 0)))
    s3d.hole(ob, 6.8, on=s3d.Frame((0, -81.45, -15.01), normal=(0, -0.52, -0.86)))
    s3d.hole(ob, 4, on=s3d.Frame((0, -40.83, top)), depth=wall * 2)


def sear(
    name,
    w=14,
    length=42,
    height=17,
    web=5.8,
    web_height=10,
    foot_length=6,
    foot_y=-15,
    fork_y=15,
    radius=6,
    slot_d=6.8,
    slot_y=17.6,
    lug_width=4,
    lug_start=9.2,
    pin_d=3.6,
    pin_y=16,
    pin_z=0.3,
    bore_d=3,
    bore_y=7,
    bore_z=4.5,
    toe_drop=3.2,
):
    low = height / 2 - web_height
    outline = s3d.poly(
        [
            (-web / 2, -length / 2),
            (web / 2, -length / 2),
            (web / 2, fork_y - (w - web) / 2),
            (w / 2, fork_y),
            (w / 2, length / 2),
            (-w / 2, length / 2),
            (-w / 2, fork_y),
            (-web / 2, fork_y - (w - web) / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, web_height), z=low)
    body = round_fork(body, w, length, height, fork_y, radius, low)
    foot = s3d.at(s3d.box("heel", web, foot_length, height - web_height), y=foot_y, z=-height / 2)
    lug_end = slot_y - slot_d / 2
    toe = s3d.at(
        s3d.box("toe", lug_width, lug_end - lug_start, toe_drop), y=(lug_start + lug_end) / 2, z=low - toe_drop
    )
    body = s3d.join(body, foot, toe)
    body = fork_slot(body, slot_d, slot_y, length, height)
    s3d.hole(body, bore_d, on=s3d.Frame((w / 2, bore_y, bore_z), normal=(1, 0, 0)))
    s3d.hole(body, pin_d, on=s3d.Frame((w / 2, pin_y, pin_z), normal=(1, 0, 0)))
    return body


def round_fork(body, w, length, height, fork_y, radius, low):
    side = s3d.poly(
        [
            (-length / 2, low),
            (length / 2, low),
            (length / 2, height / 2 - radius),
            s3d.arc(center=(fork_y, height / 2 - radius), r=radius, start=0, end=90),
            (-length / 2, height / 2),
        ]
    )
    tool = s3d.extrude("side envelope", side, w, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    return s3d.intersect(body, tool)


def fork_slot(body, d, y, length, height):
    profile = s3d.poly(
        [(-d / 2, length), (-d / 2, y), s3d.arc(center=(0, y), r=d / 2, start=180, end=360), (d / 2, length)]
    )
    return s3d.pocket(body, profile, depth=height, on=s3d.Frame((0, 0, height / 2)))
