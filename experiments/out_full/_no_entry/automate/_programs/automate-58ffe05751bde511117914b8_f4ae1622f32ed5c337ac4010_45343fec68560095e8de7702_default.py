import math
import sand3d as s3d


def gearmotor_mount():
    motor_mount = motor_mount_body()
    part_a_body = output_shaft(motor_mount, "part_a_body", x=-16, y=0.7, z=17.5, rx=90)
    return s3d.assembly("gearmotor_mount", motor_mount, part_a_body, part_a_body=part_a_body)


def output_shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft_body = s3d.at(part_a_body(name), on=frame)
    s3d.joint(f"{name}_spin", shaft_body, frame, kind="continuous")
    return shaft_body


def motor_mount_body():
    mounting_screw_1 = s3d.transform(mounting_screw("mounting_screw_1"), x=5, y=2.49, z=26.5, rx=90)
    base_plate_piece = s3d.transform(base_plate("base_plate"), x=-0.02, y=0.05, z=1.88)
    flanged_nut_1 = s3d.transform(flanged_nut("flanged_nut_1"), x=5, y=12.97, z=26.5, rx=180)
    mounting_screw_2 = s3d.transform(mounting_screw("mounting_screw_2"), x=5, y=2.49, z=8.5, rx=90)
    flanged_nut_2 = s3d.transform(flanged_nut("flanged_nut_2"), x=5, y=12.97, z=8.5, rx=180)
    gearcase_cover_piece = s3d.transform(gearcase_cover("gearcase_cover"), x=25.35, y=-0.2, z=17.5, rx=180)
    motor_housing_piece = s3d.transform(motor_housing("motor_housing"), x=-6.2, y=0.1, z=17.5)
    mounting_bracket_piece = s3d.transform(mounting_bracket("mounting_bracket"), x=-0.02, y=0.05, z=16.4)
    return s3d.group(
        "motor_mount",
        mounting_screw_1,
        base_plate_piece,
        flanged_nut_1,
        mounting_screw_2,
        flanged_nut_2,
        gearcase_cover_piece,
        motor_housing_piece,
        mounting_bracket_piece,
    )


def part_a_body(name):
    piece = part_a(f"{name}_piece")
    piece = s3d.transform(piece, rx=90, rz=82.65)
    return s3d.group(name, piece)


def part_a(name, diameter=5.6, length=36.2, bore_d=2, waist_length=21.6, flat_height=2.06):
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    shaft = s3d.at(shaft, rx=90)
    shaft = end_flats(shaft, diameter, length, waist_length, flat_height)
    return axial_bore(shaft, bore_d, length)


def end_flats(shaft, diameter, length, waist_length, flat_height):
    end_length = (length - waist_length) / 2
    cutter = s3d.at(
        s3d.box("flat cutter", diameter * 2, end_length, diameter), y=-(length + waist_length) / 4, z=flat_height
    )
    lower = s3d.transform(s3d.copy(cutter), mirror="z")
    other = s3d.transform(s3d.copy(cutter), mirror="y")
    other_lower = s3d.transform(s3d.copy(lower), mirror="y")
    return s3d.cut(shaft, cutter, lower, other, other_lower)


def axial_bore(shaft, diameter, length):
    return s3d.hole(shaft, diameter, depth=length, on=s3d.Frame(origin=(0, length / 2, 0), normal=(0, 1, 0)))


def mounting_screw(
    name, length=30, shaft_d=3, head_d=5.6, pitch=0.5, head_h=1.3, drive_w=0.8, drive_l=3.4, drive_depth=1.8
):
    threaded = s3d.at(s3d.thread(name, shaft_d, length - head_h, pitch), z=-length / 2)
    head = s3d.at(s3d.cone("head", shaft_d, head_h, d2=head_d), z=length / 2 - head_h)
    screw = s3d.join(threaded, head)
    return cross_drive(screw, drive_w, drive_l, drive_depth, length / 2)


def cross_drive(ob, width, length, depth, top):
    drive = s3d.extrude("drive", s3d.rect(width, length), depth)
    cross = s3d.join(drive, s3d.transform(s3d.copy(drive), rz=90))
    return s3d.cut(ob, s3d.at(cross, z=top - depth))


def base_plate(name):
    return s3d.extrude(name, s3d.rect(100.0, 50.0), 3.85, both=True)


def flanged_nut(
    name, across=6.58, body_h=2.5, bore_d=3.0, minor_d=2.35, flange_d=4.79, flange_h=0.38, pitch=0.48, end_y=1.18
):
    flat = across * math.cos(math.radians(30))
    bevel = (across - flat) / 2 / math.tan(math.radians(60))
    body = s3d.extrude(name, s3d.polygon(6, across), body_h)
    body = s3d.transform(body, rz=30)
    envelope = s3d.revolve(
        "end chamfers",
        s3d.poly(
            [(0, 0), (flat / 2, 0), (across / 2, bevel), (across / 2, body_h - bevel), (flat / 2, body_h), (0, body_h)]
        ),
    )
    body = s3d.intersect(body, envelope)
    body = s3d.hole(body, minor_d)
    body = thread_reliefs(body, bore_d, body_h, pitch)
    body = s3d.hole(body, minor_d, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)), csk=(bore_d, 90))
    body = s3d.hole(body, minor_d, on=s3d.Frame((0, 0, body_h)), csk=(bore_d, 90))
    flange = s3d.cylinder("flange", flange_d, flange_h + flange_h / 100)
    flange = s3d.hole(flange, bore_d)
    flange = s3d.at(flange, z=-flange_h)
    body = s3d.join(body, flange)
    return s3d.transform(body, rx=90, y=end_y)


def thread_reliefs(body, major, length, pitch):
    tool = s3d.thread("internal thread", major, length + 2 * pitch, pitch)
    tool = s3d.at(tool, z=-pitch)
    return s3d.cut(body, tool)


def gearcase_cover(
    name,
    length=31.71,
    diameter=20.2,
    flat_width=15.52,
    nose_radius=3,
    boss_d=9.9,
    boss_length=2.2,
    pin_d=2,
    pin_length=0.8,
    notch_d=3.5,
    notch_pitch=17.9,
    notch_depth=6.3,
    tab_width=1.5,
):
    rear = -length / 2
    end = length / 2 - pin_length - boss_length
    housing = s3d.cylinder(name, diameter, end - rear)
    housing = s3d.fillet(housing, nose_radius, edges="top")
    housing = s3d.transform(housing, ry=90, x=rear)
    clip = s3d.extrude("side_limits", s3d.rect(length * 2, flat_width), diameter * 2, both=True)
    housing = s3d.intersect(housing, clip)
    boss = clipped_boss(boss_d, boss_length, end, flat_width / 2 - (diameter - flat_width) / 2)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), pin_length), ry=90, x=end + boss_length)
    housing = s3d.join(housing, boss, pin)
    housing = end_notches(housing, notch_d, notch_pitch, notch_depth, end)
    tab = s3d.at(
        s3d.box("tab", tab_width, tab_width * 2, boss_d), x=end - tab_width / 2, y=-flat_width / 2, z=-boss_d / 2
    )
    return s3d.join(housing, tab)


def clipped_boss(diameter, length, start, flat):
    boss = s3d.at(s3d.cylinder("boss", diameter, length), ry=90, x=start)
    limit = s3d.at(
        s3d.extrude("boss_limit", s3d.rect(length * 2, diameter * 2), diameter * 2, both=True),
        x=start + length / 2,
        y=flat - diameter,
    )
    return s3d.intersect(boss, limit)


def end_notches(ob, diameter, pitch, depth, end):
    frame = s3d.Frame((end, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(1, 2, 0, pitch, on=frame))


def motor_housing(
    name,
    w=54.34,
    d=24.34,
    h=24.39,
    wall=1.5,
    shell_h=22.4,
    rear=-21.4,
    front=15.7,
    side_lo=-8.9,
    side_hi=9.6,
    sleeve_l=11.4,
    screw_x=11.2,
    screw_z=9,
    screw_d=3,
):
    body = rounded_case(name, rear, front, shell_h, 5, side_hi - side_lo, (side_lo + side_hi) / 2)
    inside = rounded_case("cavity", rear + wall, front - wall, shell_h - 2 * wall, 5 - wall, 15.7, 0.45)
    body = s3d.cut(body, inside)
    boss = s3d.at(
        s3d.extrude("screw_boss", s3d.circle(2 * screw_d), 15.7, both=True), rx=90, x=screw_x, y=0.45, z=screw_z
    )
    clip = s3d.extrude("boss_trim", s3d.rect(w, d), shell_h, both=True)
    boss = s3d.intersect(boss, clip)
    body = s3d.join(body, boss, s3d.transform(s3d.copy(boss), mirror="z"))
    body = s3d.hole(
        body,
        screw_d,
        on=s3d.grid(1, 2, 0, 2 * screw_z, on=s3d.Frame((screw_x, side_hi, 0), normal=(0, 1, 0), up=(0, 0, 1))),
    )
    sleeve = s3d.extrude(
        "sleeve", flat_round(shell_h, 8.6), sleeve_l, on=s3d.Frame((front, -0.3, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
    sleeve = s3d.pocket(
        sleeve,
        flat_round(20.2, 7.76),
        on=s3d.Frame((front + sleeve_l, -0.3, 0), normal=(1, 0, 0), up=(0, 0, 1)),
        depth=sleeve_l,
    )
    sleeve = s3d.pocket(sleeve, s3d.rect(3, 7), on=s3d.Frame((22.5, 8.3, 0), normal=(0, 1, 0), up=(0, 0, 1)), depth=d)
    latch = s3d.at(s3d.extrude("latch", s3d.rect(3, 3), 3, both=True), x=22.5, y=10.3)
    sleeve = s3d.join(sleeve, latch, s3d.transform(s3d.copy(latch), mirror="y", y=-0.6))
    body = s3d.join(body, sleeve)
    tab = s3d.at(
        s3d.extrude("rear_tab", s3d.rect(w / 2 + rear, 5.8), 3.3, both=True), rx=90, x=(rear - w / 2) / 2, y=0.45
    )
    tab = s3d.hole(tab, 2.9, on=s3d.Frame((-24.25, 3, 0), normal=(0, 1, 0)))
    body = s3d.join(body, tab)
    boss = s3d.at(s3d.extrude("centre_boss", s3d.circle(5), 19, both=True), rx=90, x=-9.8, y=0.6)
    body = s3d.join(body, boss)
    body = s3d.hole(body, 2, on=s3d.Frame((-9.8, side_hi + wall, 0), normal=(0, 1, 0)))
    pin = s3d.at(s3d.extrude("pin", s3d.circle(3.9), 2.1), rx=-90, x=1.8, y=side_hi)
    return s3d.join(body, pin)


def rounded_case(name, left, right, height, radius, depth, y):
    p = s3d.poly(
        [
            (left + radius, -height / 2),
            (right, -height / 2),
            (right, height / 2),
            (left + radius, height / 2),
            s3d.arc(center=(left + radius, height / 2 - radius), r=radius, start=90, end=180),
            (left, -height / 2 + radius),
            s3d.arc(center=(left + radius, -height / 2 + radius), r=radius, start=180, end=270),
        ]
    )
    return s3d.at(s3d.extrude(name, p, depth, both=True), rx=90, y=y)


def flat_round(d, half_width):
    a = math.degrees(math.acos(half_width / (d / 2)))
    return s3d.poly([s3d.arc(r=d / 2, start=a, end=180 - a), s3d.arc(r=d / 2, start=180 + a, end=360 - a)])


def mounting_bracket(name, width=18.65, depth=22.7, height=25.2):
    t = 2
    wall = 1.5
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth), t, both=True), z=-height / 2 + t / 2)
    wall_h = height - t
    side = s3d.extrude("wall", s3d.rect(width, wall), wall_h, both=True)
    side = s3d.at(side, z=-height / 2 + t + wall_h / 2, y=depth / 2 - wall / 2)
    other = s3d.transform(s3d.copy(side), mirror="y")
    s3d.join(base, side, other)
    add_holes(base, depth)
    return base


def add_holes(ob, depth):
    p = depth / 2
    s3d.hole(ob, 3.8, depth=3, on=s3d.Frame((5.02, p, 10.1), normal=(0, -1, 0)))
    s3d.hole(ob, 3.8, depth=3, on=s3d.Frame((5.02, p, -7.9), normal=(0, -1, 0)))
    s3d.hole(ob, 4.5, depth=3, on=s3d.Frame((5.02, -p, 10.1), normal=(0, 1, 0)))
    s3d.hole(ob, 4.5, depth=3, on=s3d.Frame((5.02, -p, -7.9), normal=(0, 1, 0)))
    s3d.hole(ob, 4.9, depth=3, on=s3d.Frame((-4.38, p, 1.1), normal=(0, -1, 0)))
