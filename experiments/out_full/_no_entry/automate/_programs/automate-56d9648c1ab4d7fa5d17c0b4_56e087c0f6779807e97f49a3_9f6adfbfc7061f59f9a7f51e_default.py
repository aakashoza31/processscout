import math
import sand3d as s3d


def lever_press():
    part_f = part_f_body()
    lever = crank_arm(part_f, "lever", x=71.46, y=1.95, z=339.12, rx=-90, ry=-48.41)
    return s3d.assembly("lever_press", part_f, lever)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever = s3d.at(lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lever, frame, kind="continuous")
    return lever


def part_f_body():
    right_side_cheek_piece = s3d.transform(right_side_cheek("right_side_cheek_piece"), x=-267.48, y=-96.79, z=111.81)
    base_plate_piece = s3d.transform(base_plate("base_plate_piece"), x=71.46, y=0.04, z=3.2)
    upright_support_1_piece = s3d.transform(
        upright_support("upright_support_1_piece"), x=71.46, y=-208.24, z=177.83, rz=90
    )
    upright_support_2_piece = s3d.transform(
        upright_support("upright_support_2_piece"), x=71.46, y=208.32, z=177.83, rz=-90
    )
    inclined_work_plate_piece = s3d.transform(
        inclined_work_plate("inclined_work_plate_piece"), x=-233.34, y=0.04, z=57.18
    )
    rear_brace_piece = s3d.transform(rear_brace("rear_brace_piece"), x=-299.25, y=0.04, z=141.32)
    left_side_cheek_piece = s3d.transform(left_side_cheek("left_side_cheek_piece"), x=-267.48, y=96.88, z=111.81)
    return s3d.group(
        "part_f_body",
        right_side_cheek_piece,
        base_plate_piece,
        upright_support_1_piece,
        upright_support_2_piece,
        inclined_work_plate_piece,
        rear_brace_piece,
        left_side_cheek_piece,
    )


def lever_body(name):
    pivot_rod_piece = s3d.transform(pivot_rod(f"{name}_pivot_rod"), ry=90)
    curved_lever_piece = s3d.transform(curved_lever(f"{name}_curved_lever"), x=-23.8, y=142.24, rx=-90, rz=90)
    return s3d.group(name, pivot_rod_piece, curved_lever_piece)


def pivot_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 342.9, both=True), ry=90)


def curved_lever(
    name,
    length=304.8,
    width=38.1,
    height=73,
    thickness=25.4,
    hole_d=7.62,
    outer_d=217.63,
    inner_d=208.96,
    root_d=10.16,
    outer_x=50.8,
    outer_z=72.31,
    inner_x=68.41,
    inner_z=95.49,
    root_x=42.03,
    root_z=-0.35,
    lean=20,
):
    bottom = -height / 2
    top = height / 2
    root_r = root_d / 2
    outer_r = outer_d / 2
    inner_r = inner_d / 2
    tip_z = outer_z - math.sqrt(outer_r**2 - (length / 2 - outer_x) ** 2)
    tip_angle = math.degrees(math.atan2(tip_z - outer_z, length / 2 - outer_x))
    inner_tip = math.degrees(math.atan2(tip_z - inner_z, length / 2 - inner_x))
    tangent_angle = math.degrees(math.atan2(root_z - inner_z, root_x - inner_x))
    root_start = 180 + lean
    root_start_x = root_x - root_r * math.cos(math.radians(lean))
    root_start_z = root_z - root_r * math.sin(math.radians(lean))
    cap_inner_z = top - thickness / 2 * math.sin(math.radians(lean))
    cap_inner_x = root_start_x + (cap_inner_z - root_start_z) * math.tan(math.radians(lean))
    cap_outer_x = cap_inner_x - thickness / 2 * math.cos(math.radians(lean))
    foot_x = cap_outer_x - (top - bottom - thickness) * math.tan(math.radians(lean))
    outline = s3d.poly(
        [
            (-length / 2, bottom + thickness),
            (-length / 2, bottom),
            (outer_x, outer_z - outer_r),
            s3d.arc(center=(outer_x, outer_z), r=outer_r, start=-90, end=tip_angle),
            s3d.arc(center=(inner_x, inner_z), r=inner_r, start=inner_tip, end=tangent_angle),
            s3d.arc(center=(root_x, root_z), r=root_r, start=tangent_angle, end=root_start - 360),
            (cap_inner_x, cap_inner_z),
            (cap_outer_x, top),
            (foot_x, bottom + thickness),
        ]
    )
    lever = s3d.extrude(name, outline, width, both=True)
    pivot_bore(lever, hole_d, -length / 2 + hole_d * 4 / 3, bottom + thickness / 2)
    return s3d.at(lever, rx=90)


def pivot_bore(lever, diameter, x, z):
    return s3d.hole(lever, diameter, on=(x, z))


def right_side_cheek(name, w=153.23, d=85.73, h=109.95, tilt=21.2):
    a = math.radians(tilt)
    c, s = math.cos(a), math.sin(a)
    length = (w * c - h * s) / (c * c - s * s)
    thickness = (h * c - w * s) / (c * c - s * s)
    profile = s3d.poly([(-length / 2, -d / 2), (length / 2, -d / 2), (-length / 2, d / 2)])
    ob = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(ob, ry=tilt)


def base_plate(name):
    return s3d.extrude(name, s3d.rect(609.6, 381.0), 6.35, both=True)


def upright_support(name, width=133.35, depth=88.9, height=342.9, thickness=19.05, bore_d=6.35):
    foot_height = thickness
    upright = s3d.at(s3d.extrude("upright", s3d.rect(thickness, depth), height, both=True), x=width / 2 - thickness / 2)
    foot = s3d.at(s3d.extrude("foot", s3d.rect(width, depth), foot_height, both=True), z=-height / 2 + foot_height / 2)
    support = s3d.join(upright, foot)
    bore = s3d.at(s3d.cylinder("bore", bore_d, thickness), x=width / 2 - thickness / 2, z=height / 2 - 11.61, ry=90)
    s3d.cut(support, bore)
    return support


def inclined_work_plate(name, width=285.67, depth=279.4, height=101.6):
    half_w = width / 2
    half_h = height / 2
    top_flat = half_w - height * 0.93 / 0.36
    profile = s3d.poly([(-half_w, -half_h), (half_w, -half_h), (top_flat, half_h), (-half_w, half_h)])
    plate = s3d.extrude(name, profile, depth, both=True)
    return s3d.at(plate, rx=90)


def rear_brace(name, w=103.06, length=279.4, h=67.38, thickness=6.35, angle=21.5):
    a = math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    peak_x = -w / 4
    peak_z = h / 2
    end_z = peak_z - (w / 2 - peak_x) * math.tan(a)
    section = s3d.poly(
        [
            (-w / 2, -h / 2),
            (peak_x, peak_z),
            (w / 2, end_z),
            (w / 2 - thickness * s, end_z - thickness * c),
            (peak_x + thickness * (c - s), peak_z - thickness * (c + s)),
            (-w / 2 + thickness / c, -h / 2),
        ]
    )
    brace = s3d.extrude(name, section, length, both=True)
    return s3d.at(brace, rx=90)


def left_side_cheek(name, length=139.7, depth=85.725, thickness=63.5, tilt=21.3):
    outline = s3d.poly([(-length / 2, -depth / 2), (-length / 2, depth / 2), (length / 2, depth / 2)])
    part = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(part, ry=tilt)
