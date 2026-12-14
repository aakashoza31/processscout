import math
import sand3d as s3d


def four_plunger_housing():
    housing = housing_body()
    right_outer_plunger = plunger(housing, "right_outer_plunger", x=387.35, y=38.12, z=273)
    left_inner_plunger = plunger(housing, "left_inner_plunger", x=-184.15, y=38.12, z=273)
    right_inner_plunger = plunger(housing, "right_inner_plunger", x=184.15, y=38.12, z=273)
    left_outer_plunger = plunger(housing, "left_outer_plunger", x=-387.35, y=38.12, z=273)
    return s3d.assembly(
        "four_plunger_housing",
        housing,
        right_outer_plunger,
        left_inner_plunger,
        right_inner_plunger,
        left_outer_plunger,
    )


def plunger(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    name = s3d.at(plunger_body(name), on=frame)
    s3d.joint(f"{name.name}_slide", name, frame, kind="prismatic", range=(-171.5, 0))
    s3d.joint(f"{name.name}_spin", name, frame, kind="continuous")
    return name


def housing_body():
    left_inner_spacer_piece = s3d.transform(
        left_inner_spacer("housing_left_inner_spacer_piece"), x=-0.14, y=-38.07, z=253.95
    )
    center_left_spacer_piece = s3d.transform(center_left_spacer("housing_center_left_spacer_piece"), y=-38.08, z=266.65)
    center_right_spacer_piece = s3d.transform(
        center_right_spacer("housing_center_right_spacer_piece"), y=-38.08, z=241.25
    )
    right_inner_spacer_piece = s3d.transform(right_inner_spacer("housing_right_inner_spacer_piece"), y=-38.08, z=228.55)
    top_cover_plate_piece = s3d.transform(top_cover_plate("housing_top_cover_plate_piece"), y=-38.08, z=279.35)
    housing_trough_piece = s3d.transform(housing_trough("housing_trough_piece"), y=0.02, z=130.13)
    small_bore_strip_piece = s3d.transform(small_bore_strip("housing_small_bore_strip_piece"), y=0.02, z=266.65)
    large_bore_strip_piece = s3d.transform(large_bore_strip("housing_large_bore_strip_piece"), y=0.02, z=279.35)
    return s3d.group(
        "housing",
        left_inner_spacer_piece,
        center_left_spacer_piece,
        center_right_spacer_piece,
        right_inner_spacer_piece,
        top_cover_plate_piece,
        housing_trough_piece,
        small_bore_strip_piece,
        large_bore_strip_piece,
    )


def plunger_body(name):
    piece = s3d.transform(stepped_plunger(f"{name}_piece"), z=-38.9)
    return s3d.group(name, piece)


def left_inner_spacer(name, w=101.6, d=203.2, t=12.7, opening_length=44.45, wall_angle=22.5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    return sloped_opening(plate, w - 2 * t, opening_length, t, -d / 2 + 2.5 * t, wall_angle)


def sloped_opening(plate, width, length, thickness, top_start, angle):
    shift = thickness / math.tan(math.radians(angle))
    section = s3d.poly(
        [
            (top_start, thickness / 2),
            (top_start + length, thickness / 2),
            (top_start + length + shift, -thickness / 2),
            (top_start + shift, -thickness / 2),
        ]
    )
    tool = s3d.extrude("sloping opening", section, width, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    return s3d.cut(plate, tool)


def stepped_plunger(name, lower_d=126, lower_l=55, middle_d=147, middle_l=46.6, upper_d=171.7, upper_l=23.8):
    overlap = lower_l / 1000
    lower = s3d.at(s3d.cylinder("lower", lower_d, lower_l + overlap), z=-62.7)
    middle = s3d.at(s3d.cylinder("middle", middle_d, middle_l + overlap), z=-7.7 - overlap)
    upper = s3d.at(s3d.cylinder("upper", upper_d, upper_l), z=38.9 - overlap)
    return s3d.join(lower, middle, upper)


def center_left_spacer(
    name, width=101.6, length=203.2, thickness=12.7, opening_length=44.45, opening_center=-62.23, incline=22.5
):
    plate = s3d.extrude(name, s3d.rect(width, length), thickness, both=True)
    return inclined_opening(plate, width - 2 * thickness, opening_length, thickness, opening_center, incline)


def inclined_opening(plate, width, length, thickness, center, angle):
    shift = thickness / (2 * math.tan(math.radians(angle)))
    low = center - length / 2
    high = center + length / 2
    profile = s3d.poly(
        [
            (low + shift, -thickness / 2),
            (high + shift, -thickness / 2),
            (high - shift, thickness / 2),
            (low - shift, thickness / 2),
        ]
    )
    tool = s3d.extrude("inclined_opening", profile, width, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    return s3d.cut(plate, tool)


def center_right_spacer(name, width=101.6, length=203.2, thickness=12.7, opening_length=44.45, ramp_angle=22.5):
    plate = s3d.extrude(name, s3d.rect(width, length), thickness, both=True)
    return slanted_opening(plate, width - 2 * thickness, opening_length, thickness, ramp_angle)


def slanted_opening(plate, width, length, thickness, angle):
    rise = thickness
    shift = rise / math.tan(math.radians(angle))
    profile = s3d.poly(
        [
            (-length / 2 + shift, -rise),
            (length / 2 + shift, -rise),
            (length / 2 - shift, rise),
            (-length / 2 - shift, rise),
        ]
    )
    tool = s3d.extrude("slanted_opening", profile, width, both=True)
    tool = s3d.at(tool, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    return s3d.cut(plate, tool)


def right_inner_spacer(name, w=101.6, length=203.2, t=12.7, opening_length=44.45, top_center=14.2875, slope=67.5):
    plate = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    return right_inner_spacer_inclined_opening(plate, w - 2 * t, t, opening_length, top_center, slope)


def right_inner_spacer_inclined_opening(plate, width, thickness, length, top_center, slope):
    drift = math.tan(math.radians(slope))
    upper = thickness
    lower = -thickness
    upper_y = top_center - (upper - thickness / 2) * drift
    lower_y = top_center - (lower - thickness / 2) * drift
    outline = s3d.poly(
        [
            (upper_y - length / 2, upper),
            (lower_y - length / 2, lower),
            (lower_y + length / 2, lower),
            (upper_y + length / 2, upper),
        ]
    )
    return s3d.pocket(plate, outline, depth=width, on=s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0)))


def top_cover_plate(name, w=152.4, d=254, t=12.7, slot_width=44.45, slot_end=-55.88, slope_angle=22.5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    return top_cover_plate_inclined_opening(plate, w / 2, slot_width, slot_end, t, slope_angle)


def top_cover_plate_inclined_opening(plate, width, length, end, thickness, angle):
    shift = thickness / math.tan(math.radians(angle))
    outline = s3d.poly(
        [
            (end - length, -thickness / 2),
            (end, -thickness / 2),
            (end - shift, thickness / 2),
            (end - length - shift, thickness / 2),
        ]
    )
    cutter = s3d.extrude("top_cover_plate_inclined_opening", outline, width, both=True)
    cutter = s3d.at(cutter, rx=90, rz=90)
    return s3d.cut(plate, cutter)


def housing_trough(
    name,
    length=1046.1,
    width=330.2,
    height=260.35,
    thickness=6.35,
    end_inset=107.95,
    knee_inset=31.75,
    rise=177.8,
    crown=215.9,
    ramp=88.9,
):
    half_l = length / 2
    half_w = width / 2
    half_h = height / 2
    outline = s3d.poly(
        [
            (-half_l, half_w),
            (half_l, half_w),
            (half_l - knee_inset, -thickness),
            (half_l - end_inset, -half_w),
            (-half_l + end_inset, -half_w),
            (-half_l + knee_inset, -thickness),
        ]
    )
    envelope = s3d.extrude(name, outline, height, both=True)
    section = s3d.poly(
        [(-half_w, half_h), (half_w, half_h), (half_w - 76.2, -half_h + thickness), (-half_w + 12.7, -half_h)]
    )
    wedge = s3d.at(s3d.extrude("side_draft", section, length, both=True), rx=90, rz=90)
    envelope = s3d.intersect(envelope, wedge)
    under = s3d.poly(
        [
            (-crown / 2 - ramp, -half_h),
            (-crown / 2, -half_h + rise),
            (crown / 2, -half_h + rise),
            (crown / 2 + ramp, -half_h),
        ]
    )
    tool = s3d.at(s3d.extrude("raised_floor", under, width * 2, both=True), rx=90)
    envelope = s3d.cut(envelope, tool)
    return s3d.shell(envelope, thickness, open="top")


def small_bore_strip(name, length=1046.1, width=330.2, thickness=12.7):
    half_l = length / 2
    half_w = width / 2
    inset = 88.9
    outline = s3d.poly([(-half_l, half_w), (half_l, half_w), (half_l - inset, -half_w), (-half_l + inset, -half_w)])
    plate = s3d.extrude(name, outline, thickness, both=True)
    for x in (-387.35, -184.15, 184.15, 387.35):
        s3d.hole(plate, 147.32, on=(x, 38.1))
    slot = s3d.extrude("slot_tool", s3d.rect(101.6, 203.2), thickness + 2, both=True)
    slot = s3d.at(slot, y=-38.1)
    s3d.cut(plate, slot)
    return plate


def large_bore_strip(name, length=1046.1, depth=330.2, thickness=12.7, bore_d=177.8):
    half = length / 2
    half_depth = depth / 2
    notch_half = 76.2
    shoulder = half - 90
    notch_top = 88.9
    profile = s3d.poly(
        [
            (-half, half_depth),
            (half, half_depth),
            (shoulder, -half_depth),
            (notch_half, -half_depth),
            (notch_half, notch_top),
            (-notch_half, notch_top),
            (-notch_half, -half_depth),
            (-shoulder, -half_depth),
        ]
    )
    plate = s3d.extrude(name, profile, thickness, both=True)
    s3d.hole(plate, bore_d, on=[(-387.35, 38.1), (-184.15, 38.1), (184.15, 38.1), (387.35, 38.1)])
    return plate
