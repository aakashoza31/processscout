import math
import sand3d as s3d


def sawhorse_stand():
    part_f = part_f_body()
    right_adjuster = adjusting_nut(part_f, "right_adjuster", x=31.14, y=9.08, z=88.92)
    left_adjuster = adjusting_nut(part_f, "left_adjuster", x=-31.09, y=9.08, z=88.76, range=(-77.6, 51.7))
    right_screw = adjusting_screw(part_f, "right_screw", x=31.14, y=9.08, z=88.92, rx=-180)
    left_screw = adjusting_screw(left_adjuster, "left_screw", z=-0.12, rx=-180, range=(-4.1, 4.1))
    return s3d.assembly("sawhorse_stand", part_f, right_adjuster, left_adjuster, right_screw, left_screw)


def adjusting_nut(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-77.7, 51.5)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(adjuster_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def adjusting_screw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-20.7, 74.6)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(screw_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_f_body():
    pieces = [
        s3d.transform(right_leg_plate("right_leg_plate_piece"), x=-31.09, y=7.23, z=109.36, rx=100),
        s3d.transform(tie_plate("tie_plate_piece"), x=0.02, y=11.05, z=102.2, rx=100),
        s3d.transform(block("top_rail_piece", 82.55, 25.4, 5.08), x=0.02, y=9.08, z=86.38),
        s3d.transform(part_d("part_d_piece"), x=0.02, y=17.98, z=117.88, rx=-80),
        s3d.transform(right_side_bracket("right_side_bracket_piece"), x=28.6, y=6.2, z=115.21, rx=100),
        s3d.transform(part_f("part_f_piece"), y=9.08, z=50.82),
        s3d.transform(left_leg_plate("left_leg_plate_piece"), x=31.14, y=7.23, z=109.36, rx=100),
        s3d.transform(clamp_handle("clamp_handle_piece"), x=0.02, y=-30.18, z=109.39, rx=-170),
        s3d.transform(slotted_mounting_plate("slotted_mounting_plate_piece"), x=0.02, y=-5.79, z=113.69, rx=100),
        s3d.transform(block("backing_plate_piece", 41.91, 5.08, 29.21), x=0.02, y=3.45, z=130.79, rx=-80),
        s3d.transform(left_side_bracket("left_side_bracket_piece"), x=-28.55, y=6.2, z=115.21, rx=100),
    ]
    return s3d.group("part_f_body", *pieces)


def adjuster_body(name):
    p = s3d.transform(adjustment_nut(name + "_piece"), z=-7.9)
    return s3d.group(name, p)


def screw_body(name):
    p = s3d.transform(adjustment_screw(name + "_piece"), x=-0.04, z=-5.92, rx=180)
    return s3d.group(name, p)


def right_leg_plate(name, width=20.32, height=19.05, slope=10, back_y=-1.0927, bore_d=6.76, bore_y=-0.72, bore_z=-1.75):
    depth = height * math.tan(math.radians(slope))
    outline = s3d.poly([(back_y, -height / 2), (back_y + depth, height / 2), (back_y, height / 2)])
    return drill_bore(
        s3d.extrude(name, outline, width, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))),
        bore_d,
        bore_y,
        bore_z,
        slope,
        height,
    )


def drill_bore(plate, diameter, y, z, slope, clearance):
    a = math.radians(slope)
    n = (0, -math.cos(a), math.sin(a))
    return s3d.hole(plate, diameter, on=s3d.Frame((0, y + n[1] * clearance, z + n[2] * clearance), normal=n))


def adjustment_nut(name, across=12.83, height=5.556, bore_d=4.7, counter_d=6.35, pitch=1.27):
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, across), height, both=True), rz=90)
    body = turned_chamfers(body, across, height)
    return bore_and_thread(body, bore_d, counter_d, height, pitch)


def turned_chamfers(body, across, height):
    r = across * math.sqrt(3) / 4
    b = (across / 2 - r) / math.tan(math.radians(60))
    p = [
        (0, -height / 2),
        (r, -height / 2),
        (across / 2, -height / 2 + b),
        (across / 2, height / 2 - b),
        (r, height / 2),
        (0, height / 2),
    ]
    return s3d.intersect(body, s3d.revolve("turned_chamfers", p))


def bore_and_thread(body, bore_d, counter_d, height, pitch):
    s3d.hole(body, bore_d)
    s3d.hole(body, bore_d, on=body.face("top"), csk=(counter_d, 90))
    s3d.hole(body, bore_d, on=body.face("bottom"), csk=(counter_d, 90))
    t = s3d.at(s3d.thread("thread_tool", counter_d, height + pitch, pitch), z=-height / 2 - pitch / 8, rz=180)
    return s3d.cut(body, t)


def tie_plate(name, w=82.8, t=4.25, h=24.34):
    yt = 1.54
    zl = -h / 2
    zh = h / 2
    yl = yt - t
    p = s3d.poly([(-zl, yl), (-zl, yt), (-zh, yt), (-zl, yl)])
    plate = s3d.at(s3d.extrude(name, p, w, both=True), ry=90)
    bore = s3d.cylinder("bore", 6.76, 2.39)
    s3d.cut(
        plate,
        s3d.at(s3d.copy(bore), x=-31.12, y=0.95, z=1.83, rx=10),
        s3d.at(s3d.copy(bore), x=31.12, y=0.95, z=1.83, rx=10),
    )
    return plate


def adjustment_screw(
    name,
    shaft_d=6.35,
    shaft_l=34.93,
    head_d=11.95,
    pitch=1.27,
    head_bottom=15.57,
    head_top=18.92,
    sphere_z=13.86,
    socket_flat=3.97,
    socket_depth=2.35,
):
    shaft = s3d.at(s3d.thread(name, shaft_d, shaft_l, pitch), z=head_bottom - shaft_l)
    crown = screw_head(head_d, sphere_z, head_bottom, head_top)
    screw = s3d.join(shaft, crown)
    s3d.pocket(screw, s3d.polygon(6, socket_flat / (3**0.5 / 2)), depth=socket_depth, on=s3d.Frame((0, 0, head_top)))
    return screw


def screw_head(diameter, centre_z, bottom, top):
    c = s3d.at(s3d.sphere("crown", diameter), z=centre_z - diameter / 2)
    clip = s3d.at(s3d.extrude("clip", s3d.rect(diameter * 2, diameter * 2), top - bottom), z=bottom)
    return s3d.intersect(c, clip)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def part_d(name, w=41.91, d=25.4, t=5.08, opening_w=22.2, opening_d=15.84):
    p = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    return s3d.cut(p, s3d.extrude("opening", s3d.rect(opening_w, opening_d), t * 2, both=True))


def right_side_bracket(name, width=25.4, depth=25.4, height=19.05):
    wall = width / 5
    a = s3d.at(s3d.extrude("upright", s3d.rect(wall, depth), height, both=True), x=-width / 2 + wall / 2, y=0.5868)
    b = s3d.at(s3d.extrude("foot", s3d.rect(width - wall, wall), height, both=True), x=wall / 2, y=-9.57)
    body = s3d.join(a, b)
    s3d.hole(body, 6.76, depth=6.35, on=s3d.Frame((2.54, -9.57, -1.24), normal=(0, -0.98, 0.17)))
    return body


def part_f(name, length=152.4, depth=142.72, height=101.6, tube=12.7, wall=1.5875):
    rail = s3d.at(s3d.extrude(name, s3d.rect(length, tube * 2), tube, both=True), z=height / 2 - tube / 2)
    rail = rail_bore(rail, length, tube, wall, height / 2 - tube / 2)
    s3d.hole(rail, wall * 2, on=s3d.grid(2, 1, length / 3).move(z=height / 2))
    leg = s3d.transform(splayed_leg(tube, wall, height, depth), x=length / 2 - tube / 2)
    pair = s3d.join(leg, s3d.transform(s3d.copy(leg), mirror="y"))
    return s3d.join(rail, pair, s3d.transform(s3d.copy(pair), mirror="x"))


def rail_bore(ob, length, tube, wall, z):
    tool = s3d.extrude("rail opening", s3d.rect(tube - 2 * wall, tube * 2 - 2 * wall), length, both=True)
    return s3d.cut(ob, s3d.at(tool, ry=90, z=z))


def splayed_leg(tube, wall, height, depth):
    slope = math.tan(math.radians(30))
    outer = depth / 2
    upper = outer - height * slope
    width = tube / math.cos(math.radians(30))
    f = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    p = s3d.poly([(upper - width, height / 2), (upper, height / 2), (outer, -height / 2), (outer - width, -height / 2)])
    leg = s3d.extrude("leg", p, tube, both=True, on=f)
    inset = wall / math.cos(math.radians(30))
    v = s3d.poly(
        [
            (upper - width + inset, height / 2),
            (upper - inset, height / 2),
            (outer - inset, -height / 2),
            (outer - width + inset, -height / 2),
        ]
    )
    return s3d.cut(leg, s3d.extrude("leg opening", v, tube - 2 * wall, both=True, on=f))


def left_leg_plate(name, w=20.32, h=19.05, angle=10, bore_d=6.76, back_y=-1.093, bore_z=-1.75):
    t = h * math.tan(math.radians(angle))
    p = s3d.poly([(back_y, -h / 2), (back_y + t, h / 2), (back_y, h / 2)])
    return drill_plate(s3d.at(s3d.extrude(name, p, w, both=True), rx=90, rz=90), bore_d, back_y, bore_z, angle)


def drill_plate(plate, diameter, back_y, height, angle):
    return s3d.hole(
        plate,
        diameter,
        on=s3d.Frame((0, back_y, height), normal=(0, -math.cos(math.radians(angle)), math.sin(math.radians(angle)))),
    )


def clamp_handle(
    name, w=31.75, total=97.79, h=25.4, body_depth=19.05, radius=2.54, rod_d=3.17, shoulder_d=4.76, rod_length=61.66
):
    back = -total / 2 + radius
    front = back + body_depth
    body = s3d.at(s3d.extrude(name, s3d.rect(w, body_depth), h, both=True), y=(front + back) / 2)
    s3d.fillet(body, radius)
    rear_rim(body, w - 4 * radius, h - 4 * radius, h / 8, radius, back)
    return s3d.join(body, turned_stem(rod_d, shoulder_d, radius, front, total / 2, rod_length))


def rear_rim(body, width, height, wall, depth, back):
    rim = s3d.extrude("rear_rim", s3d.rect(width, height), depth)
    s3d.pocket(rim, s3d.rect(width - 2 * wall, height - 2 * wall), on=rim.face("top"))
    s3d.join(body, s3d.at(rim, y=back, rx=90))


def turned_stem(rod_d, shoulder_d, radius, front, tip, rod_length):
    rr = rod_d / 2
    sr = shoulder_d / 2
    tr = tip - rod_length
    ar = rr + radius
    angle = 360 - math.degrees(math.acos((sr - ar) / radius))
    se = tr - radius * math.sqrt(1 - ((sr - ar) / radius) ** 2)
    p = s3d.poly(
        [
            (0, front),
            (sr + radius, front),
            s3d.arc(center=(sr + radius, front + radius), r=radius, start=270, end=180),
            (sr, se),
            s3d.arc(center=(ar, tr), r=radius, start=angle, end=180),
            (rr, tip),
            (0, tip),
        ]
    )
    return s3d.at(s3d.revolve("stem", p), rx=-90)


def slotted_mounting_plate(name, w=41.91, d=25.4, t=5.08, opening=9.86):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.cut(plate, s3d.extrude("square_opening", s3d.rect(opening, opening), t + 2, both=True))
    return plate


def left_side_bracket(name, w=25.4, d=25.4, h=19.05, bore_d=6.76):
    leg = 5.08
    upright = s3d.at(s3d.extrude("upright", s3d.rect(leg, d), h, both=True), x=w / 2 - leg / 2, y=0.5868)
    foot = s3d.at(s3d.extrude("foot", s3d.rect(w, leg), h, both=True), y=-9.57)
    b = s3d.join(upright, foot)
    s3d.hole(b, bore_d, depth=6.35, on=s3d.Frame((-2.54, -9.57, -1.24), normal=(0, -0.98, 0.17)))
    return b
