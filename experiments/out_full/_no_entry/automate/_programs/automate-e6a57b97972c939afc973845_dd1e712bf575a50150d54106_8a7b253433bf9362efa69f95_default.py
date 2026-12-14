import math
import sand3d as s3d


def pivoting_mount():
    part_f = part_f_body()
    rotary_adjuster = adjuster(part_f, "rotary_adjuster", x=-5.98, y=5.05, z=29.99)
    return s3d.assembly("pivoting_mount", part_f, rotary_adjuster)


def adjuster(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotary_adjuster = s3d.at(rotary_adjuster_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotary_adjuster, frame, kind="continuous")
    return rotary_adjuster


def part_f_body():
    split_retaining_ring_piece = s3d.transform(
        split_retaining_ring("part_f_body_split_retaining_ring"), x=-5.98, y=5.48, z=34.99, rx=-90
    )
    small_flanged_bushing_piece = s3d.transform(
        small_flanged_bushing("part_f_body_small_flanged_bushing"), x=32.52, y=5.05, z=64.99, rz=180
    )
    large_flanged_bushing_piece = s3d.transform(
        large_flanged_bushing("part_f_body_large_flanged_bushing"), x=-5.98, y=50.05, z=64.99, rz=-90
    )
    locating_pin_1 = s3d.transform(locating_pin("part_f_body_locating_pin_1"), x=-25.98, y=5.05, z=97.49, ry=90)
    rotary_bearing_housing_piece = s3d.transform(
        rotary_bearing_housing("part_f_body_rotary_bearing_housing"), x=-5.98, y=5.05, z=59.99
    )
    support_bracket_piece = s3d.transform(
        support_bracket("part_f_body_support_bracket"), x=-5.98, y=-12.45, z=74.99, ry=90, rz=90
    )
    locating_pin_2 = s3d.transform(locating_pin("part_f_body_locating_pin_2"), x=14.02, y=5.05, z=97.49, ry=90)
    short_shoulder_pin_1 = s3d.transform(
        short_shoulder_pin("part_f_body_short_shoulder_pin_1"), x=-40.48, y=47.55, z=101.99, rz=-90
    )
    flanged_spindle_piece = s3d.transform(
        flanged_spindle("part_f_body_flanged_spindle"), x=32.52, y=5.05, z=64.99, rz=180
    )
    mounting_flange_shaft_piece = s3d.transform(
        mounting_flange_shaft("part_f_body_mounting_flange_shaft"), x=-5.98, y=5.05, z=70.63, ry=90, rz=90
    )
    long_shoulder_pin_1 = s3d.transform(
        long_shoulder_pin("part_f_body_long_shoulder_pin_1"), x=-5.98, y=25.05, z=100.99, ry=90
    )
    angled_mounting_plate_piece = s3d.transform(
        angled_mounting_plate("part_f_body_angled_mounting_plate"), x=-5.98, y=47.55, z=77.49, ry=90, rz=180
    )
    locating_pin_3 = s3d.transform(locating_pin("part_f_body_locating_pin_3"), x=26.52, y=45.05, z=89.99, rz=90)
    long_shoulder_pin_2 = s3d.transform(
        long_shoulder_pin("part_f_body_long_shoulder_pin_2"), x=-5.98, y=-14.95, z=100.99, ry=90
    )
    locating_pin_4 = s3d.transform(locating_pin("part_f_body_locating_pin_4"), x=-38.48, y=45.05, z=89.99, rz=90)
    short_shoulder_pin_2 = s3d.transform(
        short_shoulder_pin("part_f_body_short_shoulder_pin_2"), x=28.52, y=47.55, z=101.99, rz=-90
    )
    return s3d.group(
        "part_f_body",
        split_retaining_ring_piece,
        small_flanged_bushing_piece,
        large_flanged_bushing_piece,
        locating_pin_1,
        rotary_bearing_housing_piece,
        support_bracket_piece,
        locating_pin_2,
        short_shoulder_pin_1,
        flanged_spindle_piece,
        mounting_flange_shaft_piece,
        long_shoulder_pin_1,
        angled_mounting_plate_piece,
        locating_pin_3,
        long_shoulder_pin_2,
        locating_pin_4,
        short_shoulder_pin_2,
    )


def rotary_adjuster_body(name):
    piece = s3d.transform(adjustment_knob_shaft(f"{name}_piece"), z=9, ry=90)
    return s3d.group(name, piece)


def split_retaining_ring(name, outer_d=30, inner_d=10, width=10):
    ring = s3d.extrude(name, s3d.circle(outer_d), width, both=True)
    ring = open_bore(ring, inner_d, outer_d, width)
    rim_drop = math.sqrt((outer_d / 2) ** 2 - (inner_d / 2) ** 2)
    return s3d.at(ring, rx=90, z=(rim_drop - outer_d / 2) / 2)


def open_bore(ob, diameter, outer_d, width):
    ob = s3d.hole(ob, diameter)
    tool = s3d.extrude("split", s3d.rect(diameter, outer_d / 2), width * 2, both=True)
    tool = s3d.at(tool, y=-outer_d / 4)
    return s3d.cut(ob, tool)


def small_flanged_bushing(name, length=12, flange_d=20, bore_d=6, shaft_d=10):
    half = length / 2
    flange_length = 2
    chamfer_length = 1
    end_d = bore_d + 2 * chamfer_length
    flange_end = -half + flange_length
    shaft_end = half - chamfer_length
    profile = [
        (bore_d / 2, -half),
        (end_d / 2, -half),
        (bore_d / 2, -half + chamfer_length),
        (bore_d / 2, half),
        (shaft_d / 2 - chamfer_length, half),
        (shaft_d / 2, shaft_end),
        (shaft_d / 2, flange_end),
        (flange_d / 2, flange_end),
        (flange_d / 2, -half),
    ]
    return s3d.at(s3d.revolve(name, profile), ry=90)


def large_flanged_bushing(name, length=25, flange_d=24, shaft_d=15, bore_d=6, flange_length=5, bevel=1):
    left = -length / 2
    shoulder = left + flange_length
    right = length / 2
    rim = flange_d / 2
    shaft = shaft_d / 2
    outline = s3d.poly(
        [
            (0, left),
            (rim - bevel, left),
            (rim, left + bevel),
            (rim, shoulder - bevel),
            (rim - bevel, shoulder),
            (shaft, shoulder),
            (shaft, right - bevel),
            (shaft - bevel, right),
            (0, right),
        ]
    )
    body = s3d.revolve(name, outline)
    body = entry_bore(body, bore_d, bevel)
    return s3d.at(body, ry=90)


def entry_bore(body, diameter, bevel):
    return s3d.hole(body, diameter, on=body.face("bottom"), csk=(diameter + 2 * bevel, 90))


def locating_pin(name, length=25, shaft_d=5, tip_d=3):
    chamfer_l = (length - 23) / 2
    shaft_l = length - 2 * chamfer_l
    shaft = s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, ry=90)
    tip = s3d.cone("tip", shaft_d, chamfer_l, d2=tip_d)
    tip = s3d.at(tip, z=-chamfer_l / 2, ry=90, x=shaft_l / 2)
    other = s3d.transform(s3d.copy(tip), mirror="x")
    s3d.join(shaft, tip, other)
    return shaft


def rotary_bearing_housing(
    name, d=60, h=40, bore_d=22, shaft_d=36, hole_d=6, flange_h=30, bevel=2, drill_depth=12.15, drill_angle=118
):
    low = -h / 2
    shoulder = low + h - flange_h
    high = h / 2
    profile = s3d.poly(
        [
            (0, low),
            (shaft_d / 2 - bevel, low),
            (shaft_d / 2, low + bevel),
            (shaft_d / 2, shoulder),
            (d / 2 - bevel, shoulder),
            (d / 2, shoulder + bevel),
            (d / 2, high - bevel),
            (d / 2 - bevel, high),
            (0, high),
        ]
    )
    body = s3d.revolve(name, profile)
    s3d.hole(body, bore_d)
    radial_drilling(body, d / 2, (shoulder + high) / 2, hole_d, drill_depth, drill_angle)
    return body


def radial_drilling(body, radius, z, diameter, depth, angle):
    frames = s3d.ring(4, radius, on=s3d.Frame((0, 0, z))).turn(ry=90)
    s3d.hole(body, diameter, on=frames, depth=depth)
    point_h = diameter / 2 / math.tan(math.radians(angle / 2))
    point = s3d.cone("drill_point", diameter, point_h)
    point = s3d.at(point, on=frames, z=-depth, ry=180)
    s3d.cut(body, point)


def support_bracket(
    name,
    length=150,
    width=85,
    height=100,
    base_t=30,
    wall=5,
    web_t=30,
    web_x=-20,
    bore_d=22,
    recess_d=60,
    bore_z=17.5,
    drill_depth=21,
):
    floor = -height / 2 + base_t
    part = s3d.at(s3d.box(name, length, width, base_t), z=-height / 2)
    web = s3d.at(s3d.box("web", web_t, width, height - base_t), x=web_x, z=floor)
    part = s3d.join(part, web)
    part = add_ribs(part, length, width, height, wall, web_x, web_t, floor, bore_z)
    part = central_bore(part, web_x, web_t, bore_d, recess_d, bore_z)
    part = top_drillings(part, width, height, wall, web_x, drill_depth)
    return cross_drillings(part, web_x, web_t, wall, bore_z)


def add_ribs(part, length, width, height, wall, web_x, web_t, floor, bore_z):
    rear = web_x - web_t / 2
    front = web_x + web_t / 2
    profile = s3d.poly([(-length / 2, floor), (rear, height / 2), (front, height / 2), (front, floor)])
    rib = s3d.at(s3d.extrude("rear_rib", profile, wall, both=True), rx=90, y=(width - wall) / 2)
    part = s3d.join(part, rib, s3d.transform(s3d.copy(rib), mirror="y"))
    high_profile = s3d.poly(
        [(front, floor), (front, height / 2 - wall * 2), (wall * 5, height * 0.28), (wall * 7, floor)], fillet=wall
    )
    high = s3d.at(s3d.extrude("high_rib", high_profile, wall, both=True), rx=90, y=-(width - wall) / 2)
    low_profile = s3d.poly([(front, floor), (front, wall * 4), (wall * 7, floor)], fillet=wall / 2)
    low = s3d.at(s3d.extrude("low_rib", low_profile, wall, both=True), rx=90, y=(width - wall) / 2)
    part = s3d.join(part, high, low)
    return s3d.hole(part, wall * 2, on=s3d.Frame((wall * 2, -width / 2, bore_z), normal=(0, -1, 0)), depth=wall)


def central_bore(part, web_x, web_t, bore_d, recess_d, bore_z):
    part = s3d.hole(part, bore_d, on=s3d.Frame((web_x + web_t / 2, 0, bore_z), normal=(1, 0, 0)), depth=web_t)
    return s3d.hole(part, recess_d, on=s3d.Frame((web_x - web_t / 2, 0, bore_z), normal=(-1, 0, 0)), depth=web_t / 3)


def top_drillings(part, width, height, wall, web_x, depth):
    small = s3d.Frame((web_x + wall * 1.4, 0, height / 2))
    part = s3d.hole(part, wall, on=s3d.grid(1, 2, 0, width - wall * 4, on=small), depth=depth)
    large = s3d.Frame((web_x - wall * 1.4, 0, height / 2))
    return s3d.hole(part, wall + 1, on=s3d.grid(1, 2, 0, width - wall * 3.2, on=large), depth=depth)


def cross_drillings(part, web_x, web_t, wall, bore_z):
    start = web_x - web_t / 2 + web_t / 3
    frame = s3d.Frame((start, 0, bore_z), normal=(-1, 0, 0))
    part = s3d.hole(part, wall, on=s3d.grid(2, 1, wall * 8, on=frame), depth=web_t / 2 - wall / 2)
    return s3d.hole(
        part, wall + 1, on=s3d.Frame((start, 0, bore_z + wall * 4), normal=(-1, 0, 0)), depth=web_t / 2 - wall / 2
    )


def adjustment_knob_shaft(name, collar_d=20, shaft_d=10, collar_len=9, shaft_len=27):
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_len, both=True), ry=90, x=13.5)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_len, both=True), ry=90, x=-4.5)
    right_tip = s3d.at(s3d.cone("right_chamfer", collar_d, 1, d2=collar_d - 2), ry=90, x=18)
    left_tip = s3d.at(s3d.cone("left_chamfer", shaft_d, 1, d2=shaft_d - 2), ry=-90, x=-18)
    result = s3d.join(collar, shaft, right_tip, left_tip)
    return result


def short_shoulder_pin(name, shaft_d=6, shaft_l=14, head_d=10, head_l=4):
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l - 1), x=-5, ry=90)
    head = s3d.at(s3d.cylinder("head", head_d, head_l), x=-9, ry=90)
    tip = s3d.at(s3d.cone("tip_chamfer", shaft_d, 2, d2=shaft_d - 2), x=8, ry=90)
    back = s3d.at(s3d.cone("head_chamfer", head_d - 2, 1, d2=head_d), x=-10, ry=90)
    s3d.join(head, shaft, tip, back)
    return head


def flanged_spindle(name, shaft_d=24, small_d=6, flange_d=24, shaft_len=8, small_len=20):
    r = flange_d / 2
    profile = [
        (0, -16),
        (r - 1, -16),
        (r, -15),
        (r, -7),
        (r - 1, -6),
        (small_d / 2 + 1, -6),
        (small_d / 2, -5),
        (small_d / 2, 15),
        (small_d / 2 - 1, 16),
        (0, 16),
    ]
    ob = s3d.revolve(name, profile)
    return s3d.at(ob, ry=90)


def mounting_flange_shaft(
    name,
    flange_d=60,
    flange_t=10,
    shaft_d=22,
    shaft_l=59,
    bore_d=10,
    hole_d=5,
    bolt_pitch=40,
    groove_r=30,
    groove_ring_d=80.09,
    groove_pitch=18,
    chamfer=1,
):
    front = -shaft_l / 2 + 0.14
    end = front + shaft_l
    radius = shaft_d / 2
    major = groove_ring_d / 2
    half_width = math.sqrt(groove_r**2 - (major - radius) ** 2)
    angle = math.degrees(math.acos((major - radius) / groove_r))
    center = end - flange_t - groove_pitch
    outline = [
        (0, front),
        (radius + chamfer, front),
        (radius, front + chamfer),
        (radius, center - half_width),
        s3d.arc(center=(major, center), r=groove_r, start=180 + angle, end=180 - angle),
        (radius, center + groove_pitch - half_width),
        s3d.arc(center=(major, center + groove_pitch), r=groove_r, start=180 + angle, end=180 - angle),
        (radius, end - chamfer),
        (radius - chamfer, end),
        (0, end),
    ]
    shaft = s3d.at(s3d.revolve(name, s3d.poly(outline)), ry=90)
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True), ry=90, x=front - flange_t / 2)
    part = s3d.join(shaft, flange)
    flange_holes(part, front, bolt_pitch, hole_d, hole_d + chamfer)
    blind_bore(part, end, bore_d, flange_t * 2)
    return part


def flange_holes(part, front, pitch, small_d, large_d):
    frame = s3d.Frame((front, 0, 0), normal=(1, 0, 0))
    s3d.hole(part, small_d, on=s3d.grid(2, 1, pitch, on=frame))
    s3d.hole(part, large_d, on=s3d.grid(1, 2, 0, pitch, on=frame))


def blind_bore(part, end, diameter, depth):
    s3d.hole(part, diameter, depth=depth, on=s3d.Frame((end, 0, 0), normal=(1, 0, 0)))
    point_length = diameter / 2 / math.tan(math.radians(118 / 2))
    point = s3d.at(s3d.cone("drill_point", diameter, point_length), ry=-90, x=end - depth)
    s3d.cut(part, point)


def long_shoulder_pin(name, length=28, shaft_d=6, shoulder_d=10, shoulder_len=4, chamfer_len=1):
    head_length = shoulder_len + chamfer_len
    shaft_length = length - head_length
    head = s3d.extrude(name, s3d.circle(shoulder_d), head_length, both=True)
    head = end_chamfer(head, chamfer_len, "bottom")
    head = s3d.at(head, x=(head_length - length) / 2, ry=90)
    stem = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    stem = end_chamfer(stem, chamfer_len, "top")
    stem = s3d.at(stem, x=head_length / 2, ry=90)
    return s3d.join(head, stem)


def end_chamfer(ob, size, end):
    return s3d.chamfer(ob, size, edges=end, angle=45)


def angled_mounting_plate(name, w=65, t=20, h=85):
    left = -w / 2
    bottom = -h / 2
    nose_x = 12.5
    tangent_x = nose_x + 10 * 2**0.5
    tangent_z = 10 * 2**0.5
    shoulder = -2.5
    outline = s3d.poly(
        [
            (left, bottom),
            (shoulder, bottom),
            (tangent_x, -tangent_z),
            (tangent_x, tangent_z),
            (shoulder, h / 2),
            (left, h / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    lobe = s3d.at(s3d.extrude("nose", s3d.circle(40), t, both=True), x=nose_x, rx=90)
    s3d.join(plate, lobe)
    s3d.hole(plate, 5, on=s3d.Frame((-12.5, 0, -32.5), normal=(0, 1, 0)))
    s3d.hole(plate, 5, on=s3d.Frame((-12.5, 0, 32.5), normal=(0, 1, 0)))
    s3d.hole(plate, 15, on=s3d.Frame((nose_x, 0, 0), normal=(0, 1, 0)))
    s3d.hole(plate, 6, depth=15, on=s3d.Frame((-24.5, 2.5, 34.5), normal=(0, 1, 0)))
    s3d.hole(plate, 6, depth=15, on=s3d.Frame((-24.5, 2.5, -34.5), normal=(0, 1, 0)))
    s3d.hole(plate, 10, depth=5, on=s3d.Frame((-24.5, -7.5, 34.5), normal=(0, 1, 0)))
    s3d.hole(plate, 10, depth=5, on=s3d.Frame((-24.5, -7.5, -34.5), normal=(0, 1, 0)))
    return plate
