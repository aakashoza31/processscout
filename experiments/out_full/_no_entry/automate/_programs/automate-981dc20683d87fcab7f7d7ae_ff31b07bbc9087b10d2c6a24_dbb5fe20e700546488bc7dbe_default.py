import math
import sand3d as s3d


def folding_pruning_saw():
    handle = handle_body()
    blade_motif = saw_blade(handle, "part_a_body", x=-7.35, y=-4.22, z=4.9)
    return s3d.assembly("folding_pruning_saw", handle, blade_motif, part_a_body=blade_motif)


def saw_blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    blade_body = s3d.at(part_a_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", blade_body, frame, kind="continuous")
    return blade_body


def handle_body():
    pivot_pin = s3d.transform(rod("pivot_pin", 4.75, 14.68), x=-7.35, y=-4.22, z=7.37)
    liner_piece = s3d.transform(locking_liner("locking_liner"), x=93.91, y=-3.28, z=7.26)
    scale_1 = s3d.transform(handle_scale("handle_scale_1"), x=51.77, y=-1.34, z=12.27)
    scale_2 = s3d.transform(handle_scale("handle_scale_2"), x=51.77, y=-1.34, z=2.46)
    retaining_pin = s3d.transform(rod("retaining_pin", 2.36, 14.68), x=-13.74, y=-4.22, z=7.37)
    return s3d.group("handle", pivot_pin, liner_piece, scale_1, scale_2, retaining_pin)


def part_a_body(name):
    part_a_piece = s3d.transform(part_a(f"{name}_part_a"), x=-42.27, y=5.21, z=2.36)
    spine_piece = s3d.transform(blade_spine(f"{name}_blade_spine"), x=-62.31, y=-4.32, z=2.36)
    return s3d.group(name, part_a_piece, spine_piece)


def part_a(
    name,
    w=103.59,
    d=38.1,
    t=4.72,
    end_x=42.27,
    end_y=-5.21,
    root_x=30.76,
    curve_r=76.915,
    slot_d=2.36,
    hub_d=4.75,
    tooth_d=1.59,
    tooth_pitch=3.29,
):
    outline = s3d.poly(
        [
            (-w / 2, 0),
            (-w / 2 + 9.5, 9.5),
            (-1.1, d / 2),
            (10.2, 14),
            s3d.arc(center=(36.22, 86.25), r=curve_r, start=250.23, end=274.51),
            (end_x, 9.57),
            (w / 2, -5.21),
            (w / 2, -13.92),
            s3d.arc(center=(35.45, 9.32), r=28.405, start=305.12, end=260.5),
            (root_x, -d / 2),
            (root_x, -2.38),
            s3d.tangent_arc((28.38, 0)),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = horseshoe(plate, end_x, end_y, slot_d, hub_d)
    return serrations(plate, tooth_d, tooth_pitch)


def horseshoe(plate, x, y, width, bore):
    radius = (15.14 + 10.41) / 4
    path = s3d.arc(center=(x, y), r=radius, start=10, end=180)
    s3d.pocket(plate, s3d.stroke(path, width))
    s3d.hole(plate, width, on=(x - radius, y))
    s3d.hole(plate, width, on=(48.56, -4.1))
    s3d.hole(plate, bore, on=(x, y))
    return plate


def serrations(plate, diameter, pitch):
    frame = s3d.Frame((3.1, 13.1, 0)).turn(rz=-38.5)
    frames = s3d.grid(3, 1, pitch, on=frame)
    s3d.hole(plate, diameter, on=frames)
    tool = s3d.extrude("tooth_opening", s3d.rect(diameter, pitch * 2), 10, both=True)
    tool = s3d.at(tool, y=pitch)
    tools = s3d.at(tool, on=frames)
    return s3d.cut(plate, tools)


def rod(name, d, length):
    return s3d.extrude(name, s3d.circle(d), length, both=True)


def locking_liner(name, w=53.01, d=33.52, t=4.72, end_d=4.06, outer_d=56.21, inner_d=36.88, sweep_d=37.67, tip_d=39.79):
    outer = (-0.6, 5.69)
    inner = (4.34, 1.49)
    sweep = (7.12, -6.09)
    tip = (30.49, -2.81)
    cap = (-w / 2 + end_d / 2, d / 2 - end_d / 2)
    top_y = d / 2
    lip_y = top_y - end_d
    r = outer_d / 2
    outer_low = (w / 2, outer[1] - math.sqrt(r * r - (w / 2 - outer[0]) ** 2))
    outer_tip = circle_meet(outer, r, tip, tip_d / 2, False)
    inner_tip = circle_meet(inner, inner_d / 2, tip, tip_d / 2, False)
    inner_join = circle_meet(inner, inner_d / 2, sweep, sweep_d / 2, True)
    lip = (sweep[0] + math.sqrt((sweep_d / 2) ** 2 - (lip_y - sweep[1]) ** 2), lip_y)
    corner_x = w / 2 - (top_y - 5.8) * 0.68 / 0.73
    outline = s3d.poly(
        [
            (cap[0], top_y),
            (corner_x, top_y),
            (w / 2, 5.8),
            outer_low,
            circle_run(outer, r, outer_low, outer_tip, False),
            circle_run(tip, tip_d / 2, outer_tip, inner_tip, False),
            circle_run(inner, inner_d / 2, inner_tip, inner_join, True),
            circle_run(sweep, sweep_d / 2, inner_join, lip, True),
            (cap[0], lip_y),
            s3d.arc(center=cap, r=end_d / 2, start=270, end=90),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)


def circle_meet(a, ra, b, rb, upper):
    dx, dy = b[0] - a[0], b[1] - a[1]
    span = math.hypot(dx, dy)
    along = (ra * ra - rb * rb + span * span) / (2 * span)
    rise = math.sqrt(ra * ra - along * along)
    sign = 1 if upper else -1
    return (a[0] + along * dx / span - sign * rise * dy / span, a[1] + along * dy / span + sign * rise * dx / span)


def circle_run(center, r, start, end, ccw):
    a = math.degrees(math.atan2(start[1] - center[1], start[0] - center[0]))
    b = math.degrees(math.atan2(end[1] - center[1], end[0] - center[0]))
    if ccw and b < a:
        b += 360
    if not ccw and b > a:
        b -= 360
    return s3d.arc(center=center, r=r, start=a, end=b)


def handle_scale(name, w=137.29, d=37.4, t=4.88):
    plate = s3d.extrude(name, scale_outline(w, d), t, both=True)
    return fixing_holes(plate, small_d=2.36, large_d=4.75, y=-2.88, small_x=-65.5, large_x=-59.12)


def scale_outline(w, d):
    upper_center = (-32.76, 80.66)
    upper_r = 131.67 / 2
    notch_center = (-43.25, -25.94)
    notch_r = 31.37 / 2
    belly_center = (10.36, -129.78)
    belly_r = 242.09 / 2
    butt_center = (41.54, 3.75)
    butt_r = 56.21 / 2
    upper_start = -180 - math.degrees(math.asin((d / 2 - upper_center[1]) / upper_r))
    notch_start = 146
    notch_end = 42
    belly_start = 110
    belly_end = math.degrees(math.asin((-d / 2 - belly_center[1]) / belly_r))
    butt_start = math.degrees(math.asin((-d / 2 - butt_center[1]) / butt_r))
    butt_end = -math.degrees(math.acos((w / 2 - butt_center[0]) / butt_r))
    return s3d.poly(
        [
            (-w / 2, -5.7),
            (-59.12, -17),
            s3d.arc(center=notch_center, r=notch_r, start=notch_start, end=notch_end),
            s3d.arc(center=belly_center, r=belly_r, start=belly_start, end=belly_end),
            s3d.arc(center=butt_center, r=butt_r, start=butt_start, end=butt_end),
            (w / 2, 3.75),
            (58, upper_center[1] - upper_r),
            s3d.arc(center=upper_center, r=upper_r, start=-90, end=upper_start),
            (-58, d / 2),
            (-w / 2, 7),
        ]
    )


def fixing_holes(plate, small_d, large_d, y, small_x, large_x):
    plate = s3d.hole(plate, small_d, on=(small_x, y))
    return s3d.hole(plate, large_d, on=(large_x, y))


def blade_spine(name, length=101.6, width=19.05, thickness=4.72, edge=0.5, corner=3.78):
    section = s3d.poly(
        [(-width / 2, -edge / 2), (width / 2, -thickness / 2), (width / 2, thickness / 2), (-width / 2, edge / 2)]
    )
    frame = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    blade = s3d.extrude(name, section, length, both=True, on=frame)
    outline = s3d.poly(
        [
            (-length / 2, -width / 2),
            (length / 2, -width / 2),
            (length / 2, width / 2 - corner),
            s3d.arc(center=(length / 2 - corner, width / 2 - corner), r=corner, start=0, end=90),
            (-length / 2 + width, width / 2),
        ]
    )
    blank = s3d.extrude("outline", outline, thickness, both=True)
    return s3d.intersect(blade, blank)
