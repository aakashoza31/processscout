import math
import sand3d as s3d


def v_slot_linear_actuator():
    rail_and_carriage = rail_and_carriage_body()
    nema_17_body = linear_actuator(rail_and_carriage, "nema_17_body", x=-479.16, y=-14.97, z=58.71, ry=-90)
    return s3d.assembly("v_slot_linear_actuator", rail_and_carriage, nema_17_body)


def rail_and_carriage_body():
    idler_pulley_mount_piece = s3d.transform(
        idler_pulley_mount("idler_pulley_mount_piece"), x=517.35, y=-25.01, z=55.58, rz=90
    )
    v_slot_rail_piece = s3d.transform(v_slot_rail("v_slot_rail_piece"), x=6.85, y=-25.01, z=55.58, ry=90)
    idler_pulley_spacer_piece = s3d.transform(
        idler_pulley_spacer("idler_pulley_spacer_piece"), x=-1.49, y=-25.25, z=72.16
    )
    linear_carriage_piece = s3d.transform(linear_carriage("linear_carriage_piece"), x=16.57, y=-22.25, z=39.03)
    return s3d.group(
        "rail_and_carriage",
        idler_pulley_mount_piece,
        v_slot_rail_piece,
        idler_pulley_spacer_piece,
        linear_carriage_piece,
    )


def linear_actuator(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    nema_17_body = s3d.at(nema_17_body_parts(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", nema_17_body, frame, kind="prismatic", range=(-991.7, 0))
    return nema_17_body


def nema_17_body_parts(name):
    nema_17_stepper_motor_piece = s3d.transform(
        nema_17_stepper_motor(f"{name}_nema_17_stepper_motor"), x=-3, y=15, z=27.46, rx=0, ry=90, rz=-90
    )
    motor_mount_plate_piece = s3d.transform(
        motor_mount_plate(f"{name}_motor_mount_plate"), x=-3.25, y=-1, z=16.35, ry=90
    )
    gt2_drive_pulley_piece = s3d.transform(
        gt2_drive_pulley(f"{name}_gt2_drive_pulley"), x=-3, y=-8, z=27.46, rx=180, rz=-90
    )
    return s3d.group(name, nema_17_stepper_motor_piece, motor_mount_plate_piece, gt2_drive_pulley_piece)


def nema_17_stepper_motor(name, w=42.42, d=42.42, h=72, hole_d=3, shaft_d=5):
    corner = 7
    body_bottom = -h / 2 + 8.75
    body_top = 3.25
    body_h = body_top - body_bottom
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d, chamfer=corner), body_h, both=True), z=(body_top + body_bottom) / 2)
    rear_h = 8.75
    rear = s3d.at(s3d.extrude("rear_cap", s3d.rect(w, d, chamfer=corner), rear_h, both=True), z=-h / 2 + rear_h / 2)
    front_h = 8.75
    front = s3d.at(s3d.extrude("front_cap", s3d.rect(w, d, chamfer=corner), front_h, both=True), z=12 - front_h / 2)
    s3d.hole(front, hole_d, depth=6, on=s3d.grid(2, 2, 31, 31).move(z=front_h / 2))
    hub = s3d.at(s3d.extrude("hub", s3d.circle(22), 2, both=True), z=13)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), 22, both=True), z=25)
    s3d.join(body, rear, front, hub, shaft)
    return body


def motor_mount_plate(
    name,
    width=63.23,
    thickness=8,
    height=41.5,
    plate_t=3,
    corner_r=5,
    shoulder_x=13.54,
    nose_z=2.68,
    motor_x=-10.86,
    motor_d=23.5,
    screw_pitch=31.5,
    screw_d=3.5,
    nose_x=24.35,
    nose_d=5.5,
    pad_left=1.44,
    pad_right=16.35,
    pad_height=6.5,
):
    a = width / 2 - corner_r
    b = height / 2 - corner_r
    outline = s3d.poly(
        [
            (-a, -height / 2),
            (shoulder_x, -height / 2),
            s3d.arc(center=(shoulder_x, -b), r=corner_r, start=270, end=315),
            (a + corner_r / math.sqrt(2), -nose_z - corner_r / math.sqrt(2)),
            s3d.arc(center=(a, -nose_z), r=corner_r, start=315, end=360),
            (width / 2, nose_z),
            s3d.arc(center=(a, nose_z), r=corner_r, start=0, end=45),
            (shoulder_x + corner_r / math.sqrt(2), b + corner_r / math.sqrt(2)),
            s3d.arc(center=(shoulder_x, b), r=corner_r, start=45, end=90),
            (-a, height / 2),
            s3d.arc(center=(-a, b), r=corner_r, start=90, end=180),
            (-width / 2, -b),
            s3d.arc(center=(-a, -b), r=corner_r, start=180, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, plate_t, both=True)
    plate = drill_mount(plate, motor_x, motor_d, screw_pitch, screw_d, nose_x, nose_d)
    plate = s3d.at(plate, rx=90, y=(thickness - plate_t) / 2)
    pad = s3d.extrude("rear_pad", s3d.rect(pad_right - pad_left, thickness - plate_t), pad_height, both=True)
    pad = s3d.at(pad, x=(pad_left + pad_right) / 2, y=-plate_t / 2)
    return s3d.join(plate, pad)


def drill_mount(plate, motor_x, motor_d, pitch, screw_d, nose_x, nose_d):
    plate = s3d.hole(plate, motor_d, on=(motor_x, 0))
    plate = s3d.hole(plate, nose_d, on=(nose_x, 0))
    frames = s3d.grid(2, 2, pitch, pitch, on=s3d.Frame((motor_x, 0, 0)))
    return s3d.hole(plate, screw_d, on=frames)


def idler_pulley_mount(name, w=20, d=21, h=10, arm=4.5, back=3, bore_d=5.5, bore_y=-5.5, edge_r=1):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = round_outside(body, edge_r)
    body = open_slot(body, w - 2 * arm, d - back, h, -back / 2)
    return cross_bores(body, bore_d, w, bore_y, d)


def round_outside(body, r):
    return s3d.fillet(body, r)


def open_slot(body, width, length, height, y):
    tool = s3d.at(s3d.extrude("slot", s3d.rect(width, length), height, both=True), y=y)
    return s3d.cut(body, tool)


def cross_bores(body, diameter, width, y, depth):
    body = s3d.hole(body, diameter, on=s3d.Frame((width / 2, y, 0), normal=(1, 0, 0)))
    return s3d.hole(body, diameter, on=s3d.Frame((0, depth / 2, 0), normal=(0, 1, 0)))


def v_slot_rail(name, width=20, height=1000, bore_d=4.2):
    half = width / 2
    profile = s3d.poly(
        [
            (-half, -half),
            (-half, -6.5),
            (-8.2, -4.0),
            (-8.2, -7.0),
            (-6.0, -7.0),
            (-2.9, -3.9),
            (-2.9, 3.9),
            (-6.0, 7.0),
            (-8.2, 7.0),
            (-8.2, 4.0),
            (-half, 6.5),
            (-half, half),
            (-6.5, half),
            (-4.0, 8.2),
            (-7.0, 8.2),
            (-7.0, 6.0),
            (-3.9, 2.9),
            (3.9, 2.9),
            (7.0, 6.0),
            (7.0, 8.2),
            (4.0, 8.2),
            (6.5, half),
            (half, half),
            (half, 6.5),
            (8.2, 4.0),
            (8.2, 7.0),
            (6.0, 7.0),
            (2.9, 3.9),
            (2.9, -3.9),
            (6.0, -7.0),
            (8.2, -7.0),
            (8.2, -4.0),
            (half, -6.5),
            (half, -half),
            (6.5, -half),
            (4.0, -8.2),
            (7.0, -8.2),
            (7.0, -6.0),
            (3.9, -2.9),
            (-3.9, -2.9),
            (-7.0, -6.0),
            (-7.0, -8.2),
            (-4.0, -8.2),
            (-6.5, -half),
        ]
    )
    rail = s3d.extrude(name, profile, height, both=True)
    s3d.hole(rail, bore_d)
    return rail


def idler_pulley_spacer(name):
    ob = s3d.extrude(name, s3d.circle(15.23), 11.0, both=True)
    s3d.hole(ob, 5.5)
    return s3d.at(ob, rx=90)


def linear_carriage(
    name,
    w=67,
    d=24,
    h=78,
    leg_w=22,
    wall=4,
    head_h=12,
    head_depth=9.5,
    bore_pitch=36.14,
    bore_d=5.5,
    center_d=4.5,
    fin_reach=10,
):
    top = h / 2
    back = d / 2
    front = back - head_depth
    beam = s3d.extrude(name, s3d.rect(w, head_h, r=wall), head_depth)
    beam = s3d.at(beam, rx=90, y=back, z=top - head_h / 2)
    trim = s3d.extrude(
        "slope",
        s3d.poly([(front, top - wall / 2), (back - wall, top), (back, top), (back, top + wall), (front, top + wall)]),
        w,
        both=True,
    )
    trim = s3d.at(trim, rx=90, rz=90)
    beam = s3d.cut(beam, trim)
    beam = mounting_holes(beam, bore_pitch, bore_d, center_d, back, top - head_h / 2)
    x = -w / 2 + wall + leg_w / 2
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(leg_w, wall, r=wall / 2), top - head_h - 1), x=x, y=back - wall / 2, z=1
    )
    shelf = s3d.extrude("shelf", s3d.rect(leg_w, wall, r=wall / 2), d - wall / 2)
    shelf = s3d.at(shelf, rx=90, x=x, y=back, z=wall / 2)
    lower = s3d.at(s3d.extrude("lower", s3d.rect(leg_w, wall / 2), top + 1), x=x, y=-back + wall / 4, z=-top)
    beam = s3d.join(beam, upper, shelf, lower)
    fin = end_fin(w, wall, top, front, fin_reach)
    return s3d.join(beam, fin, s3d.transform(s3d.copy(fin), mirror="x"))


def mounting_holes(ob, pitch, d, center_d, y, z):
    frame = s3d.Frame((0, y, z), normal=(0, 1, 0))
    ob = s3d.hole(ob, d, on=s3d.grid(2, 1, pitch, on=frame))
    return s3d.hole(ob, center_d, on=frame)


def end_fin(w, t, top, front, reach):
    tip = front - reach
    profile = s3d.poly([(w / 2 - t / 4, tip), (w / 2, tip), (w / 2, front + t), (w / 2 - t, front + t)])
    fin = s3d.at(s3d.extrude("end fin", profile, t), z=top - t * 2 - t / 4)
    frame = s3d.Frame((w / 2, front - reach / 2, top - t * 2 - t / 4 + t / 2), normal=(1, 0, 0))
    return s3d.pocket(fin, s3d.rect(reach - t / 2, t / 2), depth=t * 2, on=frame)


def gt2_drive_pulley(name, length=14, diameter=15, bore_d=5, hub_d=12.2, hub_length=7, radial_d=2.5, rim_length=1):
    collar_length = length - hub_length - rim_length
    collar = s3d.at(
        s3d.extrude(name, s3d.circle(diameter), collar_length, both=True), x=(collar_length - length) / 2, ry=90
    )
    hub = s3d.at(
        s3d.extrude("hub", s3d.circle(hub_d), hub_length, both=True), x=length / 2 - rim_length - hub_length / 2, ry=90
    )
    rim = s3d.at(s3d.extrude("rim", s3d.circle(diameter), rim_length, both=True), x=(length - rim_length) / 2, ry=90)
    pulley = s3d.join(collar, hub, rim)
    drill_bores(pulley, length, diameter, bore_d, radial_d, (collar_length - length) / 2)
    return pulley


def drill_bores(pulley, length, diameter, bore_d, radial_d, collar_x):
    s3d.hole(pulley, bore_d, on=s3d.Frame((length / 2, 0, 0), normal=(1, 0, 0)))
    s3d.hole(
        pulley,
        radial_d,
        on=s3d.Frame((collar_x, 0, diameter / 2), normal=(0, 0, 1)),
        depth=(diameter - bore_d) / 2 + radial_d / 2,
    )
    s3d.hole(
        pulley,
        radial_d,
        on=s3d.Frame((collar_x, diameter / 2, 0), normal=(0, 1, 0)),
        depth=(diameter - bore_d) / 2 + radial_d / 2,
    )
