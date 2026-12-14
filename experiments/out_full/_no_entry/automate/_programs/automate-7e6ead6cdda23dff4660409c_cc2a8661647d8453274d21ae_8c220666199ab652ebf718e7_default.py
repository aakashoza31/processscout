import math
import sand3d as s3d


def articulated_arm_linkage():
    main_arm_fork = main_arm_fork_body()
    small_arm_linkage = linkage(main_arm_fork, "small_arm_linkage", x=28.1, y=20, z=82.9, rx=-90)
    large_arm_pivot = arm_pivot_bracket(main_arm_fork, "large_arm_pivot", x=-76.59, y=25, z=99.94, rx=90)
    small_arm_pivot = link_pivot_bracket(small_arm_linkage, "small_arm_pivot", x=-104.69, y=17.04)
    return s3d.assembly("articulated_arm_linkage", main_arm_fork, small_arm_linkage, large_arm_pivot, small_arm_pivot)


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage_body = s3d.at(small_arm_linkage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage_body, frame, kind="continuous")
    return linkage_body


def arm_pivot_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_body = s3d.at(large_arm_pivot_body(name), on=frame)
    s3d.joint(f"{name}_spin", bracket_body, frame, kind="continuous")
    return bracket_body


def link_pivot_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_body = s3d.at(small_arm_pivot_body(name), on=frame)
    s3d.joint(f"{name}_spin", bracket_body, frame, kind="continuous")
    return bracket_body


def main_arm_fork_body():
    large_arm_pin_piece = large_arm_pin("large_arm_pin_piece")
    pivot_pin_piece = pivot_pin("pivot_pin_piece")
    large_arm_1 = large_arm("large_arm_1")
    large_arm_2 = large_arm("large_arm_2")
    s3d.transform(large_arm_pin_piece, x=-23.88, y=0, z=153.29)
    s3d.transform(pivot_pin_piece, x=28.1, y=0, z=82.9)
    s3d.transform(large_arm_1, x=1.74, y=-22.5, z=82.9)
    s3d.transform(large_arm_2, x=1.74, y=22.5, z=82.9)
    return s3d.group("main_arm_fork", large_arm_pin_piece, pivot_pin_piece, large_arm_1, large_arm_2)


def small_arm_linkage_body(name):
    small_arm_1 = small_arm(f"{name}_small_arm_1")
    small_arm_pin_piece = small_arm_pin(f"{name}_small_arm_pin")
    small_arm_2 = small_arm(f"{name}_small_arm_2")
    s3d.transform(small_arm_1, x=-46.09, y=24.18, z=-2.5, rx=90)
    s3d.transform(small_arm_pin_piece, x=-43.82, y=60.86, z=-20, rx=90)
    s3d.transform(small_arm_2, x=-46.09, y=24.18, z=-37.5, rx=90)
    return s3d.group(name, small_arm_1, small_arm_pin_piece, small_arm_2)


def large_arm_pivot_body(name):
    piece = large_arm_pivot_block(f"{name}_piece")
    s3d.transform(piece, z=25, rx=-90)
    return s3d.group(name, piece)


def small_arm_pivot_body(name):
    piece = small_arm_pivot_block(f"{name}_piece")
    s3d.transform(piece, z=-20, rx=90)
    return s3d.group(name, piece)


def large_arm_pin(name, length=50, diameter=15, pin_diameter=10, pin_length=5):
    barrel = s3d.extrude(name + "_barrel", s3d.circle(diameter), length - 2 * pin_length, both=True)
    barrel = s3d.at(barrel, rx=90)
    pins = pin_pair(name, pin_diameter, pin_length, length / 2 - pin_length / 2)
    s3d.join(barrel, pins)
    return barrel


def pin_pair(name, diameter, length, offset):
    pin = s3d.extrude(name + "_pin", s3d.circle(diameter), length, both=True)
    pin = s3d.at(pin, rx=90, y=offset)
    other = s3d.transform(s3d.copy(pin), mirror="y")
    s3d.join(pin, other)
    return pin


def small_arm_pivot_block(name, w=32.08, depth=40, h=32.08, boss_d=10, boss_length=5, groove_depth=10, edge_radius=2):
    core_depth = depth - 2 * boss_length
    body = rear_rounded_block(name, w, core_depth, h, edge_radius)
    body = vee_groove(body, h, core_depth, groove_depth)
    boss = s3d.at(s3d.cylinder("pivot", boss_d, boss_length), rx=90, y=-core_depth / 2)
    other_boss = s3d.transform(s3d.copy(boss), mirror="y")
    return s3d.join(body, boss, other_boss)


def vee_groove(body, h, length, depth):
    profile = s3d.poly([(-depth / 2, h / 2), (depth / 2, h / 2), (0, h / 2 - depth)])
    tool = s3d.at(s3d.extrude("vee", profile, length, both=True), rx=90)
    return s3d.cut(body, tool)


def rear_rounded_block(name, w, depth, h, r):
    x = w / 2
    y = depth / 2
    z = h / 2
    plan = s3d.poly(
        [
            (-x, -y),
            (x, -y),
            (x, y - r),
            s3d.arc(center=(x - r, y - r), r=r, start=0, end=90),
            (-x + r, y),
            s3d.arc(center=(-x + r, y - r), r=r, start=90, end=180),
        ]
    )
    body = s3d.extrude(name, plan, h, both=True)
    side = s3d.poly([(-y, -z), (y - r, -z), s3d.arc(center=(y - r, -z + r), r=r, start=270, end=360), (y, z), (-y, z)])
    limit = s3d.at(s3d.extrude("bottom_round", side, w, both=True), rx=90, rz=90)
    return s3d.intersect(body, limit)


def pivot_pin(name, body_d=15, body_l=30, shaft_d=10, shaft_l=10, pitch=40):
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l, both=True), rx=90)
    shafts = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), rx=90, on=s3d.grid(1, 2, 0, pitch))
    s3d.join(body, shafts)
    return body


def small_arm(
    name,
    width=142.19,
    thickness=5,
    height=98.36,
    end_d=25,
    head_d=50,
    relief_d=30,
    bore_d=10,
    left_z=7.14,
    low_x=2.27,
    head_z=24.18,
    relief_x=-8.07,
    relief_z=4.65,
):
    left = (-width / 2 + end_d / 2, left_z)
    low = (low_x, -height / 2 + end_d / 2)
    head = (width / 2 - head_d / 2, head_z)
    relief = (relief_x, relief_z)
    r = end_d / 2
    R = head_d / 2
    q = relief_d / 2
    lower_angle = math.degrees(math.atan2(low[1] - left[1], low[0] - left[0])) - 90
    head_angle = tangent_angle(low, head, r - R, -1)
    upper_angle = tangent_angle(relief, head, -q - R, 1)
    left_angle = tangent_angle(left, relief, r + q, 1)
    outline = s3d.poly(
        [
            circle_point(left, r, lower_angle),
            circle_point(low, r, lower_angle),
            s3d.arc(center=low, r=r, start=lower_angle, end=head_angle),
            circle_point(head, R, head_angle),
            s3d.arc(center=head, r=R, start=head_angle, end=upper_angle),
            circle_point(relief, q, upper_angle + 180),
            s3d.arc(center=relief, r=q, start=upper_angle + 180, end=left_angle + 180),
            circle_point(left, r, left_angle),
            s3d.arc(center=left, r=r, start=left_angle, end=lower_angle + 360),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    drill_bore(plate, bore_d, left)
    drill_bore(plate, bore_d, low)
    drill_bore(plate, bore_d, head)
    return plate


def tangent_angle(a, b, radial_difference, side):
    dx, dz = b[0] - a[0], b[1] - a[1]
    return math.degrees(math.atan2(dz, dx) + side * math.acos(radial_difference / math.hypot(dx, dz)))


def circle_point(center, radius, angle):
    return (center[0] + radius * math.cos(math.radians(angle)), center[1] + radius * math.sin(math.radians(angle)))


def drill_bore(plate, diameter, center):
    return s3d.hole(plate, diameter, on=s3d.Frame((center[0], 0, center[1]), normal=(0, 1, 0)))


def large_arm(name, w=181.66, t=5, h=165.78):
    profile = s3d.poly(
        [
            (-25.62, 82.89),
            (-18, 81),
            (-10, 74),
            (25, 39),
            (50, 14),
            (70, -18),
            (90.83, -60),
            (90.83, -70.39),
            (87, -79),
            (78.33, -82.89),
            (70, -80),
            (42, -54),
            (15, -27),
            (0, 0),
            (-18, 34),
            (-28, 39),
            (-38, 37),
            (-62, 12),
            (-70, 5),
            (-78.33, 4.54),
            (-87, 8),
            (-90.83, 17.04),
            (-88, 26),
            (-52, 63),
        ]
    )
    arm = s3d.extrude(name, profile, t, both=True)
    s3d.hole(arm, 10, on=[(-78.33, 17.04), (-25.62, 70.39), (78.33, -70.39), (26.36, 0)])
    s3d.hole(arm, 30, on=[(-32.23, 24.57)])
    return s3d.at(arm, rx=90)


def small_arm_pin(name, width=15, length=40, shoulder_d=15, end_d=10):
    shoulder_length = length - 2 * ((length - 30) / 2)
    end_length = (length - 30) / 2
    shoulder = s3d.at(s3d.extrude("shoulder", s3d.circle(shoulder_d), shoulder_length, both=True), rx=90)
    end_a = s3d.at(s3d.extrude("end_a", s3d.circle(end_d), end_length, both=True), rx=90, y=-(length - end_length) / 2)
    end_b = s3d.at(s3d.extrude("end_b", s3d.circle(end_d), end_length, both=True), rx=90, y=(length - end_length) / 2)
    return s3d.join(shoulder, end_a, end_b)


def large_arm_pivot_block(name, w=32.09, length=50.01, h=32.09):
    depth = length - 10
    body = s3d.extrude(name, s3d.rect(w, depth), h, both=True)
    cutter = s3d.extrude("relief", s3d.poly([(-5, -h / 2), (5, -h / 2), (0, -5)]), depth, both=True)
    cutter = s3d.at(cutter, rx=90)
    body = s3d.cut(body, cutter)
    boss = s3d.at(s3d.cylinder("boss", 10, 5), y=depth / 2 + 5, rx=90)
    other = s3d.transform(s3d.copy(boss), mirror="y")
    return s3d.join(body, boss, other)
