import sand3d as s3d
import math


def drill_press():
    part_c = part_c_body()
    feed_lever_assembly = feed_crank(part_c, "feed_lever_assembly", x=0.05, y=-0.02, z=257.51, ry=90)
    return s3d.assembly("drill_press", part_c, feed_lever_assembly)


def feed_crank(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    feed_lever_assembly = s3d.at(feed_lever_assembly_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", feed_lever_assembly, frame, kind="continuous")
    return feed_lever_assembly


def part_c_body():
    base_side_rail_1 = s3d.transform(block("base_side_rail_1", 19.05, 247.65, 50.8), x=3.22, y=174.6, z=28.91, rz=90)
    base_end_rail_1 = s3d.transform(block("base_end_rail_1", 19.05, 368.3, 50.8), x=-130.13, y=-0.02, z=28.91)
    pivot_bushing_1 = s3d.transform(tube("pivot_bushing_1", 19.05, 69.85, 12.7), x=47.67, y=-0.02, z=257.51, ry=90)
    base_side_rail_2 = s3d.transform(block("base_side_rail_2", 19.05, 247.65, 50.8), x=3.22, y=-174.65, z=28.91, rz=90)
    angled_support_1 = s3d.transform(
        angled_support("angled_support_1"), x=-111.08, y=-56.35, z=147.5, rx=105.78, rz=180
    )
    angled_support_2 = s3d.transform(angled_support("angled_support_2"), x=-111.08, y=56.3, z=147.5, rx=105.78)
    angled_support_3 = s3d.transform(angled_support("angled_support_3"), x=117.52, y=56.3, z=147.5, rx=105.78)
    spindle = s3d.transform(rod("spindle", 12.7, 304.8), x=0.05, y=-0.02, z=257.51, rz=90)
    pivot_bushing_2 = s3d.transform(tube("pivot_bushing_2", 19.05, 69.85, 12.7), x=-47.58, y=-0.02, z=257.51, ry=90)
    frame_brace_1 = s3d.transform(frame_brace("frame_brace_1"), x=117.52, y=-0.02, z=149.56, rx=90)
    frame_brace_2 = s3d.transform(frame_brace("frame_brace_2"), x=-111.08, y=-0.02, z=149.56, rx=90)
    base_end_rail_2 = s3d.transform(block("base_end_rail_2", 19.05, 368.3, 50.8), x=136.57, y=-0.02, z=28.91)
    angled_support_4 = s3d.transform(angled_support("angled_support_4"), x=117.52, y=-56.35, z=147.5, rx=105.78, rz=180)
    return s3d.group(
        "part_c_body",
        base_side_rail_1,
        base_end_rail_1,
        pivot_bushing_1,
        base_side_rail_2,
        angled_support_1,
        angled_support_2,
        angled_support_3,
        spindle,
        pivot_bushing_2,
        frame_brace_1,
        frame_brace_2,
        base_end_rail_2,
        angled_support_4,
    )


def feed_lever_assembly_body(name, handle_x=-95.25, lever_x=31.75, knob_top_z=47.63, knob_bottom_z=-41.28):
    feed_handle_piece = s3d.transform(rod(f"{name}_feed_handle", 12.7, 114.3), x=handle_x, z=3.17, rx=90)
    feed_lever_piece = s3d.transform(feed_lever(f"{name}_feed_lever"), x=lever_x, ry=-90, rz=90)
    feed_knob_1 = s3d.transform(tube(f"{name}_feed_knob_1", 50.8, 25.4, 12.7), x=handle_x, z=knob_top_z)
    feed_knob_2 = s3d.transform(tube(f"{name}_feed_knob_2", 50.8, 25.4, 12.7), x=handle_x, z=knob_bottom_z)
    return s3d.group(name, feed_handle_piece, feed_lever_piece, feed_knob_1, feed_knob_2)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def feed_lever(name, width=19.05, length=342.9, height=50.8, bore_d=12.7):
    half_l = length / 2
    half_h = height / 2
    neck_y = -96.96
    waist = 6.35
    outline = s3d.poly(
        [
            (-half_l, -half_h),
            (neck_y - 15, -half_h),
            (neck_y, -waist),
            (neck_y + 15, -half_h),
            (half_l, -half_h),
            (half_l, half_h),
            (neck_y + 15, half_h),
            (neck_y, waist),
            (neck_y - 15, half_h),
            (-half_l, half_h),
        ]
    )
    plate = s3d.extrude(name, outline, width, both=True)
    plate = s3d.at(plate, rx=90, rz=90)
    s3d.hole(plate, bore_d, on=[s3d.Frame((0, 31.75, 0), normal=(1, 0, 0)), s3d.Frame((0, 127, 0), normal=(1, 0, 0))])
    return plate


def angled_support(name, width=19.05, length=292.1, height=50.8):
    half_l = length / 2
    half_h = height / 2
    left_run = length * 0.12
    top_run = length * 0.46
    right_drop = height * 0.68
    profile = s3d.poly(
        [
            (half_h, -half_l),
            (-half_h, -half_l + left_run),
            (-half_h, -half_l + left_run + top_run),
            (right_drop - half_h, half_l),
            (half_h, half_l),
        ]
    )
    support = s3d.extrude(name, profile, width, both=True)
    return s3d.at(support, ry=90)


def frame_brace(name, w=19.05, length=292.1, h=50.8, bore_d=12.7):
    brace = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    s3d.hole(brace, bore_d, on=s3d.local(brace, y=length * 3 / 8, z=0, ry=90))
    return brace
