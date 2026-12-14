import math
import sand3d as s3d


def drill_press():
    part_a = part_a_body()
    swinging_carriage = pivoting_carriage(part_a, "swinging_carriage", x=-52.57, y=47.38, z=25.38)
    spindle_carriage = spindle(swinging_carriage, "spindle_carriage", y=-26.54, z=121, rx=-90)
    return s3d.assembly("drill_press", part_a, swinging_carriage, spindle_carriage)


def pivoting_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(swinging_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(spindle_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(0, 82.1))
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def part_a_body():
    side_panel_1 = s3d.transform(side_panel("side_panel_1"), x=0.8, y=99.42, z=132.55)
    control_rod_1 = s3d.transform(control_rod("control_rod_1"), x=-56.33, y=-28.51, z=85.08)
    three_hole_handwheel_1 = s3d.transform(
        three_hole_handwheel("three_hole_handwheel"), x=-57.8, y=47.33, z=115.87, rx=-90
    )
    two_hole_handwheel_1 = s3d.transform(two_hole_handwheel("two_hole_handwheel"), x=-57.8, y=47.38, z=146.35, rx=-90)
    spacer_bar_1 = s3d.transform(block("spacer_bar", 6.35, 38.1, 6.35), x=-52.57, y=31.5, z=22.2)
    control_rod_2 = s3d.transform(control_rod("control_rod_2"), x=-54.16, y=-28.35, z=178.16)
    four_hole_handwheel_1 = s3d.transform(
        four_hole_handwheel("four_hole_handwheel"), x=-58.36, y=47.54, z=85.39, rx=-90
    )
    offset_handwheel_1 = s3d.transform(offset_handwheel("offset_handwheel"), x=-57.85, y=47.38, z=176.83, rx=90)
    mounting_block_1 = s3d.transform(block("mounting_block", 6.35, 19.05, 6.35), x=-52.57, y=15.63, z=9.5, rx=90)
    control_rod_4 = s3d.transform(control_rod("control_rod_4"), x=-53.31, y=-28.1, z=117.2)
    guide_rail_1 = s3d.transform(block("guide_rail_1", 6.35, 177.8, 6.35), x=100.19, y=8.28, z=253.46)
    guide_rail_2 = s3d.transform(block("guide_rail_2", 6.35, 177.8, 6.35), x=-52.57, y=47.38, z=114.28, rx=90)
    return s3d.group(
        "part_a_body",
        side_panel_1,
        control_rod_1,
        three_hole_handwheel_1,
        two_hole_handwheel_1,
        spacer_bar_1,
        control_rod_2,
        four_hole_handwheel_1,
        offset_handwheel_1,
        mounting_block_1,
        control_rod_4,
        guide_rail_1,
        guide_rail_2,
    )


def swinging_carriage_body(name):
    side_panel_piece = s3d.transform(side_panel(f"{name}_side_panel"), x=47.63, z=101.6, rz=90)
    bearing_plate_1 = s3d.transform(bearing_plate(f"{name}_bearing_plate_1"), z=161.93, rx=90)
    perforated_plate_piece = s3d.transform(perforated_plate(f"{name}_perforated_plate"), y=-53.97, z=101.6)
    bearing_plate_2 = s3d.transform(bearing_plate(f"{name}_bearing_plate_2"), z=41.28, rx=90)
    support_plate_piece = s3d.transform(support_plate(f"{name}_support_plate"), y=53.98, z=101.6)
    return s3d.group(
        name, side_panel_piece, bearing_plate_1, perforated_plate_piece, bearing_plate_2, support_plate_piece
    )


def spindle_carriage_body(name):
    piece = s3d.transform(control_rod(f"{name}_piece"), z=-61.91, rx=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def side_panel(name):
    return block(name, 101.6, 6.35, 114.3)


def control_rod(name, length=125.41, diameter=3.17):
    shaft = s3d.extrude("shaft", s3d.circle(diameter), length, both=True)
    shaft = s3d.at(shaft, rx=90, y=-0.795)
    end = s3d.at(s3d.sphere("end", diameter), y=61.91)
    return s3d.join(shaft, end)


def bearing_plate(name, width=101.6, thickness=6.35, bore_d=9.53):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    plate = s3d.transform(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.local(plate, rx=90))
    return plate


def three_hole_handwheel(name, d=25.4, t=3.18, hole_d=3.17):
    wheel = s3d.extrude(name, s3d.circle(d), t, both=True)
    bore = s3d.extrude("square_bore", s3d.rect(d / 4, d / 4), t * 2, both=True)
    s3d.cut(wheel, bore)
    s3d.hole(wheel, hole_d, on=s3d.ring(3, d / 2, start=90))
    return s3d.at(wheel, rx=90, z=0.05)


def two_hole_handwheel(name, d=25.4, t=3.18, hole_d=3.17, square_w=6.35, x=8.36, z=9.56):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(d), t, both=True), rx=90)
    square_tool = s3d.at(s3d.extrude("square_tool", s3d.rect(square_w, square_w), t + 2, both=True), rx=90)
    s3d.cut(wheel, square_tool)
    frames = [s3d.Frame((x, 0, z), normal=(0, 1, 0)), s3d.Frame((-x, 0, -z), normal=(0, 1, 0))]
    s3d.hole(wheel, hole_d, on=frames)
    return wheel


def perforated_plate(name, w=101.6, t=6.35, h=127, hole_d=3.17):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    frames = [s3d.Frame((0, -t / 2, z), normal=(0, -1, 0), up=(0, 0, 1)) for z in (19.4, 49.88, -11.08, -41.56)]
    s3d.hole(plate, hole_d, on=frames)
    return plate


def four_hole_handwheel(name, d=25.4, t=3.175, bore=6.35, notch_angle=60):
    wheel = s3d.extrude(name, s3d.circle(d), t, both=True)
    rim_notches(wheel, bore, d / 2, notch_angle)
    center_opening(wheel, bore, t)
    return s3d.at(wheel, rx=90)


def rim_notches(wheel, bore, radius, angle):
    s3d.hole(wheel, bore, on=s3d.ring(4, radius, start=angle))


def center_opening(wheel, bore, t):
    s3d.pocket(wheel, s3d.rect(bore, bore), depth=t, on=wheel.face("top"))


def offset_handwheel(name, d=25.4, t=3.18, bore=3.17):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(d), t, both=True), x=0.05, rx=90)
    square = s3d.at(s3d.extrude("square_bore", s3d.rect(2 * bore, 2 * bore), t + 1, both=True), rx=90)
    s3d.cut(wheel, square)
    notch = s3d.at(s3d.cylinder("edge_notch", bore, t + 1), x=12.75, rx=90)
    s3d.cut(wheel, notch)
    return wheel


def support_plate(name):
    return block(name, 101.6, 6.35, 127)
