import math
import sand3d as s3d


def roller_coater():
    root = part_1_4_al_base_1_body()
    pivot_arm_assembly = crank_arm(root, "pivot_arm_assembly", x=23.78, y=-38.08, z=177.77, rx=90, ry=0.38)
    wet_roller_assembly = wet_roller(root, "wet_roller_assembly", x=23.78, y=0.02, z=50.77, rx=-90)
    feed_roller_assembly = roller_assembly(root, "feed_roller_assembly", x=-71.47, y=-12.68, z=53.95, rx=90)
    arm_roller_assembly = roller_assembly(
        pivot_arm_assembly.pivot_arm, "arm_roller_assembly", x=74.8, y=-92.07, z=-32.05, rz=-48.76
    )
    return s3d.assembly(
        "roller_coater", root, pivot_arm_assembly, wet_roller_assembly, feed_roller_assembly, arm_roller_assembly
    )


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    arm = s3d.at(pivot_arm_assembly_body(name), on=frame)
    s3d.joint(f"{name}_spin", arm, frame, kind="continuous")
    return s3d.assembly(name, arm, pivot_arm=arm)


def wet_roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(wet_roller_assembly_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def roller_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(roller_assembly_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_1_4_al_base_1_body():
    a = s3d.transform(roller_support_bracket("roller_support_bracket"), x=-22.25, y=-41.25, z=115.86)
    b = s3d.transform(quarter_twenty_bolt("quarter_twenty_bolt_1"), x=23.78, y=-3.15, z=130.15)
    c = s3d.transform(quarter_twenty_bolt("quarter_twenty_bolt_2"), x=23.78, y=-3.15, z=50.77)
    d = s3d.transform(nylon_bushing("nylon_bushing_1"), x=23.78, y=0.02, z=130.15)
    e = s3d.transform(mounting_base("mounting_base"), x=-22.25, y=0.02, z=38.07, rx=-90)
    f = s3d.transform(quarter_twenty_bolt("quarter_twenty_bolt_3"), x=23.78, y=-3.15, z=177.77)
    g = s3d.transform(pivot_arm("pivot_arm_2"), x=115.54, y=33.12, z=201.95, ry=-32.73)
    h = s3d.transform(nylon_bushing("nylon_bushing_2"), x=23.78, y=0.02, z=50.77)
    i = s3d.transform(back_plate("back_plate"), x=-11.94, y=41.3, z=143.48)
    j = s3d.transform(quarter_twenty_bolt("quarter_twenty_bolt_4"), x=-71.47, y=-3.15, z=53.95)
    k = s3d.transform(nylon_bushing("nylon_bushing_3"), x=-71.47, y=0.02, z=53.95)
    return s3d.group("part_1_4_al_base_1_body", a, b, c, d, e, f, g, h, i, j, k)


def pivot_arm_assembly_body(name):
    a = s3d.transform(pivot_arm(name + "_pivot_arm"), x=37.4, y=-26.35, z=-3.17, rx=-90)
    b = s3d.transform(nylon_bearing_sleeve(name + "_nylon_bearing_sleeve_1"), z=-39.19, rx=90)
    c = s3d.transform(roller_axle(name + "_roller_axle"), x=74.8, y=-92.07, z=-38.1, rx=90)
    d = s3d.transform(nylon_bearing_sleeve(name + "_nylon_bearing_sleeve_2"), x=74.8, y=-92.07, z=-39.19, rx=90)
    return s3d.group(name, a, b, c, d)


def wet_roller_assembly_body(name):
    p = s3d.transform(part_4_wet_roller(name + "_piece"), z=-6.35, rx=90)
    return s3d.group(name, p)


def roller_assembly_body(name):
    p = s3d.transform(feed_roller(name + "_piece"), z=-6.35, rx=-90)
    return s3d.group(name, p)


def roller_support_bracket(
    name,
    w=130.18,
    t=6.35,
    h=161.93,
    crown_d=38.1,
    window_d=12.7,
    right_x=46.04,
    left_hole_x=-49.21,
    upper_hole_z=14.29,
    lower_hole_z=-65.09,
    left_hole_z=-61.91,
    window_left=-19.27,
    window_right=20.64,
    window_bottom=-39.69,
    window_top=10,
):
    radius = crown_d / 2
    crown_z = h / 2 - radius
    slope = math.degrees(math.atan2(window_top - window_bottom, window_right - window_left))
    angle = 180 - slope
    outline = s3d.poly(
        [
            (w / 2, -h / 2),
            (w / 2, crown_z),
            s3d.arc(center=(right_x, crown_z), r=radius, start=0, end=angle),
            (-w / 2, window_bottom - window_d / 2),
            (-w / 2, -h / 2),
            (-window_d, -h / 2),
            (-window_d, -h / 2 + t),
            (window_d, -h / 2 + t),
            (window_d, -h / 2),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = window_cut(plate, window_left, window_right, window_bottom, window_top, window_d, angle)
    plate = mounting_bores(plate, t, right_x, crown_z, upper_hole_z, lower_hole_z, left_hole_x, left_hole_z)
    return s3d.at(plate, rx=90)


def window_cut(plate, left, right, bottom, top, diameter, angle):
    r = diameter / 2
    profile = s3d.poly(
        [
            (right + r, bottom),
            (right + r, top),
            s3d.arc(center=(right, top), r=r, start=0, end=angle),
            s3d.arc(center=(left, bottom), r=r, start=angle, end=270),
            (right, bottom - r),
            s3d.arc(center=(right, bottom), r=r, start=270, end=360),
        ]
    )
    return s3d.pocket(plate, profile, on=plate.face("top"))


def mounting_bores(plate, diameter, x, top, middle, bottom, left, left_z):
    face = plate.face("top")
    s3d.hole(plate, diameter, on=face.move(x=x, y=top))
    s3d.hole(plate, diameter, on=face.move(x=x, y=middle))
    s3d.hole(plate, diameter, on=face.move(x=x, y=bottom))
    return s3d.hole(plate, diameter, on=face.move(x=left, y=left_z))


def quarter_twenty_bolt(name, shaft_d=6.35, shaft_l=88.9, head_r=5.56, head_t=6.35):
    a = s3d.at(s3d.extrude("shank", s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=3.17)
    b = s3d.at(s3d.extrude("head", s3d.polygon(6, 2 * head_r), head_t, both=True), rx=90, y=-44.45)
    return s3d.join(a, b)


def pivot_arm(
    name,
    w=100.2,
    t=6.35,
    h=156.85,
    boss_d=25.4,
    waist_d=76.2,
    upper_pitch=39.37,
    waist_x=-30.27,
    waist_z=-44.28,
    web_angle=30,
    lower_angle=26.565,
    middle_x=9.86,
    middle_z=-11.68,
):
    r = boss_d / 2
    a = (-w / 2 + r, h / 2 - r)
    b = (a[0], a[1] - upper_pitch)
    c = (-a[0], -a[1])
    d = (waist_x, waist_z)
    theta = tangent_angle(b, d, r + waist_d / 2, False)
    phi = tangent_angle(c, d, r + waist_d / 2, True)
    start = radial(a, r, web_angle)
    end = radial(c, r, lower_angle)
    m1 = -1 / math.tan(math.radians(web_angle))
    m2 = -1 / math.tan(math.radians(lower_angle))
    x = (end[1] - start[1] + m1 * start[0] - m2 * end[0]) / (m1 - m2)
    corner = (x, start[1] + m1 * (x - start[0]))
    outline = s3d.poly(
        [
            start,
            s3d.arc(center=a, r=r, start=web_angle, end=180),
            (b[0] - r, b[1]),
            s3d.arc(center=b, r=r, start=180, end=theta),
            radial(d, waist_d / 2, theta - 180),
            s3d.arc(center=d, r=waist_d / 2, start=theta - 180, end=phi - 180),
            radial(c, r, phi),
            s3d.arc(center=c, r=r, start=phi, end=360 + lower_angle),
            corner,
        ]
    )
    arm = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    for point in (a, b, c, (middle_x, middle_z)):
        drill(arm, t, point)
    return arm


def radial(center, r, angle):
    return (center[0] + r * math.cos(math.radians(angle)), center[1] + r * math.sin(math.radians(angle)))


def tangent_angle(p, q, separation, positive):
    dx = q[0] - p[0]
    dz = q[1] - p[1]
    base = math.atan2(dz, dx)
    delta = math.acos(separation / math.hypot(dx, dz))
    return math.degrees(base + delta if positive else base - delta) % 360


def drill(arm, d, point):
    return s3d.hole(arm, d, on=s3d.Frame((point[0], 0, point[1]), normal=(0, 1, 0)))


def nylon_bushing(name):
    ob = s3d.extrude(name, s3d.circle(19.05), 76.2, both=True)
    s3d.hole(ob, 6.35)
    return s3d.at(ob, rx=90)


def mounting_base(name, w=355.6, t=6.35, h=139.7):
    side = 127
    shoulder = 63.5
    neck = 12.7
    low = 38.1
    high = 44.45
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    outline = [
        (-side, -low),
        (-side, low),
        (-shoulder, low),
        (-shoulder, high),
        (shoulder, high),
        (shoulder, low),
        (side, low),
        (side, -low),
        (shoulder, -low),
        (shoulder, -high),
        (neck, -high),
        (neck, -low),
        (-neck, -low),
        (-neck, -high),
        (-shoulder, -high),
        (-shoulder, -low),
    ]
    tool = s3d.at(s3d.extrude("opening", s3d.poly(outline), t * 2, both=True), rx=90)
    return s3d.cut(plate, tool)


def nylon_bearing_sleeve(name, length=65.68, outer_d=19.05, bore_d=6.35, land_d=17.5, land_len=1.09):
    core_len = length - 2 * land_len
    core = s3d.extrude(name, s3d.circle(outer_d), core_len, both=True)
    end = s3d.at(s3d.extrude("end_land", s3d.circle(land_d), land_len, both=True), z=length / 2 - land_len / 2)
    other = s3d.transform(s3d.copy(end), mirror="z")
    s3d.join(core, end, other)
    s3d.hole(core, bore_d)
    return s3d.at(core, rx=90)


def feed_roller(name, bore_d=19.05, shaft_d=31.75, shaft_len=12.7, roller_d=63.5, roller_len=49.21):
    body = s3d.at(s3d.extrude(name, s3d.circle(roller_d), roller_len, both=True), rx=90, y=6.35)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_len, both=True), rx=90, y=-24.61)
    s3d.join(body, shaft)
    s3d.hole(body, bore_d, on=s3d.Frame((0, 30.955, 0), normal=(0, -1, 0)))
    return body


def roller_axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 76.2, both=True), rx=90)


def part_4_wet_roller(name, diameter=101.6, width=61.91, bore_d=19.05, shaft_d=31.75, shaft_len=12.7, hub_len=49.21):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), hub_len, both=True), y=6.35, rx=90)
    shaft = s3d.at(
        s3d.extrude(name + "_shaft", s3d.circle(shaft_d), shaft_len, both=True), y=-(width - shaft_len) / 2, rx=90
    )
    s3d.join(body, shaft)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "-Y"))
    return body


def back_plate(name, w=182.56, t=6.35, h=217.17):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    tool = s3d.extrude("slot_cut", s3d.slot(25, 7), t + 2, both=True)
    frames = [
        s3d.Frame((x, 0, z), normal=(0, -1, 0), up=(0, 0, 1)) for x, z in [(-20, 80), (12, 86), (-12, 38), (20, 44)]
    ]
    s3d.cut(plate, s3d.at(tool, on=frames))
    s3d.hole(
        plate,
        6,
        on=[
            s3d.Frame((x, -3.175, z), normal=(0, -1, 0), up=(0, 0, 1))
            for x, z in [(-60, -90), (35, -95), (35, 0), (35, 45)]
        ],
    )
    return plate
