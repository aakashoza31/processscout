import math
import sand3d as s3d


def linear_guide_assembly():
    fixed_rail_support = fixed_rail_support_body()
    adjustment_carriage = carriage(
        fixed_rail_support, "adjustment_carriage", x=-54.09, y=-264.52, z=175.93, rx=80.76, ry=3.3
    )
    roller_carriage_mount = mount(
        fixed_rail_support, "roller_carriage_mount", x=4.35, y=692.59, z=103.82, rx=170.76, ry=3.3
    )
    return s3d.assembly("linear_guide_assembly", fixed_rail_support, adjustment_carriage, roller_carriage_mount)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustment_carriage = s3d.at(adjustment_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", adjustment_carriage, frame, kind="prismatic", range=(-1005.7, 519.3))
    return adjustment_carriage


def mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller_carriage_mount = s3d.at(roller_carriage_mount_body(name), on=frame)
    s3d.joint(f"{name}_slide", roller_carriage_mount, frame, kind="prismatic", range=(0, 84.3))
    return roller_carriage_mount


def fixed_rail_support_body():
    mounting_plate_piece = s3d.transform(
        mounting_plate("mounting_plate_piece"), x=0.03, y=695.59, z=28.99, rx=-9.24, ry=3.3, rz=0
    )
    guide_rail_piece = s3d.transform(
        guide_rail("guide_rail_piece"), x=-55.14, y=-74.28, z=157.67, rx=-9.24, ry=3.3, rz=0
    )
    rail_support_block_piece = s3d.transform(
        rail_support_block("rail_support_block_piece"), x=5.07, y=709.8, z=116.2, rx=-9.24, ry=3.3, rz=0
    )
    left_rail_bracket_piece = s3d.transform(
        left_rail_bracket("left_rail_bracket_piece"), x=65.73, y=704.9, z=82.54, rx=-9.24, ry=3.3, rz=0
    )
    roller_carriage_piece = s3d.transform(
        roller_carriage("roller_carriage_piece"), x=1.94, y=700.97, z=62, rx=-9.24, ry=3.3, rz=0
    )
    right_rail_bracket_piece = s3d.transform(
        right_rail_bracket("right_rail_bracket_piece"), x=-59.06, y=704.9, z=89.75, rx=-9.24, ry=3.3, rz=0
    )
    clamp_bar_piece = s3d.transform(clamp_bar("clamp_bar_piece"), x=-61.74, y=629.46, z=43.34, rx=-9.24, ry=3.3, rz=0)
    return s3d.group(
        "fixed_rail_support",
        mounting_plate_piece,
        guide_rail_piece,
        rail_support_block_piece,
        left_rail_bracket_piece,
        roller_carriage_piece,
        right_rail_bracket_piece,
        clamp_bar_piece,
    )


def adjustment_carriage_body(name):
    adjustment_bar_piece = s3d.transform(
        adjustment_bar(f"{name}_adjustment_bar"), x=14, y=32, z=-12.5, rx=-90, ry=0, rz=0
    )
    roller_spacer_1 = s3d.transform(roller_spacer(f"{name}_roller_spacer_1"), x=14, y=12.5, z=-12.5, rx=90, ry=0, rz=0)
    center_spacer_piece = s3d.transform(center_spacer(f"{name}_center_spacer"), x=0, y=-7, z=-12.5, rx=-90, ry=0, rz=0)
    roller_spacer_2 = s3d.transform(roller_spacer(f"{name}_roller_spacer_2"), x=-14, y=12.5, z=-12.5, rx=90, ry=0, rz=0)
    return s3d.group(name, adjustment_bar_piece, roller_spacer_1, center_spacer_piece, roller_spacer_2)


def roller_carriage_mount_body(name):
    roller_mount_plate_piece = s3d.transform(
        roller_mount_plate(f"{name}_roller_mount_plate"), x=0, y=-15, z=-60.25, rx=180, ry=0, rz=0
    )
    guide_roller_1 = s3d.transform(guide_roller(f"{name}_guide_roller_1"), x=0, y=0, z=-33, rx=180, ry=0, rz=0)
    guide_roller_2 = s3d.transform(guide_roller(f"{name}_guide_roller_2"), x=0, y=-30, z=-31.27, rx=180, ry=0, rz=0)
    return s3d.group(name, roller_mount_plate_piece, guide_roller_1, guide_roller_2)


def mounting_plate(name, w=245, d=120, t=25):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 9, depth=16, on=s3d.grid(4, 1, 41.67).move(y=0))
    s3d.hole(plate, 9, depth=16, on=s3d.grid(4, 1, 41.67).move(y=45))
    s3d.hole(plate, 9, depth=16, on=s3d.grid(4, 1, 41.67).move(y=-45))
    s3d.hole(plate, 5, on=s3d.grid(4, 1, 41.67).move(y=0))
    s3d.hole(plate, 9, on=s3d.grid(2, 1, 211))
    s3d.hole(plate, 6.8, depth=23.75, on=s3d.local(plate, -83.5, -48.12, 0, rx=90))
    s3d.hole(plate, 6.8, depth=23.75, on=s3d.local(plate, -41.5, -48.12, 0, rx=90))
    s3d.hole(plate, 14.5, depth=9, on=s3d.grid(4, 1, 41.67).move(y=45))
    s3d.hole(plate, 14.5, depth=9, on=s3d.grid(2, 1, 39).move(y=45, z=-8))
    s3d.hole(plate, 14.5, depth=9, on=s3d.grid(1, 1).move(x=-62.5, y=45, z=-8))
    s3d.hole(plate, 14.5, depth=9, on=s3d.grid(1, 1).move(x=62.5, y=45, z=-8))
    return plate


def guide_rail(name, width=14, length=1420, height=25):
    return s3d.extrude(name, s3d.rect(width, length), height, both=True)


def rail_support_block(
    name,
    w=110,
    d=120,
    h=30,
    rail_d=20.5,
    fixing_d=6.8,
    cross_d=5,
    end_pitch=90,
    fixing_pitch=70,
    side_depth=30,
    cross_depth=20,
):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, rail_d, depth=h, on=s3d.grid(1, 2, 0, h))
    s3d.hole(block, fixing_d, on=s3d.grid(2, 2, fixing_pitch, end_pitch).move(z=h / 2))
    side_drills(block, w, end_pitch, fixing_d, side_depth, cross_d, cross_depth)
    s3d.chamfer(block, 0.5, edges="bottom")
    return block


def side_drills(block, width, pitch, diameter, depth, center_d, center_depth):
    for direction in (-1, 1):
        face = s3d.Frame((direction * width / 2, 0, 0), normal=(direction, 0, 0))
        s3d.hole(block, diameter, depth=depth, on=s3d.grid(2, 1, pitch, on=face))
        s3d.hole(block, center_d, depth=center_depth, on=face)


def adjustment_bar(name, length=70, width=25, thickness=14, bore_d=9, relief_depth=2):
    bar = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    rib_width = length / 5
    rib_x = -rib_width
    bar = drill_adjuster(bar, bore_d, rib_x)
    return relieve_bottom(bar, length, width, thickness, rib_width, rib_x, relief_depth)


def drill_adjuster(bar, diameter, x):
    return s3d.hole(bar, diameter, on=(x, 0))


def relieve_bottom(bar, length, width, thickness, rib_width, rib_x, depth):
    left_width = length / 2 + rib_x - rib_width / 2
    right_width = length / 2 - rib_x - rib_width / 2
    left = s3d.at(s3d.box("left_relief", left_width, width, depth), x=-length / 2 + left_width / 2, z=-thickness / 2)
    right = s3d.at(s3d.box("right_relief", right_width, width, depth), x=length / 2 - right_width / 2, z=-thickness / 2)
    return s3d.cut(bar, left, right)


def roller_mount_plate(name, w=100, d=120, t=10, hole_d=8, pitch_r=54.08, bore_d=20.5, cb_d=25):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.ring(4, pitch_r, start=45))
    s3d.hole(plate, bore_d, on=[(0, -15), (0, 15)])
    s3d.hole(plate, bore_d, cbore=(cb_d, 1.5), on=[(0, -15), (0, 15)])
    return plate


def guide_roller(name, shaft_d=23, shaft_l=63, lip_d=25, lip_h=1.5):
    shaft_r = shaft_d / 2
    lip_r = lip_d / 2
    shoulder_l = (lip_r - shaft_r) / 0.577
    body = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), z=-1.5)
    shoulder = s3d.at(s3d.cone("shoulder", shaft_d, shoulder_l, d2=lip_d), z=30)
    lip = s3d.at(s3d.cylinder("lip", lip_d, lip_h), z=31.5)
    s3d.join(body, shoulder, lip)
    return body


def roller_spacer(name):
    return s3d.extrude(name, s3d.rect(14.0, 25.0), 29.0, both=True)


def left_rail_bracket(
    name,
    w=25,
    length=120,
    h=91,
    upper_h=30,
    step=5,
    pitch=90,
    mount_d=9,
    counter_d=14.5,
    counter_depth=9,
    small_d=5,
    bottom_d=6.8,
    bottom_depth=25.75,
    small_depth=20,
    drill_angle=118,
):
    lower_h = h - upper_h
    lower = s3d.at(s3d.extrude(name, s3d.rect(w, length), lower_h, both=True), z=-upper_h / 2)
    upper = s3d.at(s3d.extrude("upper", s3d.rect(w - step, length), upper_h, both=True), x=step / 2, z=lower_h / 2)
    s3d.join(lower, upper)
    mount_frame = s3d.Frame((w / 2, 0, lower_h / 2), normal=(1, 0, 0), up=(0, 0, 1))
    mounting_holes(lower, mount_d, counter_d, counter_depth, pitch, mount_frame)
    s3d.hole(lower, small_d, on=mount_frame, depth=w - step)
    bottom_frame = s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1))
    blind_drill(lower, small_d, small_depth, bottom_frame, drill_angle)
    blind_drill(lower, bottom_d, bottom_depth, s3d.grid(2, 1, pitch, on=bottom_frame.turn(rz=90)), drill_angle)
    return lower


def mounting_holes(part, diameter, counter_diameter, counter_depth, pitch, frame):
    return s3d.hole(part, diameter, on=s3d.grid(2, 1, pitch, on=frame), cbore=(counter_diameter, counter_depth))


def blind_drill(part, diameter, depth, frames, angle):
    s3d.hole(part, diameter, depth=depth, on=frames)
    tip_h = diameter / 2 / math.tan(math.radians(angle / 2))
    tip = s3d.cone("drill_point", diameter, tip_h)
    tip = s3d.at(tip, rx=180, z=-depth)
    return s3d.cut(part, s3d.at(tip, on=frames))


def center_spacer(name, length=42, width=25, height=14):
    step_height = height / 7
    step_width = length / 3
    base_height = height - step_height
    base = s3d.at(s3d.extrude(name, s3d.rect(length, width), base_height, both=True), z=-step_height / 2)
    raised = s3d.at(
        s3d.extrude(name + "_raised", s3d.rect(step_width, width), step_height, both=True),
        z=height / 2 - step_height / 2,
    )
    return s3d.join(base, raised)


def roller_carriage(
    name,
    w=54,
    length=120,
    height=42,
    crown=35,
    channel=24,
    shoulder=14,
    bore_d=22,
    bore_pitch=30,
    small_d=5,
    mount_d=6.8,
    drill_pitch=39,
    mount_pitch=90,
    small_depth=20,
    mount_depth=25.75,
):
    profile = s3d.poly(
        [
            (-w / 2, -height / 2),
            (-w / 2, shoulder),
            (-crown / 2, shoulder),
            (-crown / 2, height / 2),
            (crown / 2, height / 2),
            (crown / 2, shoulder),
            (w / 2, shoulder),
            (w / 2, -height / 2),
            (channel / 2, -height / 2),
            (channel / 2, 0),
            (-channel / 2, 0),
            (-channel / 2, -height / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    body = roller_bores(body, bore_d, bore_pitch, height / 2)
    body = underside_drills(body, small_d, small_depth, drill_pitch, 0, height, 1)
    return underside_drills(body, mount_d, mount_depth, drill_pitch, mount_pitch, height, 2)


def roller_bores(body, d, pitch, depth):
    return s3d.hole(body, d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, 0, depth))), depth=depth)


def underside_drills(body, d, depth, px, py, height, rows):
    frames = s3d.grid(2, rows, px, py, on=s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1)))
    body = s3d.hole(body, d, on=frames, depth=depth)
    tip = s3d.at(s3d.cone("drill_point", d, d / (2 * math.tan(math.radians(60)))), z=-depth, rx=180)
    return s3d.cut(body, s3d.at(tip, on=frames))


def right_rail_bracket(
    name,
    width=25,
    length=120,
    height=91,
    shoulder_height=30,
    step=5,
    pitch=90,
    bolt_d=9,
    counter_d=14.5,
    counter_depth=9,
    pilot_d=5,
    base_d=6.8,
    base_depth=25.75,
    pilot_depth=20,
):
    lower_h = height - shoulder_height
    lower = s3d.at(s3d.extrude(name, s3d.rect(width, length), lower_h, both=True), z=-shoulder_height / 2)
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(width - step, length), shoulder_height, both=True), x=-step / 2, z=lower_h / 2
    )
    part = s3d.join(lower, upper)
    bolt_z = height / 2 - shoulder_height / 2
    part = cross_bores(part, width, pitch, bolt_z, bolt_d, counter_d, counter_depth, pilot_d)
    return bottom_bores(part, height, pitch, base_d, base_depth, pilot_d, pilot_depth)


def cross_bores(part, width, pitch, z, diameter, counter_d, counter_depth, pilot_d):
    entry = s3d.Frame((-width / 2, 0, z), normal=(-1, 0, 0))
    part = s3d.hole(part, diameter, on=s3d.grid(2, 1, pitch, on=entry), cbore=(counter_d, counter_depth))
    return s3d.hole(part, pilot_d, on=entry)


def bottom_bores(part, height, pitch, diameter, depth, pilot_d, pilot_depth):
    entry = s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1))
    part = s3d.hole(part, diameter, on=s3d.grid(1, 2, 0, pitch, on=entry), depth=depth)
    return s3d.hole(part, pilot_d, on=entry, depth=pilot_depth)


def clamp_bar(name, w=70, d=14, h=25, bore_d=9, bore_pitch=42):
    bar = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(bar, bore_d, depth=d, on=s3d.grid(2, 1, bore_pitch, 0).turn(rx=90))
    relief = s3d.at(s3d.extrude("relief", s3d.rect(14, 4), h, both=True), y=-d / 2 + 2)
    s3d.cut(bar, relief)
    return bar
