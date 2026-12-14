import math
import sand3d as s3d


def servo_linkage():
    base_structure = base_structure_body()
    pivot_carriage = servo_carriage(base_structure, "pivot_carriage", x=-16.1, y=-25.27, z=10.09, rx=90)
    output_shaft = shaft(pivot_carriage, "output_shaft", x=-65.85, y=-3.09, z=-16.71, ry=90, rz=178.55)
    return s3d.assembly("servo_linkage", base_structure, pivot_carriage, output_shaft)


def servo_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    servo_carriage = s3d.at(pivot_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", servo_carriage, frame, kind="prismatic", range=(-5.4, 0))
    s3d.joint(f"{name}_spin", servo_carriage, frame, kind="continuous")
    return servo_carriage


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft = s3d.at(output_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", shaft, frame, kind="prismatic", range=(-80.4, 0))
    s3d.joint(f"{name}_spin", shaft, frame, kind="continuous")
    return shaft


def base_structure_body():
    servo_motor_housing_1 = s3d.transform(
        servo_motor_housing("servo_motor_housing_1"), x=67.56, y=-7.88, z=10.09, rz=180
    )
    servo_motor_shaft_1 = s3d.transform(servo_motor_shaft("servo_motor_shaft_1"), x=71.17, y=-21.3, z=10.09)
    servo_motor_shaft_2 = s3d.transform(servo_motor_shaft("servo_motor_shaft_2"), x=-16.1, y=-23.29, z=10.09)
    actuator_beam_piece = s3d.transform(actuator_beam("actuator_beam"), x=27.69, y=7.68, z=10.09)
    servo_motor_housing_3 = s3d.transform(
        servo_motor_housing("servo_motor_housing_3"), x=-12.49, y=-7.82, z=10.09, rx=180
    )
    return s3d.group(
        "base_structure",
        servo_motor_housing_1,
        servo_motor_shaft_1,
        servo_motor_shaft_2,
        actuator_beam_piece,
        servo_motor_housing_3,
    )


def pivot_carriage_body(name):
    housing = s3d.transform(
        servo_motor_housing(f"{name}_servo_motor_housing"), x=-52.36, y=-3.43, z=-20.32, ry=90, rz=88.55
    )
    bracket = s3d.transform(mounting_bracket(f"{name}_mounting_bracket"), x=-20, y=0, z=-22.5, ry=-90, rz=90)
    return s3d.group(name, housing, bracket)


def output_shaft_body(name):
    piece = s3d.transform(servo_motor_shaft(f"{name}_piece"), z=1.98, rx=90)
    return s3d.group(name, piece)


def servo_motor_housing(
    name,
    w=36.67,
    d=27,
    h=12.59,
    case_w=23.03,
    ear_w=4.64,
    ear_t=2.32,
    boss_l=4.28,
    big_d=11.45,
    small_d=5.7,
    pin_l=8,
    pin_d=1,
    pin_pitch=1.05,
):
    cx = 2.18
    front = d / 2 - boss_l
    back = -d / 2
    ear_y = 4
    body = s3d.at(s3d.extrude(name, s3d.rect(case_w, front - back), h, both=True), x=cx, y=(front + back) / 2)
    body = mounting_ears(body, cx, case_w, ear_w, ear_t, ear_y, h)
    boss = s3d.at(s3d.cylinder("boss", big_d, boss_l), x=-3.61, y=d / 2, rx=90)
    small = s3d.at(s3d.cylinder("small_boss", small_d, boss_l), x=2.76, y=d / 2, rx=90)
    s3d.join(body, boss, small)
    s3d.hole(body, 4.7, depth=2.05, on=s3d.Frame((-3.61, d / 2, 0), normal=(0, 1, 0)))
    rear_holes(body, cx, back, case_w, h, 2)
    leads = s3d.at(
        s3d.cylinder("lead", pin_d, pin_l + pin_d),
        on=s3d.grid(
            3, 1, pin_pitch, on=s3d.Frame((cx - case_w / 2 - pin_l - pin_d, -8.7, 0), normal=(1, 0, 0), up=(0, -1, 0))
        ),
    )
    s3d.join(body, leads)
    return body


def mounting_ears(body, cx, case_w, width, thickness, y, height):
    ear = s3d.at(s3d.extrude("ear", s3d.rect(width, thickness), height, both=True), x=case_w / 2 + width / 2, y=y)
    other = s3d.transform(s3d.copy(ear), mirror="x")
    s3d.transform(ear, x=cx)
    s3d.transform(other, x=cx)
    s3d.join(body, ear, other)
    s3d.hole(
        body,
        1.95,
        depth=thickness,
        on=s3d.grid(2, 1, case_w + width, on=s3d.Frame((cx, y + thickness / 2, 0), normal=(0, 1, 0))),
    )
    return body


def rear_holes(body, cx, back, width, height, diameter):
    s3d.hole(
        body,
        diameter,
        depth=1,
        on=s3d.grid(2, 2, width - diameter, height - diameter, on=s3d.Frame((cx, back, 0), normal=(0, -1, 0))),
    )


def servo_motor_shaft(name):
    ob = s3d.extrude(name, s3d.circle(4.6), 3.95, both=True)
    s3d.hole(ob, 1.8)
    return s3d.at(ob, rx=90)


def mounting_bracket(
    name,
    w=45,
    d=69,
    h=15,
    wall=3,
    radius=5,
    bore=5,
    neck_width=15,
    neck_length=10,
    latch_width=23,
    tip_width=33,
    tip_length=7,
    cross_start=0.5,
):
    cross_end = cross_start + wall
    neck_end = cross_end + neck_length
    ridge_end = neck_end + radius
    window_end = d / 2 - wall
    bottom = -h / 2
    part = make_fork(name, w, -d / 2, cross_end, h, wall, radius, bore, neck_length)
    add_block(part, "cross", w, wall, h, 0, cross_start + wall / 2, 0)
    add_block(
        part, "neck", neck_width, neck_length, h - radius, 0, (cross_end + neck_end) / 2, bottom + (h - radius) / 2
    )
    cut_window(part, neck_length, neck_length - wall, (cross_end + neck_end) / 2, h)
    add_block(part, "ridge", latch_width, radius, h - wall, 0, (neck_end + ridge_end) / 2, bottom + (h - wall) / 2)
    add_block(
        part, "rear", latch_width, window_end - ridge_end, radius, 0, (ridge_end + window_end) / 2, bottom + radius / 2
    )
    add_block(part, "tip", tip_width, tip_length, radius, 0, (d - tip_length) / 2, bottom + radius / 2)
    cut_window(part, neck_width, neck_length, window_end - neck_length / 2, h)
    ear_width = (tip_width - latch_width) / 2
    ear = s3d.at(
        s3d.box("ear", ear_width, tip_length, tip_length),
        x=(tip_width - ear_width) / 2,
        y=(d - tip_length) / 2,
        z=bottom + radius,
    )
    s3d.join(part, ear, s3d.transform(s3d.copy(ear), mirror="x"))
    return part


def add_block(ob, name, w, d, h, x, y, z):
    block = s3d.at(s3d.extrude(name, s3d.rect(w, d), h, both=True), x=x, y=y, z=z)
    return s3d.join(ob, block)


def cut_window(ob, w, d, y, h):
    return s3d.pocket(ob, s3d.rect(w, d), on=s3d.Frame((0, y, h / 2)), depth=h * 2)


def make_fork(name, w, y0, y1, h, t, r, bore, neck_length):
    outline = s3d.poly(
        [
            (y0, -h / 2 + r),
            s3d.arc(center=(y0 + r, -h / 2 + r), r=r, start=180, end=270),
            (y1, -h / 2),
            (y1, h / 2),
            (y0 + r, h / 2),
            s3d.arc(center=(y0 + r, h / 2 - r), r=r, start=90, end=180),
        ]
    )
    side = s3d.extrude(name, outline, t, on=s3d.Frame((w / 2 - t, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
    s3d.hole(side, bore, on=s3d.Frame((w / 2, -2 * neck_length, 0), normal=(1, 0, 0)), depth=t)
    return s3d.join(side, s3d.transform(s3d.copy(side), mirror="x"))


def actuator_beam(
    name,
    length=100,
    width=35,
    height=20,
    web=4.5,
    flange=3,
    window_width=20,
    window_height=12,
    rib_width=16,
    shaft_d=4,
    shaft_length=15,
    shaft_inset=6,
):
    depth = width - shaft_length
    beam = s3d.at(s3d.extrude(name, s3d.rect(length, depth), height, both=True), y=-shaft_length / 2)
    beam = channel_reliefs(beam, length, depth, height, web, flange, window_width, rib_width)
    beam = centre_window(beam, window_width, window_height, depth)
    pin = s3d.at(
        s3d.cylinder("shaft", shaft_d, shaft_length), x=length / 2 - shaft_inset, y=width / 2 - shaft_length, rx=-90
    )
    return s3d.join(beam, pin)


def channel_reliefs(beam, length, depth, height, web, flange, window_width, rib_width):
    relief_length = (length - window_width) / 2 - rib_width
    pitch = length - relief_length
    frames = s3d.grid(2, px=pitch, on=s3d.bbox(beam, "-Y"))
    return s3d.pocket(beam, s3d.rect(relief_length, height - 2 * flange), depth=depth - web, on=frames)


def centre_window(beam, width, height, depth):
    return s3d.pocket(beam, s3d.rect(width, height), depth=depth, on=s3d.bbox(beam, "-Y"))
