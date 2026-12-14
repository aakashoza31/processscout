import math
import sand3d as s3d


def splined_gear_mechanism():
    left_support = left_support_body()
    part_e_body = ratchet_wheel(left_support, "part_e_body", x=0.5, y=13, z=9.8, rx=-90, ry=-67.59, rz=90)
    right_support = support(left_support, "right_support", x=-5.5, y=13, z=9.8, ry=-90)
    part_f_body = drive_gear(left_support, "part_f_body", x=0.5, y=13, z=9.8, rx=90, ry=-19.98, rz=90)
    part_c_body = idler_shaft(right_support, "part_c_body", x=8.39, y=0.84, z=2)
    part_d_body = roller(part_c_body, "part_d_body", z=-3, rz=120.09)
    return s3d.assembly(
        "splined_gear_mechanism", left_support, part_e_body, right_support, part_f_body, part_c_body, part_d_body
    )


def ratchet_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_e_body_fn(f"{name}_part_e_body"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(right_support_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def drive_gear(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_f_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def idler_shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_c_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_d_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def left_support_body():
    plate = s3d.transform(side_plate("side_plate_1"), x=-4.97, y=-14.81, z=8.92, rz=180)
    shaft = s3d.transform(rod("drive_shaft", 3, 16), x=0.5, y=13, z=9.8)
    return s3d.group("left_support", plate, shaft)


def part_e_body_fn(name):
    piece = s3d.transform(part_e(f"{name}_piece"), z=2.5, ry=90, rz=90)
    return s3d.group(name, piece)


def right_support_body(name):
    piece = s3d.transform(side_plate(f"{name}_piece"), x=2.9, z=1, ry=90)
    return s3d.group(name, piece)


def part_f_body(name):
    piece = s3d.transform(part_f(f"{name}_piece"), y=0.38, z=2.5, ry=-90, rz=-90)
    return s3d.group(name, piece)


def part_c_body(name):
    piece = s3d.transform(rod(f"{name}_piece", 2, 16), z=-8, ry=90)
    return s3d.group(name, piece)


def part_d_body(name):
    piece = s3d.transform(part_d(f"{name}_piece"), x=0.02, y=0.03, z=-5, ry=90, rz=-90)
    return s3d.group(name, piece)


def side_plate(
    name,
    thickness=4,
    width=12.04,
    height=17.85,
    upper_d=6.87,
    upper_y=0.84,
    lower_z=-2.9,
    relief_d=10,
    right_y=9.02,
    right_z=3.43,
    left_y=-7.58,
    left_z=5.1,
    small_bore=2,
    large_bore=3,
    web=1,
):
    upper_z = height / 2 - upper_d / 2
    lower = (0, lower_z)
    upper = (upper_y, upper_z)
    right = (right_y, right_z)
    left = (left_y, left_z)
    a = direction(lower, left)
    b = direction(lower, right)
    c = direction(upper, right)
    d = direction(upper, left) + 360
    outline = s3d.poly(
        [
            s3d.arc(center=lower, r=width / 2, start=a, end=b + 360),
            s3d.arc(center=right, r=relief_d / 2, start=b + 180, end=c + 180),
            s3d.arc(center=upper, r=upper_d / 2, start=c, end=d),
            s3d.arc(center=left, r=relief_d / 2, start=d - 180, end=a - 180),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = blind_bore(plate, small_bore, thickness, web, upper_y, upper_z)
    plate = blind_bore(plate, large_bore, thickness, web, 0, lower_z)
    return s3d.at(plate, rx=90, rz=90)


def direction(origin, target):
    return math.degrees(math.atan2(target[1] - origin[1], target[0] - origin[0]))


def blind_bore(plate, diameter, thickness, web, y, z):
    return s3d.hole(plate, diameter, on=s3d.Frame((y, z, thickness / 2)), depth=thickness - web)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def part_d(
    name,
    length=10,
    core_d=4.83,
    bore_d=2,
    lobe_d=1,
    outside_r=3.35,
    tooth_width=1.2,
    tooth_depth=1.4,
    flank_angle=10,
    pitch=51,
):
    core = s3d.extrude(name, s3d.circle(core_d), length, both=True)
    core = add_teeth(core, length, outside_r, tooth_width, tooth_depth, lobe_d / 2, flank_angle, pitch)
    core = s3d.hole(core, bore_d)
    return s3d.at(core, ry=90)


def add_teeth(ob, length, r, width, depth, rounding, angle, pitch):
    top = width - rounding / 2
    low = top - width
    profile = s3d.poly(
        [(r - depth, low), (r, low + depth * math.tan(math.radians(angle))), (r, top), (r - depth, top)],
        fillet=rounding,
    )
    tooth = s3d.extrude("tooth", profile, length, both=True)
    return s3d.join(ob, s3d.at(tooth, on=s3d.ring(7, 0, start=90, angle=6 * pitch)))


def part_e(name, thickness=5, root_d=10, bore_d=3, teeth=10, tip_radius=6.05, corner_r=0.5, phase=12):
    wheel = s3d.extrude(name, s3d.circle(root_d), thickness, both=True)
    wheel = part_e_add_teeth(wheel, thickness, root_d / 2, tip_radius, corner_r, teeth, phase)
    wheel = s3d.hole(wheel, bore_d)
    return s3d.at(wheel, ry=90)


def part_e_add_teeth(wheel, thickness, root_r, tip_r, corner_r, count, phase):
    profile = s3d.poly(
        [
            (root_r - corner_r, -2.5 * corner_r),
            (tip_r, -1.5 * corner_r),
            (tip_r, 1.5 * corner_r),
            (root_r - corner_r, 2.5 * corner_r),
        ],
        fillet=corner_r,
    )
    tooth = s3d.extrude("tooth", profile, thickness, both=True)
    return s3d.join(wheel, s3d.at(tooth, on=s3d.ring(count, 0, start=phase)))


def part_f(name, thickness=5, outer_d=10.51, bore_d=3, axis_z=-0.38, crown_radius=0.5):
    r = outer_d / 2
    outline = crown_outline(r, axis_z, crown_radius)
    wheel = s3d.extrude(name, outline, thickness, both=True)
    wheel = s3d.hole(wheel, bore_d, on=(0, axis_z))
    return s3d.at(wheel, rx=90, rz=90)


def crown_outline(r, z, blend):
    a = 130
    b = 40
    left = (r * math.cos(math.radians(a)), z + r * math.sin(math.radians(a)))
    return s3d.poly(
        [
            left,
            s3d.arc(center=(0, z), r=r, start=a, end=360 + b),
            (r * 0.71, z + r * 0.64),
            (r * 0.56, z + r * 0.77),
            (r * 0.55, z + r * 0.97),
            s3d.arc(center=(2.39, 4.57), r=blend, start=0, end=70),
            (2.04 + blend * math.cos(math.radians(70)), 4.73 + blend * math.sin(math.radians(70))),
            s3d.arc(center=(2.04, 4.73), r=blend, start=70, end=140),
            (1.02, 4.51),
            (0, 4.59),
            (-1.36 + blend * math.cos(math.radians(40)), 4.95 + blend * math.sin(math.radians(40))),
            s3d.arc(center=(-1.36, 4.95), r=blend, start=40, end=110),
            (-1.84, 5.06),
            (-2.10, 4.16),
            (-3, 3.64),
        ]
    )
