import sand3d as s3d


def cnc_router():
    part_g = part_g_body()
    cross_slide = slide(part_g, "cross_slide", x=-719.2, y=27.9, z=50.8, ry=90)
    gantry_carriage = carriage(cross_slide, "gantry_carriage", x=50.8, y=487, z=-16, rx=90, rz=90)
    spindle_carriage = spindle(gantry_carriage, "spindle_carriage", x=-37, y=-46, z=-445, rx=-90, rz=90)
    return s3d.assembly("cnc_router", part_g, cross_slide, gantry_carriage, spindle_carriage)


def slide(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cross_slide = s3d.at(cross_slide_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cross_slide, frame, kind="prismatic", range=(-376, 1938.4))
    return cross_slide


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(gantry_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-45, 45))
    return carriage


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle = s3d.at(spindle_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", spindle, frame, kind="prismatic", range=(-501, 5))
    return spindle


def part_g_body():
    lower_left_guide_rail_piece = s3d.transform(
        lower_left_guide_rail("part_g_body_lower_left_guide_rail"), x=-819.2, y=456.4, z=27.3
    )
    upper_right_guide_rail_piece = s3d.transform(
        upper_right_guide_rail("part_g_body_upper_right_guide_rail"), x=-819.2, y=54.4, z=74.3
    )
    upper_left_guide_rail_piece = s3d.transform(
        upper_left_guide_rail("part_g_body_upper_left_guide_rail"), x=-819.2, y=456.4, z=74.3
    )
    router_bed_piece = s3d.transform(router_bed("part_g_body_router_bed"), y=-55.5, z=50.8)
    work_surface_panel_piece = s3d.transform(
        work_surface_panel("part_g_body_work_surface_panel"), x=-819.2, y=227.9, z=99.6
    )
    lower_right_guide_rail_piece = s3d.transform(
        lower_right_guide_rail("part_g_body_lower_right_guide_rail"), x=-819.2, y=54.4, z=27.3
    )
    return s3d.group(
        "part_g_body",
        lower_left_guide_rail_piece,
        upper_right_guide_rail_piece,
        upper_left_guide_rail_piece,
        router_bed_piece,
        work_surface_panel_piece,
        lower_right_guide_rail_piece,
    )


def cross_slide_body(name):
    piece = s3d.transform(cross_slide_carriage(f"{name}_piece"), y=275.5, z=-62, ry=90)
    return s3d.group(name, piece)


def gantry_carriage_body(name):
    rod_1 = s3d.transform(cross_slide_guide_rod(f"{name}_cross_slide_guide_rod_1"), x=48, y=-46, z=-225)
    rod_2 = s3d.transform(cross_slide_guide_rod(f"{name}_cross_slide_guide_rod_2"), y=0, z=-225)
    part = s3d.transform(part_h(f"{name}_part_h"), x=-229, y=-46, z=-225, rx=180, rz=90)
    rod_3 = s3d.transform(cross_slide_guide_rod(f"{name}_cross_slide_guide_rod_3"), y=-92, z=-225)
    return s3d.group(name, rod_1, rod_2, part, rod_3)


def spindle_carriage_body(name):
    piece = s3d.transform(router_spindle(f"{name}_piece"), y=-45, z=440, rx=-90)
    return s3d.group(name, piece)


def lower_left_guide_rail(name, length=600, width=13, height=13):
    half_w = width / 2
    half_h = height / 2
    inner = width / 2 - 4
    floor_z = -height / 2 + 3
    bevel_z = floor_z + width / 2 - inner
    profile = s3d.poly(
        [
            (-half_h, -half_w),
            (half_h, -half_w),
            (half_h, half_w),
            (-half_h + 1, half_w),
            (-bevel_z, inner),
            (-floor_z, inner),
            (-floor_z, -inner),
            (-bevel_z, -inner),
            (-half_h + 1, -half_w),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, ry=90)


def upper_right_guide_rail(name, length=600, width=13, height=13):
    half_width = width / 2
    half_height = height / 2
    opening_half = 2.5
    shoulder_z = 3.5
    lower_z = -half_height
    diagonal_outer = half_width - 1
    profile = s3d.poly(
        [
            (-half_width, half_height),
            (half_width, half_height),
            (half_width, lower_z),
            (diagonal_outer, lower_z),
            (opening_half, lower_z + 4),
            (opening_half, shoulder_z),
            (-opening_half, shoulder_z),
            (-opening_half, lower_z + 4),
            (-diagonal_outer, lower_z),
            (-half_width, lower_z),
        ]
    )
    return s3d.extrude(name, profile, length, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))


def cross_slide_carriage(name, w=124, length=551, h=101.6):
    rail_t = 16
    rail = s3d.at(s3d.extrude("rail", s3d.rect(w, length - 96), rail_t, both=True), y=-48)
    block_len = 96
    end_y = length / 2 - block_len / 2
    plan = s3d.poly(
        [
            (-w / 2, 0),
            (w / 2, 0),
            (w / 2, block_len - 18),
            (w / 2 - 26, block_len),
            (-w / 2 + 26, block_len),
            (-w / 2, block_len - 18),
        ]
    )
    block = s3d.at(s3d.extrude("carriage", plan, h, both=True), y=end_y - block_len / 2)
    s3d.hole(block, 8, on=[s3d.local(block, x=46, y=32), s3d.local(block, x=0, y=80), s3d.local(block, x=-46, y=32)])
    s3d.join(rail, block)
    return rail


def router_spindle(name, w=114, d=100, h=90, shaft_d=25, shaft_l=25.95, tip_d=3, cone_l=19.05):
    body_h = h / 2
    body = s3d.box(name, w, d, body_h)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), z=-shaft_l)
    tip = s3d.at(s3d.cone("tip", tip_d, cone_l, d2=shaft_d), z=-shaft_l - cone_l)
    s3d.join(body, shaft, tip)
    return body


def upper_left_guide_rail(name, length=600, width=13, height=13):
    half_w = width / 2
    half_h = height / 2
    inner_half = half_w - 4
    foot_inner = half_w - 1
    inner_top = half_h - 3
    diagonal_bottom = -half_h + 3
    profile = s3d.poly(
        [
            (-half_w, half_h),
            (half_w, half_h),
            (half_w, -half_h),
            (foot_inner, -half_h),
            (inner_half, diagonal_bottom),
            (inner_half, inner_top),
            (-inner_half, inner_top),
            (-inner_half, diagonal_bottom),
            (-foot_inner, -half_h),
            (-half_w, -half_h),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, ry=90)


def cross_slide_guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 450.0, both=True))


def router_bed(name, w=2438.4, d=1066.8, t=101.6):
    pocket_w = 600
    pocket_y = d / 2 - 83.4
    pocket_h = t / 2 - 30
    bed = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    recess = s3d.extrude("recess_tool", s3d.rect(pocket_w, pocket_y), pocket_h)
    recess = s3d.at(recess, x=-819.2, y=(d / 2 + 83.4) / 2, z=t / 2 - pocket_h)
    s3d.cut(bed, recess)
    return bed


def part_h(
    name,
    w=144,
    d=606,
    h=450,
    wall=5,
    channel_h=50,
    shoulder=192,
    corner=38,
    bore_d=8,
    bore_pitch=92,
    bore_y=229,
    nose_y=277,
):
    arm_w = w - 4 * wall
    arm_l = d / 2 + shoulder
    roof = s3d.at(s3d.extrude(name, s3d.rect(arm_w, arm_l), wall), y=(shoulder - d / 2) / 2, z=h / 2 - wall)
    side = s3d.at(
        s3d.extrude("arm_side", s3d.rect(wall, arm_l), channel_h),
        x=(arm_w - wall) / 2,
        y=(shoulder - d / 2) / 2,
        z=h / 2 - channel_h,
    )
    twin = s3d.transform(s3d.copy(side), mirror="x")
    end = s3d.at(s3d.extrude("end", s3d.rect(arm_w, wall), channel_h), y=-d / 2 + wall / 2, z=h / 2 - channel_h)
    cap = upright_cap("cap", w, d / 2, shoulder, corner, channel_h, h / 2 - channel_h)
    leg = upright_walls("upright", w, d / 2, shoulder, corner, wall, h)
    body = s3d.join(roof, side, twin, end, cap, leg)
    drill_cap(body, bore_d, bore_pitch, bore_y, nose_y, h / 2, channel_h)
    return body


def upright_cap(name, w, back, front, corner, depth, z):
    outline = s3d.poly(
        [
            (-w / 2, front),
            (w / 2, front),
            (w / 2, back - corner),
            (w / 2 - corner, back),
            (-w / 2 + corner, back),
            (-w / 2, back - corner),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, depth), z=z)


def upright_walls(name, w, back, front, corner, t, h):
    inner_corner = corner - 2 * t + t * 2**0.5
    outline = s3d.poly(
        [
            (-w / 2, front),
            (-w / 2, back - corner),
            (-w / 2 + corner, back),
            (w / 2 - corner, back),
            (w / 2, back - corner),
            (w / 2, front),
            (w / 2 - t, front),
            (w / 2 - t, back - t - inner_corner),
            (w / 2 - t - inner_corner, back - t),
            (-w / 2 + t + inner_corner, back - t),
            (-w / 2 + t, back - t - inner_corner),
            (-w / 2 + t, front),
        ]
    )
    return s3d.extrude(name, outline, h, both=True)


def drill_cap(body, d, pitch, y, nose, top, depth):
    s3d.hole(body, d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, top))), depth=depth)
    s3d.hole(body, d, on=s3d.Frame((0, nose, top)), depth=depth)


def work_surface_panel(name):
    return s3d.extrude(name, s3d.rect(400.0, 400.0), 4.0, both=True)


def lower_right_guide_rail(name, length=600, width=13, height=13):
    half_w = width / 2
    half_h = height / 2
    groove_half = 2.5
    floor_z = -3.5
    shoulder_z = 2.5
    profile = s3d.poly(
        [
            (half_h, -half_w),
            (-half_h, -half_w),
            (-half_h, half_w),
            (-shoulder_z, groove_half),
            (-floor_z, groove_half),
            (-floor_z, -groove_half),
            (-shoulder_z, -groove_half),
            (-half_h, -half_w),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, ry=90)
