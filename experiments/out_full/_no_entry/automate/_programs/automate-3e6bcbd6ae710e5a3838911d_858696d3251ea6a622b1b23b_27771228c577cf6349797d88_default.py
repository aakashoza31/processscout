import sand3d as s3d


def stepper_motor_mount_assembly():
    mounting_plate = mounting_plate_body()
    upper_right_screw = plate_fastener(mounting_plate, "upper_right_screw", x=15.5, y=35.3, z=45.02)
    lower_left_screw = plate_fastener(mounting_plate, "lower_left_screw", x=-15.5, y=4.3, z=45.02)
    upper_left_screw = plate_fastener(mounting_plate, "upper_left_screw", x=-15.5, y=35.3, z=45.02)
    stepper_motor = motor(mounting_plate, "stepper_motor", y=19.8, z=48)
    lower_right_screw = plate_fastener(mounting_plate, "lower_right_screw", x=15.5, y=4.3, z=45.02)
    timing_pulley = pulley(stepper_motor, "timing_pulley", z=24)
    return s3d.assembly(
        "stepper_motor_mount_assembly",
        mounting_plate,
        upper_right_screw,
        lower_left_screw,
        upper_left_screw,
        stepper_motor,
        lower_right_screw,
        timing_pulley,
    )


def plate_fastener(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(screw_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def motor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(stepper_motor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def pulley(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(timing_pulley_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def mounting_plate_body():
    piece = nema_17_mounting_plate("mounting_plate_piece")
    piece = s3d.transform(piece, x=0, y=0.05, z=49.5)
    return s3d.group("mounting_plate", piece)


def screw_body(name):
    piece = m3_button_head_screw(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=2.99, rx=0, ry=90, rz=90)
    return s3d.group(name, piece)


def stepper_motor_body(name):
    piece = nema_17_stepper_motor(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-12, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def timing_pulley_body(name):
    piece = gt2_timing_pulley(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-7, rx=0, ry=-90, rz=180)
    return s3d.group(name, piece)


def m3_button_head_screw(
    name,
    shaft_d=3,
    shaft_l=7.7,
    head_d=5.7,
    sphere_d=6.35,
    collar_t=0.25,
    head_front=-4.64,
    shoulder=-2.99,
    sphere_center=-1.84,
    socket_flat=2,
    socket_depth=1.2,
    tip_bevel=0.3,
    socket_mouth=2.41,
):
    shaft = s3d.at(s3d.cylinder(name, shaft_d, shaft_l + tip_bevel), z=shoulder)
    s3d.chamfer(shaft, tip_bevel, edges="top", angle=45)
    head = button_cap(head_d, sphere_d, sphere_center, head_front, shoulder - collar_t)
    collar = s3d.at(s3d.cylinder("collar", head_d, collar_t), z=shoulder - collar_t)
    part = s3d.join(shaft, head, collar)
    hex_socket(part, socket_flat, socket_depth, head_front, socket_mouth)
    return s3d.transform(part, ry=90)


def button_cap(diameter, sphere_diameter, center, front, rear):
    cap = s3d.at(s3d.sphere("button", sphere_diameter), z=center - sphere_diameter / 2)
    limit = s3d.at(s3d.box("cap limits", diameter, diameter, rear - front), z=front)
    return s3d.intersect(cap, limit)


def hex_socket(part, flats, depth, front, mouth):
    face = s3d.Frame((0, 0, front), normal=(0, 0, -1))
    s3d.hole(part, flats, depth=depth, csk=(mouth, 90), on=face)
    s3d.pocket(part, s3d.polygon(6, flats / (3**0.5 / 2)), depth=depth, on=face)


def gt2_timing_pulley(name, length=14, width=12, height=12):
    bore_d = 5
    hub_d = 8.46
    flange_d = 12
    end_len = 1
    hub_len = 7
    rear_len = 6
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), end_len, both=True), ry=90, x=6.5)
    hub = s3d.at(s3d.extrude(name, s3d.circle(hub_d), hub_len, both=True), ry=90, x=2.5)
    rear = s3d.at(s3d.extrude(name, s3d.circle(flange_d), rear_len, both=True), ry=90, x=-4)
    part = s3d.join(flange, hub, rear)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), length, both=True), ry=90)
    part = s3d.cut(part, bore)
    side_hole = s3d.at(s3d.extrude("set_screw", s3d.circle(2.5), 3.83, both=True), rx=90, x=-4, y=-4.08)
    top_hole = s3d.at(s3d.extrude("set_screw", s3d.circle(2.5), 3.83, both=True), x=-4, z=4.08)
    part = s3d.cut(part, side_hole, top_hole)
    return part


def nema_17_mounting_plate(name, w=39.5, h=82, t=3):
    plate = s3d.extrude(name, s3d.rect(w, h, r=4), t, both=True)
    s3d.hole(plate, 25, on=[(0, 19.75)])
    s3d.hole(plate, 5.1, on=s3d.grid(3, 2, 10, 20).move(y=-22.8))
    s3d.hole(plate, 3.1, on=s3d.ring(4, 24, start=45, angle=190))
    return plate


def nema_17_stepper_motor(
    name,
    width=42.42,
    length=72,
    cap_depth=8.75,
    body_depth=30.5,
    cap_d=53,
    body_d=50,
    inset=0.1,
    boss_d=22,
    boss_depth=2,
    shaft_d=5,
    shaft_length=22,
    hole_d=3,
    hole_pitch=31,
    hole_depth=6,
    flat_z=2,
    flat_length=15,
):
    front_y = -length / 2 + shaft_length + boss_depth
    front = rounded_motor_section(name, width, cap_d, cap_depth, front_y + cap_depth / 2)
    body = rounded_motor_section(
        "laminations", width - 2 * inset, body_d, body_depth, front_y + cap_depth + body_depth / 2
    )
    rear = rounded_motor_section("rear_cap", width, cap_d, cap_depth, length / 2 - cap_depth / 2)
    mounting_holes(front, hole_d, hole_pitch, hole_depth, front_y)
    boss = s3d.at(
        s3d.extrude("bearing", s3d.circle(boss_d), boss_depth, both=True),
        rx=90,
        y=front_y - boss_depth / 2,
    )
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True),
        rx=90,
        y=-length / 2 + shaft_length / 2,
    )
    shaft_flat(shaft, shaft_d, flat_z, flat_length, -length / 2)
    return s3d.join(front, body, rear, boss, shaft)


def rounded_motor_section(name, width, diameter, depth, y):
    block = s3d.extrude(name, s3d.rect(width, width), depth, both=True)
    round_limit = s3d.extrude("corner_radius", s3d.circle(diameter), depth, both=True)
    block = s3d.intersect(block, round_limit)
    return s3d.at(block, rx=90, y=y)


def mounting_holes(ob, diameter, pitch, depth, y):
    frame = s3d.Frame((0, y, 0), normal=(0, -1, 0))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 2, pitch, pitch, on=frame))


def shaft_flat(ob, diameter, height, length, y):
    tool = s3d.at(s3d.box("flat", diameter, length, diameter), y=y + length / 2, z=height)
    return s3d.cut(ob, tool)
